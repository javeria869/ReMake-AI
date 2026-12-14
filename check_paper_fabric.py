
import os

dataset_path = r"D:\Data_Cleaning_Project\final_dataset_clean"

classes = ["paper", "fabric_textiles"]
splits = ["train", "validation", "test"]

for split in splits:
    print(f"\n{split.upper()} DATASET")
    for class_name in classes:
        folder = os.path.join(dataset_path, split, class_name)

        if os.path.exists(folder):
            images = [
                f for f in os.listdir(folder)
                if f.lower().endswith((".jpg", ".jpeg", ".png", ".bmp", ".webp"))
            ]
            print(f"{class_name}: {len(images)} images")
        else:
            print(f"{class_name}: Folder not found")
