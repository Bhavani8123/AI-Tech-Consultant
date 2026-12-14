
import requests
import json
from datetime import datetime

API_URL = "http://127.0.0.1:8000/query"


# Read meeting transcript
def read_transcript():

    with open("meeting_transcript.txt", "r", encoding="utf-8") as file:
        return file.readlines()


# Extract requirements
def extract_requirements(lines):

    requirements = []

    for line in lines:
        line = line.strip()

        if line.lower().startswith("customer:"):
            requirement = line.replace("Customer:", "").strip()

            if requirement:
                requirements.append(requirement)

    return requirements


# Check feasibility using Knowledge Brain
def check_feasibility(requirement):

    try:
        response = requests.post(
            API_URL,
            json={"question": requirement},
            timeout=10
        )

        response.raise_for_status()
        return response.json()

    except requests.RequestException:
        return {"status": "error"}


# Estimate hours (initial prototype estimates)
def estimate_hours(requirement):

    text = requirement.lower()

    if "register" in text or "log in" in text:
        return 8

    elif "product listing" in text:
        return 10

    elif "shopping cart" in text:
        return 12

    elif "payment" in text:
        return 16

    elif "admin dashboard" in text:
        return 16

    elif "mobile" in text:
        return 8

    else:
        return 10


# Generate project scope
def generate_scope(requirements):

    results = []
    total_hours = 0

    for index, requirement in enumerate(requirements, start=1):

        knowledge = check_feasibility(requirement)
        hours = estimate_hours(requirement)

        if knowledge.get("status") == "success":
            feasibility = "Related information found"
        else:
            feasibility = "Needs human technical review"

        results.append({
            "id": index,
            "requirement": requirement,
            "feasibility": feasibility,
            "estimated_hours": hours
        })

        total_hours += hours

    return results, total_hours


# Read follow-up meeting transcript
def read_followup_transcript():

    with open("meeting_followup.txt", "r", encoding="utf-8") as file:
        return file.readlines()


# Identify the main topic of a requirement
def get_topic(requirement):

    text = requirement.lower()

    if "admin dashboard" in text or "admin panel" in text:
        return "admin_dashboard"

    elif "mobile" in text:
        return "mobile_support"

    elif "wishlist" in text:
        return "wishlist"

    elif "track their orders" in text or "order tracking" in text:
        return "order_tracking"

    elif "shopping cart" in text or "cart" in text:
        return "shopping_cart"

    elif "payment" in text:
        return "payment"

    elif "product listing" in text or "product images" in text:
        return "product_listing"

    elif "register" in text or "log in" in text:
        return "user_login"

    elif "website" in text:
        return "website"

    return text


# Compare original and follow-up requirements
def compare_requirements(original, followup):

    original_topics = {
        get_topic(item): item for item in original
    }

    added = []
    removed = []
    unchanged = []

    for item in followup:

        text = item.lower()
        topic = get_topic(item)

        if "no longer need" in text or "don't need" in text or "do not need" in text:
            if topic in original_topics:
                removed.append(original_topics[topic])

        elif topic in original_topics:
            unchanged.append(original_topics[topic])

        else:
            added.append(item)

    return added, removed, unchanged


# Prepare revised requirements
def results_for_revised_scope(added, removed):

    removed_topics = {get_topic(item) for item in removed}

    revised = []

    for item in results:
        if get_topic(item["requirement"]) not in removed_topics:
            revised.append(item)

    for item in added:
        revised.append({
            "requirement": item,
            "feasibility": "Needs human technical review",
            "estimated_hours": estimate_hours(item)
        })

    return revised

# Save follow-up changes and request approval
def save_change_report(added, removed, unchanged, original_hours):

    added_hours = sum(estimate_hours(item) for item in added)
    removed_hours = sum(estimate_hours(item) for item in removed)

    revised_hours = original_hours + added_hours - removed_hours

    report = {
        "created_at": datetime.now().isoformat(),
        "new_requirements": added,
        "removed_requirements": removed,
        "unchanged_requirements": unchanged,
        "original_estimated_hours": original_hours,
        "added_hours": added_hours,
        "removed_hours": removed_hours,
        "revised_estimated_hours": revised_hours,
        "approval_status": "pending"
    }

    with open("change_report.json", "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\n========== CHANGE REPORT ==========")
    print("Original hours:", original_hours)
    print("Added hours:", added_hours)
    print("Removed hours:", removed_hours)
    print("Revised hours:", revised_hours)

    decision = input(
        "\nDo you approve the revised scope? (yes/no): "
    ).lower().strip()

    if decision == "yes":
        report["approval_status"] = "approved"

        revised_scope = {
            "project_name": "Business Website Development",
            "created_at": datetime.now().isoformat(),
            "requirements": [
                item for item in results_for_revised_scope(added, removed)
            ],
            "total_estimated_hours": revised_hours,
            "approval_status": "approved"
        }

        with open("approved_scope.json", "w", encoding="utf-8") as file:
            json.dump(revised_scope, file, indent=4)

        print("Revised scope approved and saved!")

    else:
        report["approval_status"] = "rejected"
        print("Revised scope was not approved.")

    with open("change_report.json", "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

# Save proposal
def save_proposal(results, total_hours):

    proposal = {
        "project_name": "Business Website Development",
        "created_at": datetime.now().isoformat(),
        "requirements": results,
        "total_estimated_hours": total_hours,
        "note": "Estimates are preliminary and require technical review."
    }

    with open("project_scope.json", "w", encoding="utf-8") as file:
        json.dump(proposal, file, indent=4)

    print("\n========== PROJECT SCOPE ==========")

    for item in results:
        print("\nRequirement:", item["requirement"])
        print("Feasibility:", item["feasibility"])
        print("Estimated Hours:", item["estimated_hours"])

    print("\nTotal Estimated Hours:", total_hours)
    print("\nProposal saved in project_scope.json")




if __name__ == "__main__":

    print("===== MEETING TO SCOPE AGENT =====")

    transcript = read_transcript()
    requirements = extract_requirements(transcript)

    print("\nOriginal requirements:", len(requirements))

    results, total_hours = generate_scope(requirements)
    save_proposal(results, total_hours)

    followup_transcript = read_followup_transcript()
    followup_requirements = extract_requirements(followup_transcript)

    added, removed, unchanged = compare_requirements(
        requirements, followup_requirements
    )

    print("\n========== FOLLOW-UP COMPARISON ==========")

    print("\nNew requirements:")
    for item in added:
        print("+", item)

    print("\nRemoved requirements:")
    for item in removed:
        print("-", item)

    print("\nUnchanged requirements:")
    for item in unchanged:
        print("=", item)

    save_change_report(
        added, removed, unchanged, total_hours
    )


