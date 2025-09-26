import os
import math
from datasets import load_from_disk, DatasetDict
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    TrainingArguments,
    Trainer,
    DataCollatorWithPadding,
)
import numpy as np
from sklearn.metrics import accuracy_score, precision_recall_fscore_support

# -------- Config --------
MODEL_NAME = "prajjwal1/bert-tiny"
TOKENIZED_DIR_TRAIN = "data/tokenized_mobilebert/train"
TOKENIZED_DIR_TEST  = "data/tokenized_mobilebert/test"
OUT_DIR = "outputs/mobilebert-no-lora"
os.makedirs(OUT_DIR, exist_ok=True)

# Training hyperparams (adjust for CPU)
EPOCHS = 1                            #thay doi
PER_DEVICE_BATCH_SIZE = 2   # nếu OOM giảm xuống 4 hoặc 2      thay doi
GRADIENT_ACCUMULATION_STEPS = 1  # effective batch = 8*4 = 32    thay doi
LR = 1e-5
WEIGHT_DECAY = 0.01
WARMUP_STEPS = 100
MAX_STEPS = -1  # giữ -1 để train theo epochs
SAVE_STRATEGY = "epoch"
EVAL_STRATEGY = "epoch"
LOGGING_STEPS = 100
SEED = 42

# -------- Load tokenized datasets --------
print("🔁 Loading tokenized datasets from disk...")


train_ds = load_from_disk(TOKENIZED_DIR_TRAIN)
test_ds  = load_from_disk(TOKENIZED_DIR_TEST)

if "token_type_ids" in train_ds.column_names:
    train_ds = train_ds.remove_columns(["token_type_ids"])
    test_ds  = test_ds.remove_columns(["token_type_ids"])

print("Train size:", len(train_ds), "Test size:", len(test_ds))
print("Columns:", train_ds.column_names)

# -------- Load tokenizer and base model --------
print("📥 Loading tokenizer and base model...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

# Use SequenceClassification model
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME, num_labels=2)

# -------- Data collator --------
data_collator = DataCollatorWithPadding(tokenizer, pad_to_multiple_of=None)

# -------- Metrics --------
def compute_metrics(eval_preds):
    logits, labels = eval_preds
    preds = np.argmax(logits, axis=-1)
    acc = accuracy_score(labels, preds)
    p, r, f1, _ = precision_recall_fscore_support(labels, preds, average='binary', zero_division=0)
    return {"accuracy": acc, "precision": p, "recall": r, "f1": f1}

# -------- TrainingArguments --------
training_args = TrainingArguments(
    output_dir=OUT_DIR,
    eval_strategy=EVAL_STRATEGY,
    save_strategy=SAVE_STRATEGY,
    per_device_train_batch_size=PER_DEVICE_BATCH_SIZE,
    per_device_eval_batch_size=PER_DEVICE_BATCH_SIZE,
    gradient_accumulation_steps=GRADIENT_ACCUMULATION_STEPS,
    num_train_epochs=EPOCHS,
    learning_rate=LR,
    weight_decay=WEIGHT_DECAY,
    warmup_steps=WARMUP_STEPS,
    logging_steps=LOGGING_STEPS,
    fp16=False,               
    seed=SEED,
    load_best_model_at_end=True,
    metric_for_best_model="f1",
    greater_is_better=True,
    remove_unused_columns=False,  # giữ để Trainer không tự remove input_ids...
    report_to="none",
    max_grad_norm=1.0,
        # tránh cần logging external
)

# -------- Trainer --------
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_ds,
    eval_dataset=test_ds,
    tokenizer=tokenizer,
    data_collator=data_collator,
    compute_metrics=compute_metrics
)

# -------- Train --------
print("▶️ Bắt đầu training...")
trainer.train()

# Save final model
print("💾 Lưu model...")
trainer.save_model(OUT_DIR)

print("✅ Training hoàn tất. Outputs:", OUT_DIR)

while True:
    user_text = input("\n✍️ Nhập bài báo để phân loại (hoặc gõ 'exit' để thoát):\n")
    if user_text.strip().lower() == "exit":
        break

    inputs = tokenizer(user_text, return_tensors="pt", truncation=True, padding=True, max_length=256)

    with torch.no_grad():
        outputs = model(**inputs)
        pred = torch.argmax(outputs.logits, dim=1).item()

    label = "📰 Tin Thật ✅" if pred == 1 else "🚨 Tin Giả ❌"
    print(f"🔮 Dự đoán: {label}")



