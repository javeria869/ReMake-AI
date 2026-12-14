
from pathlib import Path
from PIL import Image
import numpy as np

PROJECT_DIR = Path(__file__).resolve().parent

CANDIDATE_DIR = (
    PROJECT_DIR / "raw_datasets" / "realwaste"
    / "realwaste-main" / "RealWaste" / "Textile Trash"
)

EXISTING_DIRS = [
    PROJECT_DIR / "final_dataset_clean",
    PROJECT_DIR / "final_dataset",
]

EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def dhash(path):
    with Image.open(path) as img:
        img = img.convert("L").resize((9, 8))

        pixels = np.asarray(img)
        difference = pixels[:, 1:] > pixels[:, :-1]

        return difference.flatten()


def get_images(folder):
    if not folder.exists():
        return []

    return [
        p for p in folder.rglob("*")
        if p.is_file() and p.suffix.lower() in EXTENSIONS
    ]


def hash_distance(hash1, hash2):
    return int(np.count_nonzero(hash1 != hash2))


existing_images = []

for root in EXISTING_DIRS:
    existing_images.extend(
        get_images(root / "train" / "fabric_textiles")
    )
    existing_images.extend(
        get_images(root / "validation" / "fabric_textiles")
    )
    existing_images.extend(
        get_images(root / "test" / "fabric_textiles")
    )

candidate_images = get_images(CANDIDATE_DIR)

print("Candidate textile images:", len(candidate_images))
print("Existing fabric_textiles images:", len(existing_images))

existing_hashes = []

for path in existing_images:
    try:
        existing_hashes.append((path, dhash(path)))
    except Exception:
        pass

close_matches = []
very_close_matches = []

for candidate in candidate_images:
    candidate_hash = dhash(candidate)

    best_distance = 64
    best_match = None

    for existing_path, existing_hash in existing_hashes:
        distance = hash_distance(candidate_hash, existing_hash)

        if distance < best_distance:
            best_distance = distance
            best_match = existing_path

    if best_distance <= 8:
        close_matches.append(
            (candidate, best_match, best_distance)
        )

    if best_distance <= 4:
        very_close_matches.append(
            (candidate, best_match, best_distance)
        )

print("\nVERY CLOSE VISUAL MATCHES (distance <= 4):")
print(len(very_close_matches))

for candidate, existing, distance in very_close_matches:
    print("\nCandidate:", candidate.name)
    print("Existing:", existing)
    print("Distance:", distance)

print("\nPOSSIBLE VISUAL MATCHES (distance <= 8):")
print(len(close_matches))

for candidate, existing, distance in close_matches:
    print("\nCandidate:", candidate.name)
    print("Existing:", existing)
    print("Distance:", distance)

print("\nVISUAL DUPLICATE CHECK COMPLETED.")
print("No files were modified.")
