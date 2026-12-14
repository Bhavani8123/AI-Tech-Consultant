
import json

customer = {
    "customer_name": "Bhavani",
    "question": "How do I change my website logo?",
    "category": "Website Settings"
}

# Convert dictionary into JSON
json_data = json.dumps(customer, indent=4)

print(json_data)
