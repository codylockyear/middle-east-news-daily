import requests
import feedparser
from dateutil import parser
from typing import List, Dict

SOURCES = {
    "bbc": "https://feeds.bbci.co.uk/news/world/middle_east/rss.xml",
    "reuters": "https://feeds.reuters.com/reuters/worldNews",
    "aljazeera_en": "https://www.aljazeera.com/xml/rss/all.xml",
    "aljazeera_ar": "https://www.aljazeera.net/rss",
    "maan_ar": "https://www.maannews.net/rss",
    "haaretz": "https://www.haaretz.com/cmlink/1.1617539",
    "lemonde": "https://www.lemonde.fr/international/rss_full.xml",
}

KEYWORDS = ["palestine", "palestinian", "gaza", "west bank", "القدس", "غزة"]

def fetch() -> List[Dict]:
    all_headlines = []
    for name, url in SOURCES.items():
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            feed = feedparser.parse(response.content)
            for entry in feed.entries:
                title = entry.get("title", "")
                link = entry.get("link", "")
                pub = entry.get("published") or entry.get("pubDate", "")
                combined = (title + " " + entry.get("summary", "")).lower()
                if any(k in combined for k in KEYWORDS):
                    try:
                        dt = parser.parse(pub)
                        all_headlines.append({
                            "title": title,
                            "link": link,
                            "published": dt.isoformat()
                        })
                    except Exception:
                        pass
        except Exception as e:
            print(f"Error fetching {url}: {e}")
    return all_headlines