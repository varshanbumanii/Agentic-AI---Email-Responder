# llm.py

def generate_response(category, email, tone):

    if category == "Query":
        return f"""Hi there,

Thank you for reaching out to us 💛

We’re happy to help with your query:
"{email}"

Our team will get back to you shortly with the right information.

Warm regards,  
Candle Care Team ✨
"""

    elif category == "Complaint":
        return f"""Hello,

We’re really sorry to hear about your experience.

Regarding your concern:
"{email}"

This is not the experience we want for our customers, and we truly understand your frustration. Our team is actively working on resolving this as quickly as possible.

Thank you for your patience 💛

Sincerely,  
Support Team
"""

    elif category == "Escalation":
        return f"""Dear Customer,

We sincerely apologize for the inconvenience caused.

Your concern:
"{email}"

This has been escalated to our priority support team, and we are treating this with urgency to ensure a proper resolution.

Thank you for bringing this to our attention.

Warm regards,  
Senior Support Team
"""

    else:
        return f"""Hi,

Thank you for reaching out.

We have received your message:
"{email}"

Our team will review it and get back to you shortly.

Best regards,  
Support Team
"""