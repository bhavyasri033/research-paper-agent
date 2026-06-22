import os
import json

folder_path = "data/raw"

total_papers = 0

for file_name in os.listdir(folder_path):

    if file_name.endswith(".json"):

        file_path = os.path.join(
            folder_path,
            file_name
        )

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as f:

            papers = json.load(f)

            count = len(papers)

            print(
                f"{file_name}: {count} papers"
            )

            total_papers += count

print("\nTotal Papers:", total_papers)