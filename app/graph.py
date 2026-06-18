from app.agents.analyze import analyze_node
from app.agents.codegen import codegen_node
from app.agents.learn import learn_node
from app.classifier import auto_route, decide_retrieval
from app.docs_retriever import retrieve_python_docs
from app.search_client import search_web
from app.state import AssistantState
from langgraph.graph import END, StateGraph

# Auto mode - one LLM call decides both intent + retrieval
# Manual mode - intent is already set and only decide retrieval


# Decide agent and retrieval type
def router_node(state: AssistantState) -> AssistantState:
    routing_mode = state.get("routing_mode", "auto")

    if routing_mode == "auto":
        decision = auto_route(state["query"])
        selected_agent = decision.intent
        retrieval_type = decision.retrieval_type
    else:
        selected_agent = routing_mode
        retrieval_type = decide_retrieval(state["query"])

    # fallback if no agent selected or failure
    if selected_agent not in ("learn", "codegen", "analyze"):
        selected_agent = "learn"

    state["selected_agent"] = selected_agent
    state["retrieval_type"] = retrieval_type
    return state


# Retrieve context
def retrieval_node(state: AssistantState) -> AssistantState:
    retrieval_type = state.get("retrieval_type", "none")
    docs = ""

    if retrieval_type == "python_docs":
        docs = retrieve_python_docs(state["query"])

    elif retrieval_type == "web":
        try:
            docs = str(search_web(state["query"]))
        except Exception:
            docs = ""

    state["docs"] = docs
    return state


# Route to selected agent
def route_to_agent(state: AssistantState) -> str:
    return state["selected_agent"]


# Build the graph
builder = StateGraph(AssistantState)

builder.add_node("router", router_node)
builder.add_node("retrieval", retrieval_node)
builder.add_node("learn", learn_node)
builder.add_node("codegen", codegen_node)
builder.add_node("analyze", analyze_node)

builder.set_entry_point("router")
builder.add_edge("router", "retrieval")

builder.add_conditional_edges(
    "retrieval",
    route_to_agent,
    {
        "learn": "learn",
        "codegen": "codegen",
        "analyze": "analyze",
    },
)

builder.add_edge("learn", END)
builder.add_edge("codegen", END)
builder.add_edge("analyze", END)

graph = builder.compile()
