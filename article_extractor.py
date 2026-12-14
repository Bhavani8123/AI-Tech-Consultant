
import requests
from bs4 import BeautifulSoup
import json

# Replace this with ONE real article URL
ARTICLE_URL = "https://support.brilliantdirectories.com/support/solutions/articles/12000108661"


def extract_article(url):

    print("Opening article...")

    # Download webpage
    response = requests.get(
        url,
        timeout=30,
        headers={"User-Agent": "AI-Tech-Consultant/1.0"}
    )

    response.raise_for_status()

    # Read HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract title
    title = soup.title.get_text(strip=True) if soup.title else "No title found"

    # Find main article content
    content_area = (
        soup.find("article")
        or soup.find("main")
        or soup.body
    )

    if content_area is None:
        raise ValueError("No article content found")

    # Extract headings
    headings = []

    for heading in content_area.find_all(["h1", "h2", "h3"]):
        text = heading.get_text(" ", strip=True)

        if text:
            headings.append(text)

    # Extract paragraphs
    paragraphs = []

    for paragraph in content_area.find_all("p"):
        text = paragraph.get_text(" ", strip=True)

        if text:
            paragraphs.append(text)

    # Combine article information
    article_data = {
        "title": title,
        "url": url,
        "headings": headings,
        "content": "\n".join(paragraphs)
    }

    return article_data


# Run the extractor
if __name__ == "__main__":

    try:
        article = extract_article(ARTICLE_URL)

        print("\nArticle Title:")
        print(article["title"])

        print("\nHeadings:")
        for heading in article["headings"]:
            print("-", heading)

        print("\nArticle Content:")
        print(article["content"][:1500])

        # Save article information
        with open("article.json", "w", encoding="utf-8") as file:
            json.dump(article, file, indent=4, ensure_ascii=False)

        print("\nArticle saved successfully!")

    except requests.RequestException as error:
        print("Website request failed:", error)

    except Exception as error:
        print("Error:", error)
