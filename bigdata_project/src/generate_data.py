import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

SEED = 42
random.seed(SEED)

START_DATE = datetime(2026, 1, 1)
DAYS = 90
OUTPUT = Path("bigdata_project/data/raw/energy_consumption.csv")

BUILDING_TYPES = {
    "office": {"base": 75, "peak_hours": range(8, 19)},
    "residential": {"base": 35, "peak_hours": list(range(6, 9)) + list(range(18, 23))},
    "school": {"base": 55, "peak_hours": range(8, 18)},
    "retail": {"base": 90, "peak_hours": range(9, 21)},
}

buildings = [
    {"building_id": f"B{number:03d}", "building_type": kind}
    for number, kind in enumerate(
        (kind for kind in BUILDING_TYPES for _ in range(5)),
        start=1
    )
]

rows = []
for day in range(DAYS):
    date = START_DATE + timedelta(days=day)
    is_weekend = date.weekday() >= 5
    temperature = 12 + 9 * __import__("math").sin(2 * __import__("math").pi * day / 90)
    temperature += random.gauss(0, 3)

    for building in buildings:
        kind = building["building_type"]
        profile = BUILDING_TYPES[kind]

        for hour in range(24):
            timestamp = date.replace(hour=hour)
            occupied = hour in profile["peak_hours"] and not (
                is_weekend and kind in ("office", "school")
            )

            occupancy = random.uniform(0.55, 1.0) if occupied else random.uniform(0.0, 0.25)
            daily_factor = 0.65 if is_weekend and kind in ("office", "school") else 1.0
            temperature_factor = 1 + max(0, 18 - temperature) * 0.018
            temperature_factor += max(0, temperature - 24) * 0.025
            consumption = profile["base"] * daily_factor
            consumption *= (0.35 + occupancy) * temperature_factor
            consumption *= random.uniform(0.85, 1.15)

            rows.append({
                "timestamp": timestamp.strftime("%Y-%m-%d %H:%M:%S"),
                "building_id": building["building_id"],
                "building_type": kind,
                "consumption_kwh": round(consumption, 2),
                "temperature_c": round(temperature, 1),
                "occupancy_rate": round(occupancy, 2),
                "day_type": "weekend" if is_weekend else "weekday",
            })

# Inject a small number of deliberate data-quality problems.
for row in random.sample(rows, 30):
    row["consumption_kwh"] = -abs(row["consumption_kwh"])

for row in random.sample(rows, 30):
    row["temperature_c"] = ""

for row in random.sample(rows, 50):
    rows.append(row.copy())

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open("w", newline="", encoding="utf-8") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

size_mb = OUTPUT.stat().st_size / (1024 * 1024)
print(f"Fichier créé : {OUTPUT}")
print(f"Nombre de lignes (hors en-tête) : {len(rows)}")
print(f"Taille : {size_mb:.2f} Mo")
print(f"Graine aléatoire : {SEED}")
