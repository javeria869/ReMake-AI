
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw
import random

base = Path("raw_datasets/FabNet-3k")

categories = ["Cotton", "Linen", "Polyester", "Silk", "Wool"]

extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

cell_width = 220
cell_height = 180
samples_per_category = 4

sheet = Image.new(
    "RGB",
    (cell_width * samples_per_category, 5 * cell_height),
    "white"
)

draw = ImageDraw.Draw(sheet)

for row, category in enumerate(categories):

    folder = base / category

    images = [
        file for file in folder.rglob("*")
        if file.is_file() and file.suffix.lower() in extensions
    ]

    samples = random.sample(
        images,
        min(samples_per_category, len(images))
    )

    for col, file in enumerate(samples):

        with Image.open(file) as img:
            img = img.convert("RGB")

            img = ImageOps.fit(
                img,
                (cell_width - 10, cell_height - 40)
            )

            x = col * cell_width
            y = row * cell_height

            sheet.paste(img, (x + 5, y + 30))

        draw.text(
            (col * cell_width + 5, row * cell_height + 8),
            category,
            fill="black"
        )

output = Path("fabric_preview.jpg")
sheet.save(output, quality=90)

print(f"Preview created: {output.resolve()}")
