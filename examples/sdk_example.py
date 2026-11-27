"""Google Search scraper API: DataGuru Python SDK example.

Runs DataGuru's Google Search APIs and prints the JSON they return:
  - Google Images: $0.005 per successful request ($5.00 per 1,000)
  - Google News: $0.005 per successful request ($5.00 per 1,000)
  - Google Search: $0.0022 per successful request ($2.20 per 1,000)
  - Google Shopping: $0.005 per successful request ($5.00 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py google-images
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def google_images(dg):
    """Google Images: Search Google Images by keyword or image URL and extract image results, thumbnails, sources, and dimensions."""
    return dg.call(
        "google-images",
        url="https://www.google.com/search?q=golden+retriever&udm=2",
    )


def google_news(dg):
    """Google News: Search Google News articles with headlines, publishers, links, timestamps, and images."""
    return dg.call(
        "google-news",
        query="artificial intelligence",
    )


def google_search(dg):
    """Google Search: Run a Google web search and get the organic results with titles, links and snippets."""
    return dg.call(
        "google-search",
        query="what is dns",
    )


def google_shopping(dg):
    """Google Shopping: Search Google Shopping for products, prices, merchants, ratings, reviews, and stock availability."""
    return dg.call(
        "google-shopping",
        query="Sony WH-1000XM5",
    )


EXAMPLES = {
    "google-images": google_images,
    "google-news": google_news,
    "google-search": google_search,
    "google-shopping": google_shopping,
}
DEFAULT = ['google-images', 'google-news', 'google-search', 'google-shopping']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
