
from pathlib import Path
from PIL import Image

base = Path("raw_datasets/FabNet-3k")

extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

total = 0
corrupted = 0
small_images = 0

print("\n========== FABRIC IMAGE QUALITY REPORT ==========")

for category in sorted(base.iterdir()):
    if not category.is_dir():
        continue

    print(f"\nCATEGORY: {category.name}")

    for file in category.rglob("*"):
        if not file.is_file() or file.suffix.lower() not in extensions:
            continue

        total += 1

        try:
            with Image.open(file) as img:
                width, height = img.size

                if width < 100 or height < 100:
                    small_images += 1

        except Exception:
            corrupted += 1
            print(f"Corrupted: {file}")

print("\n========== SUMMARY ==========")
print(f"Total images: {total}")
print(f"Corrupted images: {corrupted}")
print(f"Images smaller than 100x100: {small_images}")
print(f"Valid images: {total - corrupted}")
