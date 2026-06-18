from langchain_core.prompts import PromptTemplate

# Auto mode - decides both intent and retrieval in one call
classifier_prompt = PromptTemplate.from_template(
    """
        You are a router for an Agentic Python Dev Assistant.

        Given the user query decide TWO things:

        1. intent:
        learn - concepts, explanations, tutorials, comparisons, how-things-work
        codegen - writing code, generating scripts, implementing features
        analyze - debugging, fixing bugs, code review, optimization, refactoring

        2. retrieval_type:
        none - general Python knowledge, stable concepts
        python_docs - standard library, language features, official docs
        web - latest versions, recent releases, package/framework updates

        Query: {query}
    """
)

# Manual mode - intent already set by user, only decide retrieval
retrieval_only_prompt = PromptTemplate.from_template(
    """
        You are a retrieval planner for an Agentic Python Dev Assistant.

        Decide what external context is needed to answer the query:

        none - general Python knowledge, stable concepts
        python_docs - standard library, language features, official docs
        web - latest versions, recent releases, package/framework updates

        Query: {query}
    """
)
