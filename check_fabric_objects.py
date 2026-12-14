
from pathlib import Path
from PIL import Image

BASE = Path("raw_datasets/Fabric_Objects")

EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}

total = 0

print("\n========== FABRIC OBJECTS REPORT ==========")

for folder in sorted(BASE.iterdir()):
    if not folder.is_dir():
        continue

    valid = 0
    invalid = 0

    for file in folder.iterdir():
        if file.suffix.lower() not in EXTENSIONS:
            continue

        try:
            with Image.open(file) as img:
                img.verify()
            valid += 1
        except Exception:
            invalid += 1

    total += valid

    print(f"\n{folder.name}")
    print(f"Valid images: {valid}")
    print(f"Corrupted images: {invalid}")

print("\n==========================================")
print("Total valid images:", total)
print("==========================================")
