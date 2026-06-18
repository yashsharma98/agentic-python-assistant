import re


# Remove citations from search results
def remove_citations(text: str) -> str:
    return re.sub(r"【\d+†[^\】]*】", "", text).strip()


# Run prompt + model
def run_chain(prompt, llm, **kwargs):
    chain = prompt | llm
    response = chain.invoke(kwargs)
    return remove_citations(response.content)
