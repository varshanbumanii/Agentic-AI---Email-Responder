import pandas as pd
import torch
from sklearn.model_selection import train_test_split
from transformers import BertTokenizer, BertForSequenceClassification, Trainer, TrainingArguments
from datasets import Dataset

# Load dataset
df = pd.read_csv("../data/candle_support_dataset_v2.csv")

# Encode labels
label_map = {"Query": 0, "Complaint": 1, "Escalation": 2}
df["label"] = df["category"].map(label_map)

# Split data
train_df, val_df = train_test_split(df, test_size=0.1, random_state=42)

train_dataset = Dataset.from_pandas(train_df)
val_dataset = Dataset.from_pandas(val_df)

# Load tokenizer
tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")

def tokenize(example):
    return tokenizer(
    example["customer_email"],
    padding="max_length",
    truncation=True,
    max_length=64   # 👈 ADD THIS
)

train_dataset = train_dataset.map(tokenize, batched=True)
val_dataset = val_dataset.map(tokenize, batched=True)

train_dataset.set_format(type="torch", columns=["input_ids", "attention_mask", "label"])
val_dataset.set_format(type="torch", columns=["input_ids", "attention_mask", "label"])

# Load model
model = BertForSequenceClassification.from_pretrained(
    "prajjwal1/bert-tiny",
    num_labels=3
)
# Training args
training_args = TrainingArguments(
    output_dir="../models/classifier",
    learning_rate=2e-5,
    per_device_train_batch_size=16,
    num_train_epochs=1,
)

# Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=val_dataset,
)

# Train
trainer.train()

# Save model
model.save_pretrained("../models/classifier")
tokenizer.save_pretrained("../models/classifier")

print("✅ Training complete!")