
from pathlib import Path
from PIL import Image
from collections import Counter

PROJECT_DIR = Path(__file__).resolve().parent

IMAGE_DIR = (
    PROJECT_DIR
    / "raw_datasets"
    / "realwaste"
    / "realwaste-main"
    / "RealWaste"
    / "Textile Trash"
)

extensions = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}

images = [
    p for p in IMAGE_DIR.iterdir()
    if p.is_file() and p.suffix.lower() in extensions
]

valid_images = []
corrupted_images = []
small_images = []
dimensions = Counter()
modes = Counter()

for path in images:
    try:
        with Image.open(path) as img:
            img.verify()

        # Reopen after verify to inspect metadata
        with Image.open(path) as img:
            width, height = img.size
            dimensions[(width, height)] += 1
            modes[img.mode] += 1

            valid_images.append(path)

            if width < 100 or height < 100:
                small_images.append(path)

    except Exception as error:
        corrupted_images.append((path, str(error)))

print("\n========== TEXTILE IMAGE QUALITY REPORT ==========")

print("Total images:", len(images))
print("Valid images:", len(valid_images))
print("Corrupted images:", len(corrupted_images))
print("Very small images (<100 px):", len(small_images))

print("\nIMAGE MODES:")
for mode, count in modes.most_common():
    print(mode, ":", count)

print("\nMOST COMMON DIMENSIONS:")
for size, count in dimensions.most_common(10):
    print(f"{size[0]} x {size[1]} : {count}")

if corrupted_images:
    print("\nCORRUPTED FILES:")
    for path, error in corrupted_images:
        print(path, error)

if small_images:
    print("\nSMALL IMAGES:")
    for path in small_images:
        print(path)

print("\nQUALITY CHECK COMPLETED.")
print("No original images were modified.")
