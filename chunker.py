
import json

# Read extracted articles
with open("articles.json", "r", encoding="utf-8") as file:
    articles = json.load(file)


def create_chunks(text, chunk_size=150, overlap=30):
    words = text.split()
    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size

        chunk_words = words[start:end]
        chunk_text = " ".join(chunk_words)

        chunks.append(chunk_text)

        if end >= len(words):
            break

        start = end - overlap

    return chunks


all_chunks = []

for article in articles:

    article_title = article["title"]
    article_url = article["url"]
    content = article["content"]

    chunks = create_chunks(content)

    for index, chunk in enumerate(chunks, start=1):
        all_chunks.append({
            "article_title": article_title,
            "source_url": article_url,
            "chunk_number": index,
            "text": chunk
        })


# Save all chunks
with open("chunks.json", "w", encoding="utf-8") as file:
    json.dump(all_chunks, file, indent=4, ensure_ascii=False)


print("Chunking completed!")
print("Total articles:", len(articles))
print("Total chunks created:", len(all_chunks))

print("\nFirst chunk preview:")
if all_chunks:
    print(all_chunks[0]["text"])
