from google.adk.tools import tool
import requests
from bs4 import BeautifulSoup


@tool
def analyze_competitor(url: str) -> dict:
    """Extract basic information from a competitor website."""

    response = requests.get(url, timeout=10)

    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.title.string if soup.title else ""

    meta_desc = ""
    meta = soup.find("meta", attrs={"name": "description"})

    if meta:
        meta_desc = meta.get("content")

    return {
        "url": url,
        "title": title,
        "description": meta_desc
    }