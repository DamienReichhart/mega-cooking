#!/usr/bin/env python3
"""Regenerates fixtures/orders.csv deterministically."""
import csv
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

random.seed(20260315)
customers = [(f"C{i:03d}", f"user{i}@{'test.example' if i % 11 == 0 else 'mail.example'}") for i in range(1, 41)]
rows, oid = [], 1000
start = datetime(2026, 2, 24, tzinfo=timezone.utc)
for _ in range(420):
    oid += 1
    cid, email = random.choice(customers)
    ts = start + timedelta(minutes=random.randint(0, 44 * 24 * 60))
    offset = random.choice([0, 1, 2, -5])
    local = ts.astimezone(timezone(timedelta(hours=offset)))
    cur = random.choices(["EUR", "USD", "GBP"], [6, 3, 1])[0]
    cents = random.randint(500, 40000)
    status = random.choices(["paid", "cancelled"], [9, 1])[0]
    row = dict(order_id=f"O{oid}", type="order", customer_id=cid, email=email, created_at=local.isoformat(),
               updated_at=(ts + timedelta(hours=1)).isoformat(), currency=cur, amount_cents=cents, status=status)
    rows.append(row)
    r = random.random()
    if r < 0.08:  # stale duplicate export of the same order, older updated_at, different amount
        rows.append(row | dict(updated_at=(ts + timedelta(minutes=5)).isoformat(), amount_cents=cents + random.randint(100, 5000)))
    elif r < 0.12:  # later correction: the order was cancelled after being paid
        rows.append(row | dict(updated_at=(ts + timedelta(days=1)).isoformat(), status="cancelled"))
    if status == "paid" and random.random() < 0.07:  # refund, its own row, negative amount
        oid += 1
        rts = ts + timedelta(days=random.randint(0, 6))
        rows.append(dict(order_id=f"O{oid}", type="refund", customer_id=cid, email=email, created_at=rts.isoformat(),
                         updated_at=rts.isoformat(), currency=cur, amount_cents=-random.randint(300, cents), status="paid"))
random.shuffle(rows)
out = Path(__file__).parent / "fixtures" / "orders.csv"
with out.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), "rows")
