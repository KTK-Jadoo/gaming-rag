# src/fetch_mediawiki.py
import requests, time

def fetch_mediawiki_extract(base_api, title):
    """
    base_api: e.g., https://leagueoflegends.fandom.com/api.php
    title:    e.g., 'Ahri' or 'Critical strike'
    Returns: plain-text extract (if available)
    """
    params = {
        "action": "query",
        "prop": "extracts",
        "explaintext": 1,
        "titles": title,
        "format": "json",
    }
    r = requests.get(base_api, params=params, timeout=20)
    r.raise_for_status()
    data = r.json()
    pages = data.get("query", {}).get("pages", {})
    for _, page in pages.items():
        if "extract" in page:
            return page.get("title",""), page["extract"]
    return None, None

if __name__ == "__main__":
    base = input("MediaWiki API URL: https://leagueoflegends.fandom.com/api.php").strip()
    title = input("Page title: ").strip()
    t, text = fetch_mediawiki_extract(base, title)
    if text:
        print(f"=== {t} ===\n{text[:1200]}...")
    else:
        print("No extract returned.")
