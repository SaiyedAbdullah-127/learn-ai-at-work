# Brief 02 — overdue sheet for Ben

## Brief (as pasted)

> From `step-02-three-deliverables/work/claude/figures.csv`, make a spreadsheet of every customer with an overdue invoice, with balance, overdue amount and oldest days overdue, saved as `step-13-chatbots-to-ai-workers/work/briefs/02-overdue.xlsx`. Use only that file, exclude disputed invoices from overdue amounts, and show the totals.

## Result

Saved workbook: `step-13-chatbots-to-ai-workers/work/briefs/02-overdue.xlsx` (sheets: **Overdue** and **Notes**).

| Customer ID | Customer | Balance | Overdue amount | Oldest days overdue |
| --- | --- | ---: | ---: | ---: |
| C001 | Harbourline Hotels Group | 10,211.79 | 10,211.79 | 72 |
| C005 | Morning Tide Coffee | 1,539.89 | 202.72 | 5 |
| C009 | Pocket Espresso Bar | 339.22 | 339.22 | 37 |
| C010 | Riverside Deli | 1,144.43 | 495.46 | 17 |
| C019 | Westgate College Catering | 4,699.53 | 3,978.99 | 15 |
| C024 | Maple Court Care Home | 2,417.84 | 1,487.44 | 16 |
| C025 | Fig & Honey Patisserie | 1,316.03 | 708.88 | 8 |
| C030 | Seven Bridges Hostel | 341.14 | 341.14 | 19 |
| **Total (8 customers)** | | **22,009.87** | **17,765.64** | **72** |

**Excluded:** Brickyard Bistro (C004) has INV-4199, 1,084.06, marked Disputed (33 days past due). Reminders stop for a disputed invoice (policy 6.2), and step-02 figures excluded it from overdue totals.

## Check prompt response

> Used only `figures.csv`; each balance is the customer's `amount_open` sum; each overdue amount sums `amount_open` where `days_overdue > 0` and the row is not Disputed; oldest is the maximum `days_overdue`; no guesses; saved only `02-overdue.xlsx` and this brief file.

## My check

- I opened the source row for **INV-4141** in `figures.csv`: C001 Harbourline, due 2026-08-22, amount_open 1,414.76, days_overdue 72 — supports the first row's oldest days 72 and part of its overdue amount.
- I re-added the overdue column myself: 10,211.79 + 202.72 + 339.22 + 495.46 + 3,978.99 + 1,487.44 + 708.88 + 341.14 = **17,765.64**; balances total **22,009.87**; 8 customers.
- I opened the workbook and confirmed the header, 8 data rows and totals; no extra file was changed.
