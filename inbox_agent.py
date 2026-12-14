
import requests
import json
from datetime import datetime

# Task 1 Knowledge Brain API
KNOWLEDGE_API = "http://127.0.0.1:8000/query"


# 1. Classify customer email
def classify_email(email):

    text = email.lower()

    if any(word in text for word in ["refund", "cancel", "cancellation"]):
        return "refund_or_cancellation"

    elif any(word in text for word in ["complaint", "unhappy", "broken", "bad service"]):
        return "complaint"

    elif any(word in text for word in ["quote", "pricing", "cost", "price"]):
        return "quote_request"

    elif any(word in text for word in ["new feature", "develop", "booking feature", "project"]):
        return "project_request"

    elif any(word in text for word in ["follow up", "follow-up", "update on my request"]):
        return "follow_up"

    elif any(word in text for word in ["error", "not working", "issue", "problem"]):
        return "troubleshooting"

    else:
        return "how_to_question"


# 2. Connect to Knowledge Brain
def get_knowledge(question):

    try:
        response = requests.post(
            KNOWLEDGE_API,
            json={"question": question},
            timeout=10
        )

        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print("Knowledge Brain connection failed:", error)
        return None


# 3. Generate email draft
def generate_draft(email):

    category = classify_email(email)

    knowledge = get_knowledge(email)

    if knowledge is None:
        return {
            "category": category,
            "status": "knowledge_service_unavailable",
            "suggested_reply": None,
            "human_approval_required": True
        }

    if knowledge.get("status") != "success":

        return {
            "category": category,
            "status": "escalation_required",
            "suggested_reply": None,
            "source": knowledge.get("citation"),
            "human_approval_required": True,
            "next_action": "Send to human support for investigation."
        }

    answer = knowledge.get("answer", "")
    citation = knowledge.get("citation", "")

    reply = (
        "Hello,\n\n"
        "Thank you for contacting our support team.\n\n"
        + answer
        + "\n\nFor more information, please refer to:\n"
        + citation
        + "\n\nPlease let us know if you need any further assistance.\n\n"
        "Best regards,\n"
        "Customer Support Team"
    )

    # Sensitive categories always require human approval
    sensitive_categories = [
        "refund_or_cancellation",
        "complaint",
        "quote_request",
        "project_request"
    ]

    return {
        "category": category,
        "status": "draft_created",
        "customer_email": email,
        "summary": email,
        "suggested_reply": reply,
        "source": citation,
        "risk_level": (
            "high" if category in sensitive_categories else "low"
        ),
        "human_approval_required": True,
        "next_action": "Review and approve the draft before sending."
    }


# 4. Human review
def human_review(result):

    print("\n========== EMAIL DRAFT ==========")
    print(json.dumps(result, indent=4))

    if result.get("suggested_reply") is None:
        print("\nNo reply generated. Human support is required.")
        return

    decision = input(
        "\nApprove this draft? (yes/edit/reject): "
    ).lower().strip()

    if decision == "yes":
        final_reply = result["suggested_reply"]
        outcome = "approved"

    elif decision == "edit":
        final_reply = input("\nEnter your edited reply:\n")
        outcome = "edited"

    else:
        final_reply = ""
        outcome = "rejected"

    # Save feedback
    feedback = {
        "customer_email": result["customer_email"],
        "category": result["category"],
        "original_draft": result["suggested_reply"],
        "final_reply": final_reply,
        "outcome": outcome,
        "created_at": datetime.now().isoformat()
    }

    with open("inbox_feedback.json", "a", encoding="utf-8") as file:
        file.write(json.dumps(feedback) + "\n")

    print("\nReview outcome:", outcome)
    print("Feedback saved successfully!")


# 5. Main program
if __name__ == "__main__":

    print("===== AI TECH CONSULTANT - INBOX AGENT =====")

    customer_email = input("\nEnter customer email:\n")

    result = generate_draft(customer_email)

    human_review(result)
