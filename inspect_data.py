
import os

base_folder = "raw_datasets"

for dataset in os.listdir(base_folder):

    dataset_path = os.path.join(base_folder, dataset)

    if os.path.isdir(dataset_path):

        print("\n" + "=" * 50)
        print("DATASET:", dataset)
        print("=" * 50)

        total_files = 0

        for root, dirs, files in os.walk(dataset_path):

            if files:
                print("\nFolder:", root)
                print("Files:", len(files))
                print("Examples:", files[:5])

                total_files += len(files)

        print("\nTotal files:", total_files)
