"""Convert a CSV file to a JSON list of objects."""

import csv
import json
import sys


def csv_to_json(csv_path, json_path):
    with open(csv_path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)
    return len(rows)


if __name__ == "__main__":
    count = csv_to_json(sys.argv[1], sys.argv[2])
    print(f"Wrote {count} rows")
