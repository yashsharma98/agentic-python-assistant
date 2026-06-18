import requests
from app.search_client import search_web
from bs4 import BeautifulSoup

# Python topics that usually need docs lookup
docs_keywords = [
    "asyncio",
    "pathlib",
    "typing",
    "functools",
    "itertools",
    "collections",
    "threading",
    "multiprocessing",
    "dataclass",
    "decorator",
    "generator",
    "yield",
    "async",
    "await",
    "context manager",
    "exception",
    "regex",
    "datetime",
]


# Check if docs search is needed
def should_search_docs(query):

    query = query.lower()

    for keyword in docs_keywords:
        if keyword in query:
            return True

    return False


# Fetch content from python docs pages
def retrieve_python_docs(query):

    if not should_search_docs(query):
        return ""

    try:
        results = search_web(query)

        docs = []

        for result in results[:2]:
            url = result.get("link")

            if not url:
                continue

            if "docs.python.org" not in url:
                continue

            try:
                response = requests.get(
                    url,
                    timeout=10,
                    headers={"User-Agent": "Mozilla/5.0"},
                )

                soup = BeautifulSoup(
                    response.text,
                    "html.parser",
                )

                text = soup.get_text(
                    separator=" ",
                    strip=True,
                )

                docs.append(f"Source: {url}\n\n{text[:3000]}")

            except Exception:
                continue

        return "\n\n".join(docs)

    except Exception:
        return ""
