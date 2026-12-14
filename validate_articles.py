
import json

# Open the extracted articles file
with open("articles.json", "r", encoding="utf-8") as file:
    articles = json.load(file)

print("Total articles:", len(articles))

valid_articles = 0
empty_articles = 0

for article in articles:

    title = article.get("title", "")
    content = article.get("content", "")
    headings = article.get("headings", [])

    print("\n----------------------------")
    print("Title:", title)
    print("URL:", article.get("url"))
    print("Number of headings:", len(headings))
    print("Content length:", len(content))

    print("\nContent preview:")
    print(content[:200])

    if content.strip():
        valid_articles += 1
    else:
        empty_articles += 1

print("\n========== SUMMARY ==========")
print("Total articles:", len(articles))
print("Articles with content:", valid_articles)
print("Empty articles:", empty_articles)
