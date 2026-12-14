
import os
import pandas as pd
import matplotlib.pyplot as plt

# Dataset folder
DATASET_PATH = "cleaned_datasets/dataset-resized"

# Output files
CSV_PATH = "cleaned_datasets/class_distribution.csv"
CHART_PATH = "cleaned_datasets/class_distribution.png"

IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".bmp", ".webp")

class_counts = []

print("STARTING CLASS DISTRIBUTION ANALYSIS...\n")

for category in sorted(os.listdir(DATASET_PATH)):

    category_path = os.path.join(DATASET_PATH, category)

    if not os.path.isdir(category_path):
        continue

    count = 0

    for filename in os.listdir(category_path):

        if filename.lower().endswith(IMAGE_EXTENSIONS):
            count += 1

    class_counts.append({
        "category": category,
        "image_count": count
    })

# Create DataFrame
df = pd.DataFrame(class_counts)

# Calculate total
total_images = df["image_count"].sum()

# Save CSV report
df.to_csv(CSV_PATH, index=False)

# Display results
print("CLASS DISTRIBUTION REPORT")
print("-------------------------")
print(df.to_string(index=False))

print("\nTotal images:", total_images)

# Create bar chart
plt.figure(figsize=(10, 6))

plt.bar(df["category"], df["image_count"])

plt.title("Dataset Class Distribution")
plt.xlabel("Categories")
plt.ylabel("Number of Images")

plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(CHART_PATH, dpi=300)


print("\nCLASS DISTRIBUTION ANALYSIS COMPLETED")
print("CSV report:", CSV_PATH)
print("Chart saved:", CHART_PATH)
