
import json
import re

# Load our knowledge base
with open("chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)


STOP_WORDS = {
    "can", "i", "the", "to", "is", "a", "an",
    "of", "in", "on", "for", "and", "or",
    "how", "do", "does", "my", "me", "what",
    "are", "am", "it", "we", "you", "your",
    "from", "with", "this", "that", "please"
}


def get_keywords(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    return {
        word for word in words
        if word not in STOP_WORDS
    }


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
                "article_title": chunk["article_title"],
                "source_url": chunk["source_url"],
                "text": chunk["text"]
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results


def answer_question(question):

    results = search_knowledge(question)

    print("\n========== KNOWLEDGE BRAIN ==========")

    if not results or results[0]["score"] < 2:

        print("I could not find reliable information")
        print("in the current knowledge base.")
        print("This question needs human support.")
        return

    best_result = results[0]

    print("\nCustomer Question:", question)

    print("\nAnswer based on the support article:")
    print(best_result["text"])

    print("\nSource Article:")
    print(best_result["article_title"])

    print("\nCitation:")
    print(best_result["source_url"])

    print("\nRelevance Score:", best_result["score"])


# Start the program
if __name__ == "__main__":
    customer_question = input("Enter customer question: ")
    answer_question(customer_question)