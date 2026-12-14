import tensorflow as tf
import numpy as np

from src.config import MODEL_PATH, CONFIDENCE_THRESHOLD, load_class_names
from src.preprocessing import preprocess_image


_model = None
_class_names = None
_object_model = None
_clip = None

CLASS_PROMPTS = {
    "cardboard": [
        "a thick brown corrugated cardboard box",
        "a torn piece of corrugated cardboard with ridged layers",
        "a thick brown shipping carton",
    ],
    "paper": [
        "a thin flat sheet of paper",
        "a blank white sheet of printer paper",
        "a page of a notebook with lines or handwriting",
        "a stack of newspapers, magazines or printed pages",
        "a crumpled or folded sheet of writing paper",
    ],
    "trash": [
        "a pile of garbage and litter",
        "an empty chips packet or snack wrapper",
        "a crumpled used tissue or napkin",
        "leftover food waste and peels",
        "mixed rubbish in a dustbin",
        "a dirty crushed piece of litter on the ground",
    ],
    "fabric_textiles": [
        "a clean folded piece of cloth",
        "a shirt, trousers or other clothing",
        "a towel or woven textile with visible threads",
    ],
    "glass": [
        "a transparent glass jar",
        "a glass bottle",
        "a drinking glass",
    ],
    "metal": [
        "a metal tin can",
        "an aluminium drink can",
        "a steel or iron metal object",
    ],
    "plastic": [
        "a plastic bottle",
        "a plastic tube or lotion container",
        "a plastic box or cup",
    ],
}

OTHER_PROMPTS = [
    "a photo of an empty wall",
    "a photo of the sky",
    "a photo of an outdoor landscape with trees and a road",
    "a photo of a room interior",
    "a photo of a person or a face",
    "a photo of an animal",
    "a completely dark or blank photo",
]


def _load_models():
    global _model, _class_names

    if _model is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(f"Trained model not found: {MODEL_PATH}")

        _model = tf.keras.models.load_model(MODEL_PATH, compile=False)
        _class_names = load_class_names()

        if _model.output_shape[-1] != len(_class_names):
            raise ValueError("Model output count does not match class labels.")

    return _model


def _clip_scores(image, prompts):
    global _clip
    try:
        from transformers import CLIPModel, CLIPProcessor

        if _clip is None:
            name = "openai/clip-vit-base-patch32"
            _clip = (
                CLIPModel.from_pretrained(name),
                CLIPProcessor.from_pretrained(name),
            )

        model, processor = _clip
        inputs = processor(
            text=prompts,
            images=image.convert("RGB"),
            return_tensors="pt",
            padding=True,
        )
        return model(**inputs).logits_per_image.softmax(dim=1)[0].tolist()

    except Exception as error:
        print("CLIP unavailable:", error)
        return None


def has_material(image):
    materials = [p for group in CLASS_PROMPTS.values() for p in group]
    probs = _clip_scores(image, materials + OTHER_PROMPTS)
    if probs is None:
        return True
    return sum(probs[len(materials):]) < 0.5


def clip_material(image):
    """(class, score) chosen by CLIP, or None if CLIP is unavailable."""
    prompts = [p for group in CLASS_PROMPTS.values() for p in group]
    probs = _clip_scores(image, prompts)
    if probs is None:
        return None

    totals, start = {}, 0
    for name, group in CLASS_PROMPTS.items():
        totals[name] = sum(probs[start:start + len(group)])
        start += len(group)

    best = max(totals, key=totals.get)
    return best, totals[best]


def identify_object(image):
    global _object_model
    if not has_material(image):
        return "nothing reusable", 0.0

    mv2 = tf.keras.applications.mobilenet_v2
    if _object_model is None:
        _object_model = mv2.MobileNetV2(weights="imagenet")

    x = np.asarray(image.convert("RGB"), dtype="float32")
    x = tf.image.resize(x, (224, 224))
    x = mv2.preprocess_input(tf.expand_dims(x, 0))
    top = mv2.decode_predictions(
        _object_model.predict(x, verbose=0), top=1
    )[0][0]

    return top[1].replace("_", " "), float(top[2])


def _result(material, confidence, all_predictions):
    return {
        "status": "ok",
        "material": material,
        "confidence": confidence,
        "all_predictions": all_predictions,
        "top_predictions": sorted(
            all_predictions.items(), key=lambda item: item[1], reverse=True
        )[:3],
        "is_confident": confidence >= CONFIDENCE_THRESHOLD,
    }


def analyze(image):
    model = _load_models()

    if not has_material(image):
        return _result("no_material", 0.0, {c: 0.0 for c in _class_names})

    predictions = model.predict(preprocess_image(image), verbose=0)[0]
    all_predictions = {
        _class_names[i]: float(predictions[i])
        for i in range(len(_class_names))
    }

    choice = clip_material(image)
    if choice is None:
        best = max(all_predictions, key=all_predictions.get)
        choice = best, all_predictions[best]

    return _result(choice[0], choice[1], all_predictions)