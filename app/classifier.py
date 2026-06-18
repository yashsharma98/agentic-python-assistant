from typing import Literal

from app.llm.model import fallback_routing_model, primary_routing_model
from app.prompts.classifier_prompt import (
    classifier_prompt,
    retrieval_only_prompt,
)
from pydantic import BaseModel


# Response schemas
class RouterDecision(BaseModel):
    intent: Literal["learn", "codegen", "analyze"]
    retrieval_type: Literal["none", "python_docs", "web"]


class RetrievalDecision(BaseModel):
    retrieval_type: Literal["none", "python_docs", "web"]


# Run router model and fall back to Gemini if needed
def run_with_fallback(schema, prompt, inputs):

    try:
        llm = primary_routing_model().with_structured_output(schema)

        return (prompt | llm).invoke(inputs)

    except Exception:
        llm = fallback_routing_model().with_structured_output(schema)

        return (prompt | llm).invoke(inputs)


# Auto mode - decide agent and retrieval in one call
def auto_route(query):

    return run_with_fallback(
        RouterDecision,
        classifier_prompt,
        {"query": query},
    )


# Manual mode - only decide retrieval
def decide_retrieval(query):

    try:
        result = run_with_fallback(
            RetrievalDecision,
            retrieval_only_prompt,
            {"query": query},
        )

        return result.retrieval_type

    except Exception:
        return "none"
