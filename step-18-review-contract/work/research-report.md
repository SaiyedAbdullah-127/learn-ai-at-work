# Research report — Copperleaf receivables position (step 18)

## Findings

1. Open receivables (post-correction): 36,382.79 across 39 invoices (`invoices.csv`, `payments-week-44.csv`, `corrections.csv`).
2. Overdue (excluding disputed): 17,270.18. Source: aged receivables calculation from `invoices.csv` and `payments-week-44.csv`.
3. Harbourline (`C001`) is the largest single exposure: 10,211.79 across 5 open invoices (`INV-4141`, `INV-4161`, `INV-4193`, `INV-4207`, `INV-4238`), with `INV-4141` 72 days overdue (`invoices.csv`).
4. Station Square (`C018`) paid `INV-4118` (511.09, 85 days old) last week via `PAY-9016` on `2026-10-29` (`payments-week-44.csv`).
5. Policy v4.0 sets credit hold at >60 days overdue or >10% over credit limit (`credit-and-collections-policy.md`, §4.1).
6. Reminder schedule: 7 days (friendly email), 21 days (second reminder + statement), 35 days (phone call), 45 days (final notice), 60 days (hold) (`credit-and-collections-policy.md`, §5.1).
7. Payment terms: 30 days from invoice date (`credit-and-collections-policy.md`, §2.1).
8. Write-off approval: Rosa (Finance Manager) approves up to 250; Amira (Owner) approves over 250 (`credit-and-collections-policy.md`, §7.2, §11).
9. 42 payments received last week, total 31,367.91 (`payments-week-44.csv`).
10. 8 week-44 exceptions before Ben's correction (5,583.37), or 5 unallocated payments after `corrections.csv` (1,917.76) (`payments-week-44.csv`, `corrections.csv`).

## Citation check

All 10 findings traced directly to `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `step-07-month-end-setup/work/month-end/corrections.csv`, and `copperleaf/policies/credit-and-collections-policy.md` v4.0.
