import os
os.environ["CUDA_VISIBLE_DEVICES"] = "1"

import torch
import torch.nn as nn
import pandas as pd
import json
import random
from torch.nn.utils.rnn import pad_sequence


# --------------------
# DEVICE
# --------------------
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("Using device:", device)

# --------------------
# LOAD DATA
# --------------------
df = pd.read_csv("dataset.csv")
df = df.sample(n=50000, random_state=42)

kaithi_texts = df["kaithi"].astype(str).tolist()
hindi_texts = df["hindi"].astype(str).tolist()

# --------------------
# VOCAB
# --------------------
all_text = "".join(kaithi_texts + hindi_texts)
chars = sorted(list(set(all_text)))

char2idx = {c: i for i, c in enumerate(chars)}
idx2char = {i: c for c, i in char2idx.items()}

# Save vocab
with open("vocab.json", "w", encoding="utf-8") as f:
    json.dump(char2idx, f, ensure_ascii=False)

vocab_size = len(chars)

# --------------------
# ENCODE / DECODE
# --------------------
def encode(text):
    return [char2idx[c] for c in text]

def decode(indices):
    return "".join([idx2char[i] for i in indices])

# --------------------
# MODEL
# --------------------
class Seq2Seq(nn.Module):
    def __init__(self, vocab_size, hidden_size=128):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, hidden_size)
        self.lstm = nn.LSTM(hidden_size, hidden_size, batch_first=True)
        self.fc = nn.Linear(hidden_size, vocab_size)

    def forward(self, x):
        x = self.embedding(x)
        out, _ = self.lstm(x)
        out = self.fc(out)
        return out

model = Seq2Seq(vocab_size).to(device)

# --------------------
# PAD INDEX
# --------------------
PAD_IDX = 0  # use 0 as padding

criterion = nn.CrossEntropyLoss(ignore_index=PAD_IDX)
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

epochs = 10
BATCH_SIZE = 64

# --------------------
# PREPARE DATA
# --------------------
pairs = list(zip(kaithi_texts, hindi_texts))

def create_batch(batch):
    x_batch = [torch.tensor(encode(k)) for k, _ in batch]
    y_batch = [torch.tensor(encode(h)) for _, h in batch]

    # pad separately first
    x_batch = pad_sequence(x_batch, batch_first=True, padding_value=PAD_IDX)
    y_batch = pad_sequence(y_batch, batch_first=True, padding_value=PAD_IDX)

    # 🔥 make both same length
    max_len = max(x_batch.size(1), y_batch.size(1))

    if x_batch.size(1) < max_len:
        pad = torch.full((x_batch.size(0), max_len - x_batch.size(1)), PAD_IDX)
        x_batch = torch.cat([x_batch, pad], dim=1)

    if y_batch.size(1) < max_len:
        pad = torch.full((y_batch.size(0), max_len - y_batch.size(1)), PAD_IDX)
        y_batch = torch.cat([y_batch, pad], dim=1)

    return x_batch.to(device), y_batch.to(device)

# --------------------
# TRAINING LOOP
# --------------------
for epoch in range(epochs):
    total_loss = 0

    random.shuffle(pairs)

    for i in range(0, len(pairs), BATCH_SIZE):
        batch = pairs[i:i + BATCH_SIZE]

        x, y = create_batch(batch)

        output = model(x)

        loss = criterion(output.view(-1, vocab_size), y.view(-1))

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        total_loss += loss.item()

    print(f"Epoch {epoch+1}, Loss: {total_loss:.4f}")

# --------------------
# SAVE MODEL
# --------------------
torch.save(model.state_dict(), "model.pth")
print("Model saved!")