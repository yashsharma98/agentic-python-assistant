from app.llm.model import agent_model
from app.prompts.analyze_prompt import analyze_prompt
from app.prompts.codegen_prompt import codegen_prompt
from app.prompts.learn_prompt import learn_prompt


# Returns the correct prompt and model based on the selected agent
def agents(selected_agent):
    if selected_agent == "learn":
        return learn_prompt, agent_model("learn")

    if selected_agent == "codegen":
        return codegen_prompt, agent_model("codegen")

    return analyze_prompt, agent_model("analyze")
