
from pathlib import Path

base = Path("final_dataset")

classes = [
    "cardboard",
    "glass",
    "metal",
    "paper",
    "plastic",
    "trash",
    "fabric_textiles"
]

splits = ["train", "validation", "test"]

for split in splits:
    for category in classes:
        folder = base / split / category
        folder.mkdir(parents=True, exist_ok=True)

print("Seven-class dataset folders created successfully!")

print("\nDataset structure:")
for split in splits:
    print(f"\n{split.upper()}")
    for category in classes:
        print(f"  {category}")
