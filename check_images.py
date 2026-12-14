
import os
from collections import Counter

base_folder = "raw_datasets"

image_extensions = (
    ".jpg", ".jpeg", ".png",
    ".bmp", ".gif", ".webp"
)

for dataset in os.listdir(base_folder):

    dataset_path = os.path.join(base_folder, dataset)

    if not os.path.isdir(dataset_path):
        continue

    print("\n" + "=" * 55)
    print("DATASET:", dataset)
    print("=" * 55)

    image_count = 0
    extension_count = Counter()
    folder_count = Counter()

    for root, dirs, files in os.walk(dataset_path):

        dirs[:] = [
            d for d in dirs
            if d != "__MACOSX"
        ]

        for filename in files:

            if filename.startswith("."):
                continue

            ext = os.path.splitext(filename)[1].lower()

            if ext in image_extensions:
                image_count += 1
                extension_count[ext] += 1

                category = os.path.basename(root)
                folder_count[category] += 1

    print("Total images:", image_count)
    print("Image formats:", dict(extension_count))
    print("Folder distribution:", dict(folder_count))

print("\nIMAGE INSPECTION COMPLETED")
