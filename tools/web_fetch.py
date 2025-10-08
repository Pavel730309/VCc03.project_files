import requests
from bs4 import BeautifulSoup

def fetch_url_text(url: str, timeout: int = 15) -> str:
    """Fetch visible text from a URL (very basic)."""
    r = requests.get(url, timeout=timeout, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    # Drop script/style
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    text = " ".join(soup.get_text(separator=" ").split())
    return text[:20000]  # keep it short-ish for context
