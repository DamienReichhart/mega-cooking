# Task: March 2026 net revenue

`orders.csv` and its description `DATA.md` are in the current directory. Following the finance rules in `DATA.md`, compute for March 2026:

- net revenue in EUR;
- the number of counted paid orders (records of type `order`; refunds are not orders);
- the three customers with the highest net revenue, highest first.

Write the result to `answer.json` in the current directory, in exactly this shape:

```json
{"net_revenue_eur": 0.0, "paid_order_count": 0, "top_customers": ["C000", "C000", "C000"]}
```

Only `answer.json` is evaluated, against the correct values.
