import torch
from transformers import BertTokenizer, BertForSequenceClassification

import os

model_path = os.path.abspath("../models/classifier")

tokenizer = BertTokenizer.from_pretrained(model_path)
model = BertForSequenceClassification.from_pretrained(model_path)

labels = ["Query", "Complaint", "Escalation"]

def predict(email):
    inputs = tokenizer(email, return_tensors="pt", truncation=True, padding=True)

    with torch.no_grad():
        outputs = model(**inputs)

    logits = outputs.logits
    predicted_class = torch.argmax(logits, dim=1).item()

    return labels[predicted_class]


# Test
if __name__ == "__main__":
    email = "My candle arrived broken and I’m really upset about it."
    print("Prediction:", predict(email))