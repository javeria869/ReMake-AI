
import matplotlib.pyplot as plt
from pathlib import Path

# Save location
PROJECT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_DIR / "model_training" / "saved_model"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Results from your completed training
epochs = list(range(1, 11))

training_accuracy = [
    0.7740, 0.8950, 0.9205, 0.9229, 0.9351,
    0.9460, 0.9439, 0.9500, 0.9548, 0.9519
]

validation_accuracy = [
    0.8907, 0.8919, 0.9006, 0.9168, 0.9180,
    0.9217, 0.9155, 0.9217, 0.9230, 0.9205
]

training_loss = [
    0.6621, 0.3100, 0.2489, 0.2179, 0.1938,
    0.1762, 0.1623, 0.1507, 0.1391, 0.1355
]

validation_loss = [
    0.3422, 0.2903, 0.2683, 0.2414, 0.2382,
    0.2381, 0.2335, 0.2199, 0.2184, 0.2168
]

# Accuracy graph
plt.figure(figsize=(9, 5))

plt.plot(epochs, training_accuracy, marker="o",
         label="Training Accuracy")

plt.plot(epochs, validation_accuracy, marker="o",
         label="Validation Accuracy")

plt.title("ReMake AI - Training and Validation Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.xticks(epochs)
plt.ylim(0, 1)
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "accuracy_graph.png",
    dpi=300
)

plt.show()

# Loss graph
plt.figure(figsize=(9, 5))

plt.plot(epochs, training_loss, marker="o",
         label="Training Loss")

plt.plot(epochs, validation_loss, marker="o",
         label="Validation Loss")

plt.title("ReMake AI - Training and Validation Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.xticks(epochs)
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "loss_graph.png",
    dpi=300
)

plt.show()

print("Graphs generated successfully!")
print("Saved in:", OUTPUT_DIR)
