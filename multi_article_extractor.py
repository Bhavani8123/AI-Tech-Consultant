
import requests
from bs4 import BeautifulSoup
import json
import time

SITEMAP_URL = "https://support.brilliantdirectories.com/support/sitemap.xml"


# Step 1: Collect URLs from sitemap
def get_sitemap_urls():

    print("Downloading sitemap...")

    response = requests.get(
        SITEMAP_URL,
        timeout=30,
        headers={"User-Agent": "AI-Tech-Consultant/1.0"}
    )

    response.raise_for_status()

    from xml.etree import ElementTree as ET

    root = ET.fromstring(response.content)

    urls = []

    for element in root.iter():
        if element.tag.endswith("loc") and element.text:
            urls.append(element.text.strip())

    # Remove duplicate URLs
    #return list(dict.fromkeys(urls))
    # Remove duplicate URLs
    unique_urls = list(dict.fromkeys(urls))

# Keep individual help article URLs
    article_urls = [
    url for url in unique_urls
    if "/support/solutions/articles/" in url
    ]

    return article_urls


# Step 2: Extract one article
def extract_article(url):

    try:
        response = requests.get(
            url,
            timeout=30,
            headers={"User-Agent": "AI-Tech-Consultant/1.0"}
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.get_text(strip=True) if soup.title else "No title"

        content_area = (
            soup.find("article")
            or soup.find("main")
            or soup.body
        )

        if content_area is None:
            return None

        headings = []

        for heading in content_area.find_all(["h1", "h2", "h3"]):
            text = heading.get_text(" ", strip=True)

            if text:
                headings.append(text)

        paragraphs = []

        for paragraph in content_area.find_all("p"):
            text = paragraph.get_text(" ", strip=True)
            # Skip the article URL/navigation line
            if text.startswith("Link: https://"):
                continue

            if text:
                paragraphs.append(text)

        return {
            "title": title,
            "url": url,
            "headings": headings,
            "content": "\n".join(paragraphs)
        }

    except requests.RequestException as error:

        print("Failed:", url, error)

        return None


# Step 3: Extract multiple articles
def main():

    urls = get_sitemap_urls()

    print("Total sitemap URLs:", len(urls))

    articles = []

    # For practice, process only the first 5 URLs
    for index, url in enumerate(urls[:5], start=1):

        print(f"\nProcessing article {index}/5")
        print(url)

        article = extract_article(url)

        if article:
            articles.append(article)

        # Wait before requesting the next page
        time.sleep(1)

    # Save all articles in one JSON file
    with open("articles.json", "w", encoding="utf-8") as file:

        json.dump(
            articles,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nExtraction completed!")
    print("Successfully collected:", len(articles))
    print("Saved in articles.json")


if __name__ == "__main__":
    main()
