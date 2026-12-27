# Stage 2 — aged open invoices: summary

**Run:** Claude staged run, `work/runs/claude/`. **Report date:** Monday 2 November 2026.
**Files read:** `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `step-07-month-end-setup/work/month-end/corrections.csv`, policy v4.0; cross-checked against `step-02-three-deliverables/work/claude/figures.csv` and `step-07-month-end-setup/work/month-end/october-report.md`. **Draft only.**

## Totals by age band (39 open invoices)

| Age band | Amount |
| --- | ---: |
| Not yet due | 18,028.55 |
| 1 to 30 days | 11,946.45 |
| 31 to 60 days | 3,908.97 |
| 61 to 90 days | 1,414.76 |
| Over 90 days | 0.00 |
| **Total overdue (1 to 90 days, excludes disputed)** | **17,270.18** |
| Disputed (not in age bands) | 1,084.06 |
| **Total open** | **36,382.79** |

- Open invoices: **39** (rows in `02-aged-open-invoices.csv`).
- Total overdue check: 11,946.45 + 3,908.97 + 1,414.76 = **17,270.18**.
- Total open check: 18,028.55 + 17,270.18 + 1,084.06 = **36,382.79**.
- Disputed invoice: **INV-4199**, Brickyard Bistro, due 2026-09-30, 33 days overdue, **1,084.06** — reminders stop (6.2) and it is excluded from overdue (5.2).
- Unallocated payments from stage 1: **1,917.76** across 5 payments — not netted against any invoice (policy 8.1).

## Reconciliation with the step 2 figures

- Step 2 `figures.csv` snapshot (2 November, before the correction): **40** open rows, total open **36,878.25**, overdue **17,765.64**.
- Confirmed correction in `step-07-month-end-setup/work/month-end/corrections.csv`: **PAY-9037 pays INV-4220**, 495.46 (Ben, 2026-11-02, phone confirmation with Riverside Deli). It is applied before aging.
- After the correction: **39** open rows; total open 36,878.25 − 495.46 = **36,382.79**; overdue 17,765.64 − 495.46 = **17,270.18**; disputed unchanged **1,084.06**; not yet due unchanged **18,028.55**; 1 to 30 days 12,441.91 − 495.46 = **11,946.45**.
- This matches the checked October month-end report (`step-07-month-end-setup/work/month-end/october-report.md`: total open 36,382.79; overdue 17,270.18; disputed 1,084.06).
- **Timing trap avoided:** `invoices.csv` shows INV-4118 as Open with 0.00 paid, but PAY-9016 (511.09) in the week-44 batch settles it; the aged list reflects the payments (INV-4118 is not open).

**Handoff to stage 3:** `02-aged-open-invoices.csv` and these totals (total open 36,382.79; total overdue 17,270.18; disputed 1,084.06; 39 open invoices).
