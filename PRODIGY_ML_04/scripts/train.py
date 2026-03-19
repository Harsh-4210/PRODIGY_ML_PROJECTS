import torch
import torch.nn as nn
import torch.optim as optim
import time
from tqdm import tqdm
from model import GestureCNN
from utils import get_dataloaders

# -----------------------------
# CONFIG
# -----------------------------
data_path = "data/leapGestRecog"   # Folder with 00,01,...09 gesture folders
epochs = 10
lr = 0.001
batch_size = 32

# -----------------------------
# DEVICE
# -----------------------------
device = "cuda" if torch.cuda.is_available() else "cpu"
print("⚡ Using device:", device)

# -----------------------------
# DATA
# -----------------------------
train_loader, class_map = get_dataloaders(data_path, batch_size=batch_size)
print("\n📌 Class Map:", class_map)
num_classes = len(class_map)

# -----------------------------
# MODEL
# -----------------------------
model = GestureCNN(num_classes=num_classes).to(device)
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=lr)

# -----------------------------
# TRAINING LOOP
# -----------------------------
print("\n🚀 Training Started...\n")

for epoch in range(1, epochs + 1):
    start_time = time.time()
    epoch_loss = 0
    correct = 0
    total = 0

    progress = tqdm(train_loader, desc=f"Epoch {epoch}/{epochs}", unit="batch")

    for images, labels in progress:
        images, labels = images.to(device), labels.to(device)

        # Forward
        outputs = model(images)
        loss = criterion(outputs, labels)

        # Backward
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        # Stats
        epoch_loss += loss.item()

        _, predicted = torch.max(outputs.data, 1)
        total += labels.size(0)
        correct += (predicted == labels).sum().item()

        progress.set_postfix(loss=loss.item(), accuracy=100 * correct / total)

    # Epoch Summary
    duration = time.time() - start_time
    epoch_accuracy = 100 * correct / total

    print(f"\n✅ Epoch {epoch}/{epochs} Completed")
    print(f"   Loss      : {epoch_loss:.4f}")
    print(f"   Accuracy  : {epoch_accuracy:.2f}%")
    print(f"   Time      : {duration:.2f} seconds\n")

# -----------------------------
# SAVE MODEL
# -----------------------------
torch.save(model.state_dict(), "gesture_cnn.pth")
print("💾 Model saved as gesture_cnn.pth\n")
print("🎉 Training Finished Successfully!")
