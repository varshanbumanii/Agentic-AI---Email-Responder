import ollama


def generate_response(category, email, tone):

    if category == "Query":
        instruction = "Help the customer with their query clearly and politely."
    elif category == "Complaint":
        instruction = "Apologize sincerely and offer a clear resolution."
    else:
        instruction = "Handle this escalated issue with urgency and professionalism."

    prompt = f"""
You are a warm, friendly customer support assistant for a premium candle brand.

Customer email:
"{email}"

Customer tone: {tone}

Instruction:
{instruction}

Write a natural, human-like email reply.
Keep it warm, empathetic, and professional.
Do NOT sound robotic.
"""

    response = ollama.chat(
        model="mistral",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]