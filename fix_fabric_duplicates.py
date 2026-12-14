
from pathlib import Path
from collections import defaultdict
import hashlib
import random
import shutil

BASE = Path("D:/Data_Cleaning_Project")

SOURCE = BASE / "raw_datasets" / "FabNet-3k"
OLD_DATASET = BASE / "final_dataset"
NEW_DATASET = BASE / "final_dataset_clean"

EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

random.seed(42)

# Step 1: Copy the existing six classes.
classes = [
    "cardboard", "glass", "metal",
    "paper", "plastic", "trash"
]

splits = ["train", "validation", "test"]

for split in splits:
    for category in classes:
        source = OLD_DATASET / split / category
        destination = NEW_DATASET / split / category

        destination.mkdir(parents=True, exist_ok=True)

        for image in source.iterdir():
            if image.is_file():
                shutil.copy2(image, destination / image.name)

# Step 2: Collect fabric images and calculate hashes.
unique_images = {}
duplicate_count = 0

for category in ["Cotton", "Linen", "Polyester", "Silk", "Wool"]:
    folder = SOURCE / category

    for image in folder.rglob("*"):
        if not image.is_file() or image.suffix.lower() not in EXTENSIONS:
            continue

        with open(image, "rb") as file:
            image_hash = hashlib.sha256(file.read()).hexdigest()

        if image_hash not in unique_images:
            unique_images[image_hash] = image
        else:
            duplicate_count += 1

# Step 3: Shuffle only unique fabric images.
fabric_images = list(unique_images.values())
random.shuffle(fabric_images)

total = len(fabric_images)

train_end = int(total * 0.70)
validation_end = int(total * 0.85)

fabric_splits = {
    "train": fabric_images[:train_end],
    "validation": fabric_images[train_end:validation_end],
    "test": fabric_images[validation_end:]
}

# Step 4: Copy unique images into a fresh dataset.
for split, images in fabric_splits.items():

    destination = NEW_DATASET / split / "fabric_textiles"
    destination.mkdir(parents=True, exist_ok=True)

    for index, image in enumerate(images):
        filename = f"fabric_{index:05d}{image.suffix.lower()}"

        shutil.copy2(image, destination / filename)

# Step 5: Print results.
print("\n========== CLEAN FABRIC DATASET ==========")
print(f"Original fabric images: {total + duplicate_count}")
print(f"Exact duplicates removed: {duplicate_count}")
print(f"Unique fabric images: {total}")

for split in splits:
    folder = NEW_DATASET / split / "fabric_textiles"

    count = sum(
        1 for f in folder.iterdir()
        if f.is_file()
    )

    print(f"{split}: {count} images")

print("\nNew dataset created:", NEW_DATASET)
print("Original datasets remain unchanged.")
