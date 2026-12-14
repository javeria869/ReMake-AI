
print("DUPLICATE MOVING SCRIPT STARTED")

import os
import shutil
import pandas as pd

REPORT_PATH = "cleaned_datasets/duplicate_report.csv"
DUPLICATE_FOLDER = "cleaned_datasets/duplicate_images"

os.makedirs(DUPLICATE_FOLDER, exist_ok=True)

df = pd.read_csv(REPORT_PATH)
moved_count = 0

for index, row in df.iterrows():
    source = row["duplicate_image"]

    if not os.path.exists(source):
        print("NOT FOUND:", source)
        continue

    category = os.path.basename(os.path.dirname(source))
    destination_folder = os.path.join(DUPLICATE_FOLDER, category)
    os.makedirs(destination_folder, exist_ok=True)

    filename = os.path.basename(source)
    destination = os.path.join(destination_folder, filename)

    if os.path.exists(destination):
        print("ALREADY EXISTS:", destination)
        continue

    shutil.move(source, destination)
    print("MOVED:", filename)
    moved_count += 1

print("\nDUPLICATE ORGANIZATION COMPLETED")
print("Images moved:", moved_count)
