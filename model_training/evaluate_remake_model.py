
import tensorflow as tf
import numpy as np
import json
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    accuracy_score
)

# ==========================================
# PROJECT PATHS
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent
TEST_DIR = PROJECT_DIR / "final_dataset_clean" / "test"
MODEL_DIR = PROJECT_DIR / "model_training" / "saved_model"
RESULT_DIR = PROJECT_DIR / "model_training" / "baseline_evaluation"

MODEL_PATH = MODEL_DIR / "best_remake_model.keras"
CLASS_PATH = MODEL_DIR / "class_names.json"

RESULT_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================
# SETTINGS
# ==========================================

IMG_SIZE = (224, 224)
BATCH_SIZE = 32

# ==========================================
# LOAD MODEL AND CLASS NAMES
# ==========================================

print("Loading trained model...")

model = tf.keras.models.load_model(MODEL_PATH)

with open(CLASS_PATH, "r") as file:
    class_names = json.load(file)

print("Model loaded successfully!")
print("Classes:", class_names)

if model.output_shape[-1] != len(class_names):
    raise ValueError("Model output count does not match class names!")

# ==========================================
# LOAD TEST DATASET
# ==========================================

print("\nLoading test dataset...")

test_ds = tf.keras.utils.image_dataset_from_directory(
    TEST_DIR,
    class_names=class_names,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False,
    label_mode="int"
)

# ==========================================
# ACTUAL LABELS
# ==========================================

y_true = np.concatenate([
    labels.numpy() for images, labels in test_ds
])

# ==========================================
# GENERATE PREDICTIONS
# ==========================================

print("\nGenerating predictions...")

predictions = model.predict(test_ds, verbose=1)
y_pred = np.argmax(predictions, axis=1)

# ==========================================
# ACCURACY
# ==========================================

accuracy = accuracy_score(y_true, y_pred)

print("\nTEST ACCURACY")
print("=" * 60)
print(f"Accuracy: {accuracy * 100:.2f}%")

# ==========================================
# CLASSIFICATION REPORT
# ==========================================

print("\nCLASSIFICATION REPORT")
print("=" * 60)

labels = list(range(len(class_names)))

report = classification_report(
    y_true,
    y_pred,
    labels=labels,
    target_names=class_names,
    digits=4,
    zero_division=0
)

print(report)

with open(RESULT_DIR / "classification_report.txt", "w") as file:
    file.write(f"Test Accuracy: {accuracy * 100:.2f}%\n\n")
    file.write(report)

# ==========================================
# CONFUSION MATRIX
# ==========================================

cm = confusion_matrix(
    y_true,
    y_pred,
    labels=labels
)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=class_names
)

fig, ax = plt.subplots(figsize=(10, 8))

disp.plot(
    cmap="Blues",
    xticks_rotation=45,
    ax=ax,
    values_format="d"
)

plt.title("ReMake AI - Baseline Confusion Matrix")
plt.tight_layout()

plt.savefig(
    RESULT_DIR / "confusion_matrix.png",
    dpi=300
)

plt.close()

# Save confusion matrix values
np.savetxt(
    RESULT_DIR / "confusion_matrix.csv",
    cm,
    delimiter=",",
    fmt="%d"
)

# ==========================================
# COMPLETION
# ==========================================

print("\nEvaluation completed successfully!")
print("Test images:", len(y_true))
print("Results saved in:", RESULT_DIR)
