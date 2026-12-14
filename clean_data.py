
import os
import shutil
import pandas as pd
from PIL import Image

# =====================================
# 1. DEFINE FOLDER PATHS
# =====================================

source = os.path.join(
    "raw_datasets",
    "dataset-resized",
    "dataset-resized"
)

destination = os.path.join(
    "cleaned_datasets",
    "dataset-resized"
)

# =====================================
# 2. DEFINE IMAGE CATEGORIES
# =====================================

categories = [
    "cardboard",
    "glass",
    "metal",
    "paper",
    "plastic",
    "trash"
]

extensions = (
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".webp"
)

# Create output directory
os.makedirs(destination, exist_ok=True)

# Store cleaning results
report = []

# =====================================
# 3. CLEAN EACH CATEGORY
# =====================================

for category in categories:

    source_folder = os.path.join(source, category)
    output_folder = os.path.join(destination, category)

    os.makedirs(output_folder, exist_ok=True)

    valid = 0
    invalid = 0

    if not os.path.isdir(source_folder):
        print("Missing category:", category)
        continue

    # Check every image
    for filename in os.listdir(source_folder):

        if not filename.lower().endswith(extensions):
            continue

        file_path = os.path.join(
            source_folder,
            filename
        )

        try:
            # Verify image
            with Image.open(file_path) as img:
                img.verify()

            # Copy valid image
            shutil.copy2(
                file_path,
                os.path.join(output_folder, filename)
            )

            valid += 1

        except Exception:
            invalid += 1

            print("Corrupted image:", file_path)

    # =================================
    # 4. SAVE CATEGORY REPORT
    # =================================

    report.append({
        "category": category,
        "valid_images": valid,
        "invalid_images": invalid
    })

    print(
        category,
        "| Valid:", valid,
        "| Invalid:", invalid
    )

# =====================================
# 5. GENERATE FINAL CSV REPORT
# =====================================

report_df = pd.DataFrame(report)

report_path = os.path.join(
    "cleaned_datasets",
    "cleaning_report.csv"
)

report_df.to_csv(
    report_path,
    index=False
)

# =====================================
# 6. DISPLAY FINAL RESULTS
# =====================================

print("\n" + "=" * 45)
print("CLEANING COMPLETED")
print("=" * 45)

print("\nFINAL REPORT")

print(report_df.to_string(index=False))

print("\nTotal valid images:",
      report_df["valid_images"].sum())

print("Total invalid images:",
      report_df["invalid_images"].sum())

print("\nReport saved at:", report_path)
