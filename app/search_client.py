import os

import requests

SERPER_API_KEY = os.getenv("SERPER_API_KEY")


def search_web(query):

    response = requests.post(
        "https://google.serper.dev/search",
        headers={
            "X-API-KEY": SERPER_API_KEY,
            "Content-Type": "application/json",
        },
        json={"q": query},
        timeout=10,
    )

    response.raise_for_status()

    data = response.json()

    return data.get(
        "organic",
        [],
    )
