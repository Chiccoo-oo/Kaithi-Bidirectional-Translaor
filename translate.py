import torch
import json

# --------------------
# DEVICE
# --------------------
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# --------------------
# LOAD VOCAB
# --------------------
with open("vocab.json", "r", encoding="utf-8") as f:
    char2idx = json.load(f)

idx2char = {int(v): k for k, v in char2idx.items()}
vocab_size = len(char2idx)

# --------------------
# MODEL
# --------------------
import torch.nn as nn

class Seq2Seq(nn.Module):
    def __init__(self, vocab_size, hidden_size=128):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, hidden_size)
        self.lstm = nn.LSTM(hidden_size, hidden_size, batch_first=True)
        self.fc = nn.Linear(hidden_size, vocab_size)

    def forward(self, x):
        x = self.embedding(x)
        out, _ = self.lstm(x)
        return self.fc(out)

model = Seq2Seq(vocab_size).to(device)
model.load_state_dict(torch.load("model.pth", map_location=device))
model.eval()

# --------------------
# FUNCTIONS
# --------------------
def encode(text):
    return [char2idx.get(c, 0) for c in text]

def decode(indices):
    return "".join([idx2char.get(i, "") for i in indices])

def translate(text):
    x = torch.tensor([encode(text)]).to(device)

    with torch.no_grad():
        output = model(x)

    pred = output.argmax(dim=2)[0].tolist()
    return decode(pred)