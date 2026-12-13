
import tensorflow as tf
import numpy as np

from src.config import MODEL_PATH, load_class_names
from src.preprocessing import preprocess_image


_model = None
_class_names = None


def _load_models():

    global _model, _class_names

    if _model is None:

        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Trained model not found: {MODEL_PATH}"
            )

        print("Loading ReMake AI model...")

        _model = tf.keras.models.load_model(
            MODEL_PATH,
            compile=False
        )

        _class_names = load_class_names()

        if _model.output_shape[-1] != len(_class_names):
            raise ValueError(
                "Model output count does not match class labels."
            )

        print("Model loaded successfully!")
        print("Classes:", _class_names)

    return _model


def analyze(image):

    model = _load_models()

    processed_image = preprocess_image(image)

    predictions = model.predict(
        processed_image,
        verbose=0
    )[0]

    predicted_index = int(np.argmax(predictions))

    predicted_class = _class_names[predicted_index]

    confidence = float(predictions[predicted_index])

    all_predictions = {
        _class_names[i]: float(predictions[i])
        for i in range(len(_class_names))
    }

    sorted_predictions = sorted(
        all_predictions.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return {
        "status": "ok",
        "material": predicted_class,
        "confidence": confidence,
        "all_predictions": all_predictions,
        "top_predictions": sorted_predictions[:3],
        "is_confident": confidence >= 0.60
    }
