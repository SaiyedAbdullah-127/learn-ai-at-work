# Brief 03 — what falls due this week

## Brief (as pasted — modified)

> From `step-02-three-deliverables/work/claude/figures.csv`, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, **the open amount (`amount_open`, the unpaid balance)**, due date, and the total. Use only that file.

*Change from the given prompt: I replaced "amount" with "open amount (`amount_open`, the unpaid balance)" because INV-4247 is part-paid, so its original invoice amount would be wrong.*

## Result

| Invoice | Customer | Open amount | Due date |
| --- | --- | ---: | --- |
| INV-4247 | Bluebell Tea House | 50.50 | 2026-11-04 |
| INV-4251 | Corner Cup Coffee Co. | 818.52 | 2026-11-06 |
| **Total** | | **869.02** | |

Source: `step-02-three-deliverables/work/claude/figures.csv` (report date Monday 2 November 2026). Two invoices fall due from Monday 2 to Friday 6 November 2026; total open amount **869.02**.

## Check prompt response

> Used only `figures.csv`; selected rows with `due_date` from 2026-11-02 through 2026-11-06 inclusive and status open (all rows in figures.csv are open, non-disputed); amounts are `amount_open`; no guesses; changed no files other than saving this brief result.

## My check

- I opened the source rows: INV-4247 Bluebell Tea House, due 2026-11-04, amount_open 50.50 (part-paid, 50.50 left); INV-4251 Corner Cup Coffee Co., due 2026-11-06, amount_open 818.52.
- I re-added: 50.50 + 818.52 = **869.02** to the cent.
- I filtered `figures.csv` myself for due dates 2–6 November 2026 and got exactly those two rows; no other invoice due in that window.
