from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
import math

ROOT = Path("raw_datasets/realwaste/realwaste-main/RealWaste")
OUTPUT = Path("dataset_review/realwaste_samples")
OUTPUT.mkdir(parents=True, exist_ok=True)

categories = ["Miscellaneous Trash", "Textile Trash"]

for category in categories:
    folder = ROOT / category

    files = sorted(
        p for p in folder.iterdir()
        if p.suffix.lower() in [".jpg", ".jpeg", ".png"]
    )

    if not files:
        print(f"No images found in {category}")
        continue

    # Select 10 evenly distributed images
    count = min(10, len(files))
    indices = [
        round(i * (len(files) - 1) / (count - 1))
        for i in range(count)
    ] if count > 1 else [0]

    selected = [files[i] for i in indices]

    cell_w, cell_h = 340, 280
    columns = 2
    rows = math.ceil(len(selected) / columns)

    sheet = Image.new(
        "RGB",
        (columns * cell_w, rows * cell_h),
        "white"
    )
    draw = ImageDraw.Draw(sheet)

    for i, path in enumerate(selected):
        try:
            with Image.open(path) as img:
                img = img.convert("RGB")
                img = ImageOps.contain(img, (320, 235))

            x = (i % columns) * cell_w
            y = (i // columns) * cell_h

            sheet.paste(img, (x + 10, y + 5))
            draw.text(
                (x + 10, y + 245),
                path.name,
                fill="black"
            )

        except Exception as e:
            print(f"Could not read {path.name}: {e}")

    output_file = OUTPUT / f"{category.replace(' ', '_')}_contact_sheet.jpg"
    sheet.save(output_file, quality=90)

    print(f"Created: {output_file}")

print("\nContact sheets completed.")
