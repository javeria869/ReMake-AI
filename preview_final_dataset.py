
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
import random

BASE = Path("final_dataset_clean/train")

CLASSES = [
    "cardboard", "glass", "metal",
    "paper", "plastic", "trash",
    "fabric_textiles"
]

random.seed(42)

columns = 4
cell_w = 220
cell_h = 190

sheet = Image.new(
    "RGB",
    (columns * cell_w, len(CLASSES) * cell_h),
    "white"
)

draw = ImageDraw.Draw(sheet)

extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

for row, category in enumerate(CLASSES):

    folder = BASE / category

    images = [
        f for f in folder.rglob("*")
        if f.is_file() and f.suffix.lower() in extensions
    ]

    samples = random.sample(images, min(4, len(images)))

    for col, file in enumerate(samples):

        with Image.open(file) as img:
            img = img.convert("RGB")
            img = ImageOps.fit(img, (210, 145))

        x = col * cell_w
        y = row * cell_h

        sheet.paste(img, (x + 5, y + 35))

        draw.text(
            (x + 5, y + 10),
            category,
            fill="black"
        )

output = Path("final_dataset_preview.jpg")
sheet.save(output, quality=90)

print("Preview created:", output.resolve())
