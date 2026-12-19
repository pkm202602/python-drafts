# utilities/read-newspaper-list-headlines-output.py 
#  read-newspaper-list-headlines-output.py 
"""
to read newspaper of today's like bloomber,reuters,cnn,google in catagory like technology,science,geography,literature 
and collect top 7 news from them. 


This script uses only Python's standard library (urllib and xml.etree.ElementTree, no extra installations required) to fetch live RSS headlines from Bloomberg, Reuters, CNN, and Google News across Technology, Science, Geography & Environment, and Literature & Books, printing the top 7 deduplicated headlines in the terminal and saving a clean .txt copy for hardcopy reading.
"""

import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
from datetime import datetime
import html
import re

# Standard library only (no pip install required)
# Fetches live RSS news feeds across requested outlets and categories

CATEGORIES = {
    "1": {
        "name": "Technology",
        "sources": [
            ("Google News - Tech", "https://news.google.com/rss/headlines/section/topic/TECHNOLOGY?hl=en-US&gl=US&ceid=US:en"),
            ("CNN - Tech", "http://rss.cnn.com/rss/edition_technology.rss"),
            ("Bloomberg - Tech (via Google)", "https://news.google.com/rss/search?q=when:24h+site:bloomberg.com+technology&hl=en-US&gl=US&ceid=US:en"),
            ("Reuters - Tech (via Google)", "https://news.google.com/rss/search?q=when:24h+site:reuters.com+technology&hl=en-US&gl=US&ceid=US:en"),
        ],
    },
    "2": {
        "name": "Science",
        "sources": [
            ("Google News - Science", "https://news.google.com/rss/headlines/section/topic/SCIENCE?hl=en-US&gl=US&ceid=US:en"),
            ("CNN - Science & Space", "http://rss.cnn.com/rss/edition_space.rss"),
            ("Reuters - Science (via Google)", "https://news.google.com/rss/search?q=when:24h+site:reuters.com+science&hl=en-US&gl=US&ceid=US:en"),
            ("Bloomberg - Science (via Google)", "https://news.google.com/rss/search?q=when:24h+site:bloomberg.com+science&hl=en-US&gl=US&ceid=US:en"),
        ],
    },
    "3": {
        "name": "Geography & Environment",
        "sources": [
            ("Google News - Geography", "https://news.google.com/rss/search?q=when:24h+geography+OR+earth+science+OR+climate&hl=en-US&gl=US&ceid=US:en"),
            ("Reuters - Environment (via Google)", "https://news.google.com/rss/search?q=when:24h+site:reuters.com+environment+OR+geography&hl=en-US&gl=US&ceid=US:en"),
            ("Bloomberg - Green (via Google)", "https://news.google.com/rss/search?q=when:24h+site:bloomberg.com+climate+OR+geography&hl=en-US&gl=US&ceid=US:en"),
            ("CNN - World", "http://rss.cnn.com/rss/edition_world.rss"),
        ],
    },
    "4": {
        "name": "Literature & Books",
        "sources": [
            ("Google News - Literature", "https://news.google.com/rss/search?q=when:7d+literature+OR+books+OR+novelist&hl=en-US&gl=US&ceid=US:en"),
            ("Reuters - Books & Culture (via Google)", "https://news.google.com/rss/search?q=when:7d+site:reuters.com+books+OR+literature&hl=en-US&gl=US&ceid=US:en"),
            ("Bloomberg - Books (via Google)", "https://news.google.com/rss/search?q=when:7d+site:bloomberg.com+books+OR+literature&hl=en-US&gl=US&ceid=US:en"),
            ("CNN - Entertainment & Books", "http://rss.cnn.com/rss/edition_entertainment.rss"),
        ],
    },
}


def clean_text(raw_text):
    if not raw_text:
        return ""
    text = html.unescape(raw_text)
    text = re.sub(r"<[^>]+>", "", text)
    return " ".join(text.split()).strip()


def fetch_rss_items(url, source_label, max_items=7):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
    }
    req = urllib.request.Request(url, headers=headers)
    items = []
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            xml_data = response.read()
        root = ET.fromstring(xml_data)
        for item in root.findall(".//item"):
            title_el = item.find("title")
            link_el = item.find("link")
            pub_el = item.find("pubDate")

            title = clean_text(title_el.text) if title_el is not None else "No Title"
            link = clean_text(link_el.text) if link_el is not None else ""
            pub_date = clean_text(pub_el.text) if pub_el is not None else "Today"

            if title:
                items.append({
                    "source": source_label,
                    "title": title,
                    "link": link,
                    "published": pub_date,
                })
            if len(items) >= max_items:
                break
    except Exception as e:
        print(f"  [!] Could not reach {source_label}: {e}")
    return items


def collect_top_7(category_key):
    cat = CATEGORIES[category_key]
    cat_name = cat["name"]
    today_str = datetime.now().strftime("%A, %B %d, %Y at %I:%M %p")

    print("
" + "=" * 72)
    print(f"TODAY'S TOP 7 HEADLINES — CATEGORY: {cat_name.upper()}")
    print(f"Fetched on: {today_str}")
    print("=" * 72)

    all_articles = []
    seen_titles = set()

    # Gather articles across Bloomberg, Reuters, CNN, and Google News
    for source_label, url in cat["sources"]:
        print(f"Fetching from {source_label}...")
        fetched = fetch_rss_items(url, source_label, max_items=4)
        for art in fetched:
            norm_title = art["title"].lower()
            if norm_title not in seen_titles:
                seen_titles.add(norm_title)
                all_articles.append(art)

    top_7 = all_articles[:7]

    print("
" + "-" * 72)
    if not top_7:
        print("No headlines could be retrieved. Check your internet connection.")
        print("-" * 72 + "
")
        return

    for idx, art in enumerate(top_7, start=1):
        print(f"{idx}. [{art['source']}]")
        print(f"   Headline : {art['title']}")
        print(f"   Published: {art['published']}")
        print(f"   Link     : {art['link']}
")

    print("=" * 72)

    # Save output to a text file for easy reading/printing
    filename = f"top_7_{cat_name.lower().replace(' ', '_').replace('&', 'and')}_news.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"TODAY'S TOP 7 HEADLINES — {cat_name.upper()}
")
        f.write(f"Generated: {today_str}
")
        f.write("=" * 72 + "

")
        for idx, art in enumerate(top_7, start=1):
            f.write(f"{idx}. [{art['source']}] {art['title']}
")
            f.write(f"   Published: {art['published']}
")
            f.write(f"   Link     : {art['link']}

")

    print(f"[✓] Also saved a copy to '{filename}'
")


def main():
    while True:
        print("
" + "*" * 56)
        print("      DAILY NEWSPAPER HEADLINE READER (Top 7 News)")
        print("   Sources: Bloomberg | Reuters | CNN | Google News")
        print("*" * 56)
        print("1. Technology")
        print("2. Science")
        print("3. Geography & Environment")
        print("4. Literature & Books")
        print("5. Fetch Top 7 for ALL Categories")
        print("6. Exit")
        print("*" * 56)

        choice = input("Select a category (1-6): ").strip()

        if choice in CATEGORIES:
            collect_top_7(choice)
        elif choice == "5":
            for key in ("1", "2", "3", "4"):
                collect_top_7(key)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("
[!] Invalid option. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()









