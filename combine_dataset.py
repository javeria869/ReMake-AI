
from pathlib import Path
import shutil
import random

random.seed(42)

BASE = Path("D:/Data_Cleaning_Project")

SOURCE = BASE / "cleaned_datasets" / "split_dataset"
FABRIC_SOURCE = BASE / "raw_datasets" / "FabNet-3k"
DESTINATION = BASE / "final_dataset"

EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

SPLITS = ["train", "validation", "test"]

CLASSES = [
    "cardboard",
    "glass",
    "metal",
    "paper",
    "plastic",
    "trash"
]

# Step 1: Copy the existing six classes.
for split in SPLITS:
    for category in CLASSES:
        source_folder = SOURCE / split / category
        destination_folder = DESTINATION / split / category

        if not source_folder.exists():
            raise FileNotFoundError(source_folder)

        for image in source_folder.rglob("*"):
            if image.is_file() and image.suffix.lower() in EXTENSIONS:
                shutil.copy2(
                    image,
                    destination_folder / image.name
                )

# Step 2: Collect all fabric images.
fabric_images = []

for category in ["Cotton", "Linen", "Polyester", "Silk", "Wool"]:
    folder = FABRIC_SOURCE / category

    if not folder.exists():
        raise FileNotFoundError(folder)

    fabric_images.extend([
        image for image in folder.rglob("*")
        if image.is_file() and image.suffix.lower() in EXTENSIONS
    ])

random.shuffle(fabric_images)

# Step 3: Split fabric images 70/15/15.
total = len(fabric_images)

train_end = int(total * 0.70)
validation_end = int(total * 0.85)

fabric_splits = {
    "train": fabric_images[:train_end],
    "validation": fabric_images[train_end:validation_end],
    "test": fabric_images[validation_end:]
}

# Step 4: Copy fabric images.
for split, images in fabric_splits.items():
    destination_folder = DESTINATION / split / "fabric_textiles"

    for index, image in enumerate(images):
        new_name = f"fabric_{index:05d}{image.suffix.lower()}"

        shutil.copy2(
            image,
            destination_folder / new_name
        )

print("\nDataset preparation completed!")

for split in SPLITS:
    print(f"\n{split.upper()}")

    for category in CLASSES + ["fabric_textiles"]:
        folder = DESTINATION / split / category

        count = sum(
            1 for image in folder.iterdir()
            if image.is_file() and image.suffix.lower() in EXTENSIONS
        )

        print(f"{category}: {count}")

print("\nOriginal datasets were not modified.")
