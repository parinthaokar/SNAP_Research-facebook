import csv
import os
from datetime import datetime

FIELDNAMES = ["scraped_at", "profile_url", "matched_keywords", "post_text"]

def save_to_csv(results: list, output_path: str):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    file_exists = os.path.isfile(output_path)

    with open(output_path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if not file_exists:
            writer.writeheader()
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        for row in results:
            writer.writerow({"scraped_at": now, **row})

    print(f"[✓] {len(results)} row(s) saved to '{output_path}'")