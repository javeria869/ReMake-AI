
from pathlib import Path
from collections import defaultdict
import hashlib

BASE = Path("final_dataset_clean")

SPLITS = ["train", "validation", "test"]

EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

hash_groups = defaultdict(list)

for split in SPLITS:
    split_folder = BASE / split

    for image in split_folder.rglob("*"):
        if not image.is_file():
            continue

        if image.suffix.lower() not in EXTENSIONS:
            continue

        with open(image, "rb") as file:
            image_hash = hashlib.sha256(file.read()).hexdigest()

        category = image.parent.name

        hash_groups[image_hash].append(
            (split, category, str(image))
        )

cross_split = []
within_split = []

for image_hash, files in hash_groups.items():

    split_names = {item[0] for item in files}

    if len(files) > 1:

        if len(split_names) > 1:
            cross_split.append(files)
        else:
            within_split.append(files)

print("\n========== FINAL DUPLICATE REPORT ==========")

print("Cross-split duplicate groups:", len(cross_split))
print("Within-split duplicate groups:", len(within_split))

for group in cross_split:
    print("\nCROSS-SPLIT DUPLICATE:")
    for split, category, path in group:
        print(f"{split} | {category} | {path}")

print("\n========== CHECK COMPLETED ==========")
