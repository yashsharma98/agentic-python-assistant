from app.llm.model import agent_model
from app.prompts.learn_prompt import learn_prompt
from app.utils.run_chain import run_chain


def learn_node(state):
    response = run_chain(
        learn_prompt,
        agent_model("learn"),
        query=state["query"],
        docs=state.get("docs", ""),
    )

    state["answer"] = response
    state["model_used"] = "learn"
    return state
