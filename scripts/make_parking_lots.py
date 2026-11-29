import csv
import json
from pathlib import Path

src = Path("data/261012_ParkingArea.json")
dst = Path("data/parking_lots.csv")

data = json.loads(src.read_text(encoding="utf-8"))
rows = []
skipped = 0
for feature in data["features"]:
    p = feature["properties"]
    if p.get("LAT") is None or p.get("LON") is None:
        skipped += 1
        continue
    rows.append({
        "id": p["OBJECTID"],
        "address": (p.get("ADDRESS") or "").strip(),
        "acres": round(p["ACRES"], 3),
        "lat": p["LAT"],
        "lon": p["LON"],
    })

with dst.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "address", "acres", "lat", "lon"])
    writer.writeheader()
    writer.writerows(rows)

print(f"Wrote {len(rows)} lots to {dst} (skipped {skipped} without a location)")