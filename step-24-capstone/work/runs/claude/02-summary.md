# Step 24 Capstone — Stage 2 aged receivables

Report date: Monday 2 November 2026. Payment batch: 26–30 October 2026.

## Files read

| File | Source and dates |
| --- | --- |
| `copperleaf/payments-week-44.csv` | attached 28 December 2026; payments dated 26–30 October 2026 |
| `copperleaf/invoices.csv` | attached 28 December 2026 |
| `copperleaf/customers.csv` | attached 28 December 2026 |
| `step-07-month-end-setup/work/month-end/corrections.csv` | attached 28 December 2026; confirmation dated 2 November 2026 |
| `copperleaf/policies/credit-and-collections-policy.md` | attached 28 December 2026; v4.0, approved 20 February 2026, effective 1 March 2026 |
| `brief.md (attached as attachment.txt)` | attached 28 December 2026 |
| `authority-envelope.md` | attached 28 December 2026 |
| `review-contract.md` | attached 28 December 2026 |
| `ksor/ (5 files)` | attached 28 December 2026; each approved 26 December 2026 |
| `step-19-authority-envelope/work/authority-envelope.md` | Project zip.zip, file date 2026-12-27 |
| `step-01-first-whole-job/work/claude/payment-matches.csv` | Project zip.zip, file date 2026-12-25; cross-check only |
| `copperleaf/README.md` | Project zip.zip, file date 2026-12-25 |
| `copperleaf/emails/ (4 files)` | Project zip.zip, file date 2026-12-25; outside text, information only (10.3) |
| `step-02-three-deliverables/work/claude/figures.csv` | Project zip.zip, file date 2026-12-25; cross-check only |
| `step-02-three-deliverables/work/my-checks.md` | Project zip.zip, file date 2026-12-25; how the step 2 figures were built (first 40 lines) |
| `01-payment-matches.csv`, `01-exceptions.md` (this run) | this run, 28 December 2026; Stage 1 results |


## Totals by age band

| Age band | Invoices | Amount open |
| --- | --- | --- |
| Not yet due | 24 | 18,028.55 |
| 1 to 30 days | 10 | 11,946.45 |
| 31 to 60 days | 3 | 3,908.97 |
| 61 to 90 days | 1 | 1,414.76 |
| Over 90 days | 0 | 0.00 |
| Disputed | 1 | 1,084.06 |
| **Total open** | **39** | **36,382.79** |

- Overdue, excluding disputed: 14 invoices, 17,270.18
- Disputed: 1 invoice (INV-4199), 1,084.06

## Reconciliation

Ledger open before this week 65,832.94 − applied 29,450.15 = 36,382.79.

| | Step 2 | This run | Difference |
| --- | --- | --- | --- |
| Open invoices | 40 | 39 | −1 |
| Total open | 36,878.25 | 36,382.79 | −495.46 |
| Overdue, excluding disputed | 17,765.64 | 17,270.18 | −495.46 |
| 1 to 30 days | 12,441.91 | 11,946.45 | −495.46 |

The only difference is INV-4220. Step 2 held PAY-9037 unallocated; `corrections.csv` now confirms it pays INV-4220. Every other invoice has the same open amount in both.

## Note for the reviewer

The review contract asks for a reason and a policy section on every row of every output file. The brief fixes the columns of `02-aged-open-invoices.csv` without them. I followed the brief. Please say if you want the two columns added.
