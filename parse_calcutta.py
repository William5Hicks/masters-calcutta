import csv
import json
import os

data = []

for year in [2021, 2022, 2023, 2024, 2025]:
    filename = f"{year} calcutta.csv" if year != 2022 else "2022 Calcutta.csv"
    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            price = int(row['Price'])
            if price > 0:
                data.append({
                    "year": year,
                    "player": row['Name'],
                    "odds": price  # using price as odds proxy
                })

print(json.dumps(data, indent=2))