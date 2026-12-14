from pathlib import Path
import csv

folder = Path("dataset_review/realwaste_textile_staging/images")
output = Path("dataset_review/realwaste_textile_staging/textile_review.csv")

extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

images = sorted(
    p for p in folder.iterdir()
    if p.is_file() and p.suffix.lower() in extensions
)

with output.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["filename", "decision", "notes"])

    for image in images:
        writer.writerow([image.name, "", ""])

print(f"Created review list: {output}")
print(f"Images listed: {len(images)}")