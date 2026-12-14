import os
import random
import shutil

SOURCE_PATH = "cleaned_datasets/dataset-resized"
OUTPUT_PATH = "cleaned_datasets/split_dataset"

CATEGORIES = [
    "cardboard",
    "glass",
    "metal",
    "paper",
    "plastic",
    "trash"
]

IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".bmp", ".webp")

random.seed(42)

for category in CATEGORIES:

    category_path = os.path.join(SOURCE_PATH, category)

    images = [
        file for file in os.listdir(category_path)
        if file.lower().endswith(IMAGE_EXTENSIONS)
    ]

    random.shuffle(images)

    total = len(images)

    train_end = int(total * 0.70)
    validation_end = train_end + int(total * 0.15)

    train_images = images[:train_end]
    validation_images = images[train_end:validation_end]
    test_images = images[validation_end:]

    splits = {
        "train": train_images,
        "validation": validation_images,
        "test": test_images
    }

    for split_name, split_images in splits.items():

        destination = os.path.join(
            OUTPUT_PATH, split_name, category
        )

        for image in split_images:

            source_file = os.path.join(category_path, image)
            destination_file = os.path.join(destination, image)

            shutil.copy2(source_file, destination_file)

    print(f"{category}:")
    print(f"  Training: {len(train_images)}")
    print(f"  Validation: {len(validation_images)}")
    print(f"  Testing: {len(test_images)}")

print("\nDATASET SPLITTING COMPLETED!")