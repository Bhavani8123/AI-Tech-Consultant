
import json
import re

with open("chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)


# Common words that are not useful for searching
STOP_WORDS = {
    "can", "i", "the", "to", "is", "a", "an",
    "of", "in", "on", "for", "and", "or",
    "how", "do", "does", "my", "me", "what",
    "are", "am", "it", "we", "you", "your"
}


def get_keywords(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    keywords = [
        word for word in words
        if word not in STOP_WORDS
    ]

    return set(keywords)


def search_knowledge(question):

    question_words = get_keywords(question)
    results = []

    for chunk in chunks:

        content_words = get_keywords(chunk["text"])

        matching_words = question_words.intersection(
            content_words
        )

        score = len(matching_words)

        if score > 0:
            results.append({
                "score": score,
                "matched_words": list(matching_words),
                "article_title": chunk["article_title"],
                "source_url": chunk["source_url"],
                "text": chunk["text"]
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results


customer_question = input("Enter your question: ")

results = search_knowledge(customer_question)

print("\n========== SEARCH RESULTS ==========")

if results:

    for result in results[:3]:

        print("\nRelevance score:", result["score"])
        print("Matched words:", result["matched_words"])
        print("Article:", result["article_title"])
        print("Source:", result["source_url"])
        print("Content:", result["text"])

else:
    print("No relevant information found.")
