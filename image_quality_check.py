import os
import pandas as pd
from PIL import Image

DATASET_PATH = "cleaned_datasets/dataset-resized"
REPORT_PATH = "cleaned_datasets/image_quality_report.csv"

IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".bmp", ".webp")

results = []

print("STARTING IMAGE QUALITY CHECK...\n")

for root, dirs, files in os.walk(DATASET_PATH):
    for filename in files:

        if filename.lower().endswith(IMAGE_EXTENSIONS):

            image_path = os.path.join(root, filename)
            category = os.path.basename(root)

            try:
                with Image.open(image_path) as img:
                    width, height = img.size
                    image_format = img.format
                    image_mode = img.mode

                file_size_kb = os.path.getsize(image_path) / 1024

                if width < 100 or height < 100:
                    status = "Review - Small Image"
                else:
                    status = "OK"

                results.append({
                    "filename": filename,
                    "category": category,
                    "width": width,
                    "height": height,
                    "format": image_format,
                    "mode": image_mode,
                    "file_size_kb": round(file_size_kb, 2),
                    "status": status
                })

            except Exception as error:
                results.append({
                    "filename": filename,
                    "category": category,
                    "width": None,
                    "height": None,
                    "format": None,
                    "mode": None,
                    "file_size_kb": None,
                    "status": "Invalid Image"
                })

                print("INVALID IMAGE:", image_path, error)

df = pd.DataFrame(results)

df.to_csv(REPORT_PATH, index=False)

print("\nIMAGE QUALITY CHECK COMPLETED")
print("--------------------------------")
print("Total images checked:", len(df))

if not df.empty:
    print("Images OK:", (df["status"] == "OK").sum())
    print("Small images:", (df["status"] == "Review - Small Image").sum())
    print("Invalid images:", (df["status"] == "Invalid Image").sum())

    print("\nAVERAGE DIMENSIONS BY CATEGORY:")
    print(df.groupby("category")[["width", "height"]].mean().round(2))

print("\nReport saved to:", REPORT_PATH)
