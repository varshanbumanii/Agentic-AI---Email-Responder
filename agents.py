from llm import generate_response


def detect_tone(email):
    email = email.lower()

    if any(word in email for word in ["angry", "unacceptable", "immediately", "refund now"]):
        return "angry"
    elif any(word in email for word in ["frustrated", "waiting", "delay"]):
        return "frustrated"
    elif any(word in email for word in ["not sure", "confused", "clarify"]):
        return "confused"
    else:
        return "neutral"


def query_agent(email):
    tone = detect_tone(email)
    return generate_response("Query", email, tone)


def complaint_agent(email):
    tone = detect_tone(email)
    return generate_response("Complaint", email, tone)


def escalation_agent(email):
    tone = detect_tone(email)
    return generate_response("Escalation", email, tone)