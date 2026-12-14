from pathlib import Path
from PIL import Image, ImageDraw
import math

SOURCE = Path("dataset_review/realwaste_textile_staging/images")
OUTPUT = Path("dataset_review/realwaste_textile_staging/contact_sheets")

OUTPUT.mkdir(parents=True, exist_ok=True)

files = sorted(
    p for p in SOURCE.iterdir()
    if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
)

per_sheet = 40
columns = 5
cell_w, cell_h = 220, 200
thumb_w, thumb_h = 210, 160

for start in range(0, len(files), per_sheet):
    batch = files[start:start + per_sheet]
    rows = math.ceil(len(batch) / columns)

    sheet = Image.new(
        "RGB",
        (columns * cell_w, rows * cell_h),
        "white"
    )
    draw = ImageDraw.Draw(sheet)

    for i, path in enumerate(batch):
        image = Image.open(path).convert("RGB")
        image.thumbnail((thumb_w, thumb_h))

        x = (i % columns) * cell_w
        y = (i // columns) * cell_h

        sheet.paste(image, (x + 5, y + 5))
        draw.text(
            (x + 5, y + 170),
            path.name[:32],
            fill="black"
        )

    number = start // per_sheet + 1
    destination = OUTPUT / f"textile_review_{number:02d}.jpg"
    sheet.save(destination, quality=90)
    print(destination)

print(f"\nTotal images: {len(files)}")
print(f"Contact sheets: {math.ceil(len(files) / per_sheet)}")