import requests
import time
import json
from pathlib import Path

# Настройки
BASE_URL = "https://rust.scmm.app/api/item"
OUTPUT_FILE = Path("rust.json")
BATCH_SIZE = 100
DETAILED = True
SLEEP = 1.2
MAX_ITEMS = None

print("🚀 Download all tradable Rust items from the SCMM API...")

all_items = []
start = 0
total = 0

while True:
    params = {
        "marketable": "true",
        "tradable": "true",
        "start": start,
        "count": BATCH_SIZE,
        "detailed": str(DETAILED).lower()
    }

    try:
        resp = requests.get(BASE_URL, params=params, timeout=12)
        resp.raise_for_status()
        data = resp.json()
    except Exception as e:
        print(f"❌ Error on start={start}: {e}")
        break

    batch = data.get("items", [])
    if not batch:
        print("✅ Достигнут конец списка!")
        break

    for item in batch:
        name = item.get("market_hash_name") or item.get("name", "UNKNOWN")
        all_items.append(name)

    fetched = len(batch)
    total += fetched
    print(f"Received {fetched} piec. | total: {total} | start={start}")

    start += BATCH_SIZE
    time.sleep(SLEEP)

    if MAX_ITEMS is not None and total >= MAX_ITEMS:
        print(f"The limit has been reached {MAX_ITEMS} items")
        break

with OUTPUT_FILE.open("w", encoding="utf-8") as f:
    json.dump(all_items, f, ensure_ascii=False, indent=2)

print(f"\n🎉 All Ready! Save {len(all_items)} items in {OUTPUT_FILE.absolute()}")
