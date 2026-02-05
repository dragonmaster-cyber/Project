import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "AcademicResearchBot/1.0"}

def scrape(query: str):
    url = f"https://duckduckgo.com/html/?q={query}"
    r = requests.get(url, headers=HEADERS, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    results = []
    for link in soup.select("a.result__a")[:4]:
        results.append({
            "title": link.text,
            "url": link.get("href"),
            "content": link.text
        })
    return results
