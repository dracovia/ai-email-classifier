
def classify_email(text):
    text = text.lower()

    categories = {
        "Complaint": ["damaged", "angry", "bad service", "broken", "late", "refund"],
        "Meeting": ["meeting", "schedule", "appointment", "call", "available"],
        "Technical Issue": ["error", "not working", "bug", "crash", "failed"],
        "Request": ["request", "need", "please", "could you", "can you"]
    }

    best_category = "General Inquiry"
    best_score = 0
    detected_keywords = []

    for category, keywords in categories.items():
        score = 0
        matched_words = []

        for keyword in keywords:
            if keyword in text:
                score += 1
                matched_words.append(keyword)

        if score > best_score:
            best_score = score
            best_category = category
            detected_keywords = matched_words

    if best_score == 0:
        priority = "Low"
        confidence = "Low"
    elif best_score == 1:
        priority = "Medium"
        confidence = "Medium"
    else:
        priority = "High"
        confidence = "High"

    return best_category, priority, confidence, detected_keywords


def generate_reply(category):
    replies = {
        "Complaint": "We are sorry for the inconvenience. We will investigate the issue and get back to you shortly.",
        "Meeting": "Thank you for your message. Please share your availability so we can schedule a suitable time.",
        "Technical Issue": "Thank you for reporting the issue. Our technical team will review it and follow up soon.",
        "Request": "Thank you for your request. We will review it and get back to you shortly.",
        "General Inquiry": "Thank you for reaching out. We will respond to your inquiry as soon as possible."
    }

    return replies[category]


if __name__ == "__main__":
    email_text = input("Paste the email/message here:\n")

    category, priority, confidence, detected_keywords = classify_email(email_text)
    reply = generate_reply(category)

    print("\n--- Analysis Result ---")
    print("Category:", category)
    print("Priority:", priority)
    print("Confidence:", confidence)
    print("Detected Keywords:", detected_keywords)
    print("Suggested Reply:", reply)