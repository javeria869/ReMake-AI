
import os
import hashlib
import pandas as pd
from PIL import Image

# Folder containing cleaned images
DATASET_PATH = "cleaned_datasets/dataset-resized"

# Store duplicate report here
REPORT_PATH = "cleaned_datasets/duplicate_report.csv"

# Supported image formats
IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".bmp", ".webp")

# Store image hashes
image_hashes = {}

# Store duplicate information
duplicates = []

print("STARTING DUPLICATE IMAGE CHECK...\n")

for root, dirs, files in os.walk(DATASET_PATH):

    for filename in files:

        if filename.lower().endswith(IMAGE_EXTENSIONS):

            image_path = os.path.join(root, filename)

            try:
                # Open image and calculate its hash
                with Image.open(image_path) as img:
                    img = img.convert("RGB")
                    image_hash = hashlib.sha256(
                        img.tobytes()
                    ).hexdigest()

                # Check whether this image already exists
                if image_hash in image_hashes:

                    duplicates.append({
                        "duplicate_image": image_path,
                        "original_image": image_hashes[image_hash]
                    })

                    print("DUPLICATE FOUND:", image_path)

                else:
                    image_hashes[image_hash] = image_path

            except Exception as e:
                print("ERROR:", image_path, "|", e)

# Save duplicate report
df = pd.DataFrame(
    duplicates,
    columns=["duplicate_image", "original_image"]
)

df.to_csv(REPORT_PATH, index=False)

# Final results
print("\nDUPLICATE CHECK COMPLETED")
print("-------------------------")
print("Unique images:", len(image_hashes))
print("Duplicate images:", len(duplicates))
print("Report saved to:", REPORT_PATH)
