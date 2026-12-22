from __future__ import annotations
import json, re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import requests

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "results.json"
API = "https://api.xosovnm.net/api/lottery/region/mien-bac"
EXPECTED = {"db": 1, "g1": 1, "g2": 2, "g3": 6, "g4": 4, "g5": 6, "g6": 3, "g7": 4}

def iso_date(value: str) -> str:
    for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(value, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"Unsupported draw date: {value!r}")

def validate(day):
    if not isinstance(day, dict) or not isinstance(day.get("data"), dict):
        return None
    prizes = {}
    for key, count in EXPECTED.items():
        values = day["data"].get(key, []) if key in day["data"] else day["data"].get({"db":"db","g1":"g1","g2":"g2","g3":"g3","g4":"g4","g5":"g5","g6":"g6","g7":"g7"}[key], [])
        if not isinstance(values, list) or len(values) != count:
            return None
        values = [str(item).strip() for item in values]
        if any(not re.fullmatch(r"\d{2,6}", item) for item in values):
            return None
        prizes[key] = values
    return iso_date(str(day.get("date", ""))), {"prizes": prizes, "source": "api.xosovnm.net"}

def main():
    response = requests.get(API, params={"limit": 10}, timeout=30,
                            headers={"User-Agent": "XSMB-Online/1.0"})
    response.raise_for_status()
    payload = response.json()
    days = payload.get("data")
    if not isinstance(days, list):
        raise RuntimeError("API response has no data array")
    archive = json.loads(OUTPUT.read_text(encoding="utf-8")) if OUTPUT.exists() else {"results": {}}
    results = archive.setdefault("results", {})
    valid = 0
    for day in days:
        item = validate(day)
        if item:
            date, record = item
            results[date] = record
            valid += 1
    if not results:
        raise RuntimeError("No complete 27-number draw found; archive preserved")
    archive["latest"] = max(results)
    archive["updated_at"] = datetime.now(ZoneInfo("Asia/Ho_Chi_Minh")).strftime("%d/%m/%Y %H:%M:%S")
    OUTPUT.write_text(json.dumps(archive, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Validated", valid, "draw(s); archive days:", len(results), "latest:", archive["latest"])

if __name__ == "__main__":
    main()
