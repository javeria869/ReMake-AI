
from pathlib import Path
from PIL import Image, ImageDraw
import re
import math

PROJECT_DIR = Path(__file__).resolve().parent

SOURCE_DIR = (
    PROJECT_DIR / "raw_datasets" / "realwaste"
    / "realwaste-main" / "RealWaste" / "Textile Trash"
)

OUTPUT_DIR = (
    PROJECT_DIR / "dataset_review"
    / "realwaste_full_textile_review"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}

def natural_key(path):
    return [
        int(part) if part.isdigit() else part.lower()
        for part in re.split(r"(\d+)", path.name)
    ]

images = sorted(
    [
        p for p in SOURCE_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in EXTENSIONS
    ],
    key=natural_key
)

# 48 images per sheet: 6 columns x 8 rows
COLS = 6
ROWS = 8
PER_SHEET = COLS * ROWS

CELL_W = 180
IMAGE_H = 145
LABEL_H = 30
CELL_H = IMAGE_H + LABEL_H

for sheet_number, start in enumerate(
    range(0, len(images), PER_SHEET), start=1
):
    batch = images[start:start + PER_SHEET]

    sheet = Image.new(
        "RGB",
        (COLS * CELL_W, ROWS * CELL_H),
        "white"
    )

    draw = ImageDraw.Draw(sheet)

    for index, path in enumerate(batch):
        with Image.open(path) as img:
            img = img.convert("RGB")
            img.thumbnail((CELL_W - 10, IMAGE_H - 10))

            x = (index % COLS) * CELL_W
            y = (index // COLS) * CELL_H

            image_x = x + (CELL_W - img.width) // 2
            image_y = y + (IMAGE_H - img.height) // 2

            sheet.paste(img, (image_x, image_y))

            draw.text(
                (x + 5, y + IMAGE_H + 3),
                path.name,
                fill="black"
            )

    output_path = OUTPUT_DIR / (
        f"textile_review_{sheet_number:02d}.jpg"
    )

    sheet.save(output_path, quality=92)

    print("Created:", output_path)

print("\nTotal source images:", len(images))
print("Total contact sheets:", math.ceil(len(images) / PER_SHEET))
print("Images per sheet: up to", PER_SHEET)
print("Original images were not modified.")

