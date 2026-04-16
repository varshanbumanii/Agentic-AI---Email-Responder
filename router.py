from predict import predict
from agents import query_agent, complaint_agent, escalation_agent
from memory import update_memory, should_escalate


def route_email(user_email, email_text):
    category = predict(email_text)

    # escalation rule
    if should_escalate(user_email):
        category = "Escalation"

    if category == "Query":
        response = query_agent(email_text)

    elif category == "Complaint":
        response = complaint_agent(email_text)

    elif category == "Escalation":
        response = escalation_agent(email_text)

    else:
        response = "Sorry, we couldn't process your request."

    # 🔥 update memory + logs
    update_memory(user_email, category, email_text, response)

    return category, response