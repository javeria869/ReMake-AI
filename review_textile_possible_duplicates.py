
from pathlib import Path
from PIL import Image, ImageDraw
import math

PROJECT_DIR = Path(__file__).resolve().parent

CANDIDATE_DIR = (
    PROJECT_DIR / "raw_datasets" / "realwaste"
    / "realwaste-main" / "RealWaste" / "Textile Trash"
)

EXISTING_DIR = (
    PROJECT_DIR / "final_dataset_clean"
    / "train" / "fabric_textiles"
)

OUTPUT_DIR = (
    PROJECT_DIR / "dataset_review"
    / "realwaste_samples"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

pairs = [
    ("Textile Trash_20.jpg", "fabric_01548.jpg"),
    ("Textile Trash_22.jpg", "fabric_01548.jpg"),
    ("Textile Trash_243.jpg", "fabric_01548.jpg"),
    ("Textile Trash_54.jpg", "fabric_01548.jpg"),
    ("Textile Trash_57.jpg", "fabric_01556.jpg"),
    ("Textile Trash_75.jpg", "fabric_01548.jpg"),
]

thumb_width = 300
thumb_height = 230
label_height = 45
row_height = thumb_height + label_height
sheet_width = thumb_width * 2 + 40
sheet_height = row_height * len(pairs) + 30

sheet = Image.new("RGB", (sheet_width, sheet_height), "white")
draw = ImageDraw.Draw(sheet)

for index, (candidate_name, existing_name) in enumerate(pairs):

    candidate_path = CANDIDATE_DIR / candidate_name
    existing_path = EXISTING_DIR / existing_name

    if not candidate_path.exists() or not existing_path.exists():
        print("Missing file:", candidate_path, existing_path)
        continue

    with Image.open(candidate_path) as img:
        candidate = img.convert("RGB")
        candidate.thumbnail((thumb_width, thumb_height))

    with Image.open(existing_path) as img:
        existing = img.convert("RGB")
        existing.thumbnail((thumb_width, thumb_height))

    y = 15 + index * row_height

    x1 = 10
    x2 = thumb_width + 30

    sheet.paste(candidate, (x1, y))
    sheet.paste(existing, (x2, y))

    draw.text(
        (x1, y + thumb_height + 5),
        "RealWaste: " + candidate_name,
        fill="black"
    )

    draw.text(
        (x2, y + thumb_height + 5),
        "Existing: " + existing_name,
        fill="black"
    )

output_path = OUTPUT_DIR / "textile_possible_duplicate_comparison.jpg"

sheet.save(output_path, quality=95)

print("Comparison sheet created:")
print(output_path)
print("Original images were not modified.")
