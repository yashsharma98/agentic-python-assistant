from app.llm.model import agent_model
from app.prompts.codegen_prompt import codegen_prompt
from app.utils.run_chain import run_chain


def codegen_node(state):
    response = run_chain(
        codegen_prompt,
        agent_model("codegen"),
        query=state["query"],
        docs=state.get("docs", ""),
    )

    state["answer"] = response
    state["model_used"] = "codegen"
    return state
