
from pathlib import Path

base = Path("raw_datasets/FabNet-3k")

extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

grand_total = 0

print("\n========== FABRIC DATASET REPORT ==========")

for category in sorted(base.iterdir()):
    if category.is_dir():
        images = [
            file for file in category.rglob("*")
            if file.is_file() and file.suffix.lower() in extensions
        ]

        print(f"{category.name}: {len(images)} images")
        grand_total += len(images)

print("\n===========================================")
print(f"TOTAL FABRIC IMAGES: {grand_total}")
