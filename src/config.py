
from pathlib import Path
import json

# Main project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Existing trained model
MODEL_PATH = (
    PROJECT_DIR
    / "model_training"
    / "saved_model"
    / "best_remake_model.keras"
)

# Existing class labels
LABELS_PATH = (
    PROJECT_DIR
    / "model_training"
    / "saved_model"
    / "class_names.json"
)

# Model configuration
IMG_HEIGHT = 224
IMG_WIDTH = 224
CHANNELS = 3

# Confidence threshold (initial setting; validate later)
CONFIDENCE_THRESHOLD = 0.60


def load_class_names():
    if not LABELS_PATH.exists():
        raise FileNotFoundError(
            f"Class labels not found: {LABELS_PATH}"
        )

    with open(LABELS_PATH, "r") as file:
        class_names = json.load(file)

    return class_names
