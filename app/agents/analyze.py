from app.llm.model import agent_model
from app.prompts.analyze_prompt import analyze_prompt
from app.utils.run_chain import run_chain


def analyze_node(state):
    response = run_chain(
        analyze_prompt,
        agent_model("analyze"),
        query=state["query"],
        docs=state.get("docs", ""),
    )

    state["answer"] = response
    state["model_used"] = "analyze"
    return state
