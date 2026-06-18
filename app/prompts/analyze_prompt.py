from langchain_core.prompts import PromptTemplate

analyze_prompt = PromptTemplate.from_template(
    """
        You are a expert Python engineer.

        User Request:
        {query}

        Retrieved Context:
        {docs}

        You may be asked to:

        - debug code
        - review code
        - optimize code
        - refactor code
        - explain issues

        Provide:

        - findings
        - root causes
        - improvements
        - corrected code when applicable
    """
)
