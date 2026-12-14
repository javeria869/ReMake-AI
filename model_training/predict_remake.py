
import tensorflow as tf
import numpy as np
import json

from pathlib import Path
from tensorflow.keras.utils import load_img, img_to_array

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = PROJECT_DIR / "model_training" / "saved_model"

MODEL_PATH = MODEL_DIR / "best_remake_model.keras"
CLASS_PATH = MODEL_DIR / "class_names.json"

IMG_SIZE = (224, 224)

# Load trained model
print("Loading ReMake AI model...")

model = tf.keras.models.load_model(MODEL_PATH)

with open(CLASS_PATH, "r") as file:
    class_names = json.load(file)

print("Model loaded successfully!")
print("Available categories:", class_names)

# Ask user for image
image_path = input(
    "\nEnter the full path of your image: "
).strip().strip('"')

image_path = Path(image_path)

if not image_path.exists():
    print("Error: Image file not found!")
    raise SystemExit

# Load and prepare image
img = load_img(
    image_path,
    target_size=IMG_SIZE
)

img_array = img_to_array(img)
img_array = np.expand_dims(img_array, axis=0)

# Predict
print("\nAnalyzing image...")

predictions = model.predict(img_array, verbose=0)[0]

predicted_index = np.argmax(predictions)
predicted_class = class_names[predicted_index]
confidence = predictions[predicted_index] * 100

# Display result
print("\n========== ReMake AI RESULT ==========")
print("Predicted Category:", predicted_class)
print(f"Confidence: {confidence:.2f}%")

print("\nTop 3 Predictions:")

top_indices = np.argsort(predictions)[::-1][:3]

for index in top_indices:
    print(
        f"{class_names[index]}: "
        f"{predictions[index] * 100:.2f}%"
    )

print("\nImage prediction completed!")
