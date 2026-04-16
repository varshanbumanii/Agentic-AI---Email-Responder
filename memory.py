# memory.py

user_memory = {}
email_logs = []   # 🔥 NEW


def update_memory(user_email, category, email_text, response):
    
    if user_email not in user_memory:
        user_memory[user_email] = {
            "query": 0,
            "complaint": 0,
            "escalation": 0
        }

    if category == "Query":
        user_memory[user_email]["query"] += 1
    elif category == "Complaint":
        user_memory[user_email]["complaint"] += 1
    elif category == "Escalation":
        user_memory[user_email]["escalation"] += 1

    # 🔥 store log
    email_logs.append({
        "user": user_email,
        "category": category,
        "email": email_text,
        "response": response
    })


def get_logs():
    return email_logs


def should_escalate(user_email):
    history = user_memory.get(user_email)

    if not history:
        return False

    return history["complaint"] >= 2