
from pathlib import Path

BASE = Path("final_dataset_clean")

SPLITS = ["train", "validation", "test"]

CLASSES = [
    "cardboard",
    "glass",
    "metal",
    "paper",
    "plastic",
    "trash",
    "fabric_textiles"
]

EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

grand_total = 0
valid_structure = True

print("\n========== FINAL DATASET REPORT ==========")

for split in SPLITS:
    print(f"\n{split.upper()}")

    split_total = 0

    for category in CLASSES:
        folder = BASE / split / category

        if not folder.exists():
            print(f"{category}: FOLDER MISSING")
            valid_structure = False
            continue

        images = [
            f for f in folder.rglob("*")
            if f.is_file() and f.suffix.lower() in EXTENSIONS
        ]

        count = len(images)
        print(f"{category}: {count} images")

        if count == 0:
            valid_structure = False

        split_total += count

    print(f"Total {split}: {split_total}")
    grand_total += split_total

print("\n========== FINAL SUMMARY ==========")
print(f"Total images: {grand_total}")
print(f"Classes: {len(CLASSES)}")
print(f"Folder structure valid: {valid_structure}")

if valid_structure:
    print("DATASET STRUCTURE VERIFIED!")
