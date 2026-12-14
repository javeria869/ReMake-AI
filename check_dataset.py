
from pathlib import Path

base = Path("cleaned_datasets/split_dataset")

splits = ["train", "validation", "test"]
extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

grand_total = 0

print("\n========== DATASET REPORT ==========")

for split in splits:
    folder = base / split

    print(f"\n{split.upper()}")

    if not folder.exists():
        print("Folder not found!")
        continue

    split_total = 0

    for class_folder in sorted(folder.iterdir()):
        if class_folder.is_dir():
            count = sum(
                1 for file in class_folder.rglob("*")
                if file.is_file() and file.suffix.lower() in extensions
            )

            print(f"{class_folder.name}: {count} images")
            split_total += count

    print(f"Total {split}: {split_total}")
    grand_total += split_total

print("\n========== GRAND TOTAL ==========")
print(f"Total images: {grand_total}")
