from pathlib import Path
from collections import defaultdict
import hashlib

BASE = Path("final_dataset_clean")
STAGING = Path("dataset_review/realwaste_textile_staging/images")

folders = {
    "train": BASE / "train" / "fabric_textiles",
    "validation": BASE / "validation" / "fabric_textiles",
    "test": BASE / "test" / "fabric_textiles",
    "staged": STAGING,
}

groups = defaultdict(list)
extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

for split, folder in folders.items():
    if not folder.exists():
        print(f"WARNING: Folder not found: {folder}")
        continue

    for path in folder.rglob("*"):
        if path.is_file() and path.suffix.lower() in extensions:
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            groups[digest].append((split, path))

print("\n===== EXACT DUPLICATES =====")
found = False

for files in groups.values():
    splits = {split for split, _ in files}

    # Report duplicates involving different splits or staged images
    if len(files) > 1 and (
        len(splits) > 1 or "staged" in splits
    ):
        found = True
        print("\nDuplicate group:")
        for split, path in files:
            print(f"  {split}: {path}")

if not found:
    print("No exact duplicates found across these folders.")

print("\n===== IMAGE COUNTS =====")
for split, folder in folders.items():
    if folder.exists():
        count = sum(
            1 for p in folder.rglob("*")
            if p.is_file() and p.suffix.lower() in extensions
        )
        print(f"{split}: {count}")