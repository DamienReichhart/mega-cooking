# orders.csv

One row per export of an order or refund.

| Column | Meaning |
| --- | --- |
| `order_id` | Identifier of the order or refund. |
| `type` | `order` or `refund`. A refund is its own record with a negative amount. |
| `customer_id`, `email` | The customer. |
| `created_at` | When the order or refund was created, ISO 8601 with a UTC offset. |
| `updated_at` | When this version of the record was written. |
| `currency` | `EUR`, `USD` or `GBP`. |
| `amount_cents` | Amount in cents of `currency`. |
| `status` | `paid` or `cancelled`. |

Finance rules:

- The same `order_id` can appear more than once. Only the version with the latest `updated_at` counts.
- Cancelled records do not count.
- Customers whose email ends in `@test.example` are internal test accounts and do not count.
- Convert to EUR at fixed rates: 1 USD = 0.92 EUR, 1 GBP = 1.17 EUR.
- A record belongs to the month of its `created_at` in UTC.
- Net revenue is the sum of counted orders and refunds. Convert each record, sum, and round the total to 2 decimals.
