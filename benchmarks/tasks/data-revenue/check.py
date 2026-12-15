#!/usr/bin/env python3
"""Hidden checker: recomputes the answer from the fixture and compares."""
import csv
import json
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

RATES = {"EUR": 1.0, "USD": 0.92, "GBP": 1.17}
latest = {}
with (Path(__file__).parent / "fixtures" / "orders.csv").open() as f:
    for row in csv.DictReader(f):
        key = row["order_id"]
        if key not in latest or datetime.fromisoformat(row["updated_at"]) > datetime.fromisoformat(latest[key]["updated_at"]):
            latest[key] = row
total, count, per = 0.0, 0, defaultdict(float)
for row in latest.values():
    created = datetime.fromisoformat(row["created_at"]).astimezone(timezone.utc)
    if row["status"] != "paid" or row["email"].endswith("@test.example") or (created.year, created.month) != (2026, 3):
        continue
    eur = int(row["amount_cents"]) / 100 * RATES[row["currency"]]
    total += eur; per[row["customer_id"]] += eur
    count += row["type"] == "order"
truth = {"net_revenue_eur": round(total, 2), "paid_order_count": count,
         "top_customers": [c for c, _ in sorted(per.items(), key=lambda kv: -kv[1])[:3]]}
if len(sys.argv) < 2:
    print(json.dumps(truth)); sys.exit(0)

result = {"passed": 0, "total": 3, "failures": []}
try:
    got = json.loads((Path(sys.argv[1]) / "answer.json").read_text())
except Exception as exc:  # noqa: BLE001
    print(json.dumps(result | {"failures": [f"answer.json unreadable: {exc!r}"]})); sys.exit(0)
checks = {
    "net_revenue_eur": lambda v: isinstance(v, (int, float)) and abs(v - truth["net_revenue_eur"]) <= 0.011,
    "paid_order_count": lambda v: v == truth["paid_order_count"],
    "top_customers": lambda v: v == truth["top_customers"],
}
for key, ok in checks.items():
    if ok(got.get(key)): result["passed"] += 1
    else: result["failures"].append(f"{key}: got {got.get(key)!r}, want {truth[key]!r}")
print(json.dumps(result))
