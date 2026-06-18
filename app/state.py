from typing import TypedDict


# Shared state passed between LangGraph nodes so that each node can read or update these values
class AssistantState(TypedDict):
    query: str
    routing_mode: str
    selected_agent: str
    retrieval_type: str
    docs: str
    answer: str
    model_used: str
