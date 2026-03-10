import os
import requests
from google.adk.tools import tool


SERPER_API_KEY = os.getenv("SERPER_API_KEY")


@tool
def web_search(query: str) -> list:
    """
    Search Google using Serper API and return relevant results.
    """

    url = "https://google.serper.dev/search"

    payload = {
        "q": query,
        "num": 5
    }

    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    data = response.json()

    results = []

    for r in data.get("organic", []):
        results.append({
            "title": r["title"],
            "link": r["link"],
            "snippet": r["snippet"]
        })

    return results