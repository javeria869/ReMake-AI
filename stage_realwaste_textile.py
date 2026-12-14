from pathlib import Path
from PIL import Image
import shutil
import csv
import sys

ROOT = Path(r"D:\Data_Cleaning_Project")

SOURCE = ROOT / (
    "raw_datasets/realwaste/realwaste-main/"
    "RealWaste/Textile Trash"
)

STAGING = ROOT / "dataset_review/realwaste_textile_staging"
IMAGES = STAGING / "images"
MANIFEST = STAGING / "textile_manifest.csv"

EXPECTED_COUNT = 318

# Check source
if not SOURCE.exists():
    sys.exit(f"ERROR: Source folder not found: {SOURCE}")

files = sorted(SOURCE.glob("*.jpg"))

if len(files) != EXPECTED_COUNT:
    sys.exit(
        f"ERROR: Expected {EXPECTED_COUNT} images, "
        f"found {len(files)}. Nothing copied."
    )

# Never overwrite an existing staging folder
if STAGING.exists():
    sys.exit(
        f"ERROR: Staging folder already exists: {STAGING}\n"
        "Rename or inspect it before running again."
    )

IMAGES.mkdir(parents=True)

records = []

for file in files:
    with Image.open(file) as img:
        img.verify()

    with Image.open(file) as img:
        width, height = img.size
        mode = img.mode

    destination = IMAGES / file.name
    shutil.copy2(file, destination)

    records.append({
        "filename": file.name,
        "category": "Textile",
        "width": width,
        "height": height,
        "mode": mode,
        "source": str(file),
        "staged_path": str(destination)
    })

with open(MANIFEST, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f, fieldnames=records[0].keys()
    )
    writer.writeheader()
    writer.writerows(records)

print("\n========== STAGING REPORT ==========")
print("Source images:", len(files))
print("Copied images:", len(records))
print("Category: Textile")
print("Manifest:", MANIFEST)
print("Staging folder:", IMAGES)
print("\nSTAGING COMPLETED.")
print("Original images were not modified.")