
from pathlib import Path
from collections import defaultdict
import hashlib

PROJECT_DIR = Path(__file__).resolve().parent

CANDIDATE_DIR = (
    PROJECT_DIR
    / "raw_datasets"
    / "realwaste"
    / "realwaste-main"
    / "RealWaste"
    / "Textile Trash"
)

EXISTING_DIRS = [
    PROJECT_DIR / "final_dataset_clean",
    PROJECT_DIR / "final_dataset",
]

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def get_hash(path):
    digest = hashlib.sha256()

    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()


def get_images(folder):
    if not folder.exists():
        return []

    return [
        path for path in folder.rglob("*")
        if path.is_file()
        and path.suffix.lower() in IMAGE_EXTENSIONS
    ]


candidate_images = get_images(CANDIDATE_DIR)

existing_images = []
for folder in EXISTING_DIRS:
    existing_images.extend(get_images(folder))

print("REALWASTE TEXTILE IMAGES:", len(candidate_images))
print("EXISTING DATASET IMAGES:", len(existing_images))

existing_hashes = defaultdict(list)

for path in existing_images:
    existing_hashes[get_hash(path)].append(path)

candidate_hashes = defaultdict(list)

for path in candidate_images:
    candidate_hashes[get_hash(path)].append(path)

duplicates_with_existing = []

for digest, paths in candidate_hashes.items():
    if digest in existing_hashes:
        for candidate in paths:
            for existing in existing_hashes[digest]:
                duplicates_with_existing.append(
                    (candidate, existing)
                )

duplicates_inside_candidate = []

for digest, paths in candidate_hashes.items():
    if len(paths) > 1:
        duplicates_inside_candidate.append(paths)

print("\nEXACT DUPLICATES WITH EXISTING DATASET:")
print(len(duplicates_with_existing))

for candidate, existing in duplicates_with_existing:
    print("\nCandidate:", candidate)
    print("Existing: ", existing)

print("\nDUPLICATE GROUPS INSIDE REALWASTE TEXTILE:")
print(len(duplicates_inside_candidate))

for group in duplicates_inside_candidate:
    print("\nDuplicate group:")
    for path in group:
        print(path)

print("\nCHECK COMPLETED - NO FILES WERE MODIFIED.")
