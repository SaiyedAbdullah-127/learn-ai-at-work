# Brief 05 — note for Rosa

## Brief (as pasted)

> Write a half-page note to Rosa on what the four briefs above found, citing each file. Save it as `step-13-chatbots-to-ai-workers/work/briefs/05-note-for-rosa.md`. Use only the four brief results and their source files; no guesses.

## Result — note for Rosa

**To:** Rosa, Finance Manager
**From:** Finance team analyst
**Date:** 2 November 2026 (Copperleaf data date)
**Subject:** What the first four briefs found

Rosa,

1. **Credit limits.** `copperleaf/customers.csv` lists **30** customers with credit limits totalling **198,500** (column `credit_limit`). This is the current source for limits under policy 3.2.
2. **Overdue position.** Using `step-02-three-deliverables/work/claude/figures.csv`, **8** customers have overdue invoices: total open balance **22,009.87**, of which **17,765.64** is overdue. The oldest is Harbourline's INV-4141 at **72 days** overdue (INV-4141, 1,414.76, due 2026-08-22). Brickyard Bistro's INV-4199 (1,084.06, 33 days past due) is marked Disputed and is excluded from overdue totals because reminders stop for a disputed invoice (policy 6.2). Full working: `work/briefs/02-overdue.xlsx`.
3. **Due this week (2–6 November 2026).** Two open invoices fall due: INV-4247 Bluebell Tea House, open balance **50.50** (part-paid) due 4 November; and INV-4251 Corner Cup Coffee Co., **818.52** due 6 November. Total **869.02**. Source: `figures.csv`.
4. **Westgate remittance.** `copperleaf/emails/04-westgate-remittance.md` (29 October 2026) explains payment **PAY-9038** in `copperleaf/payments-week-44.csv`: **2,838.61** for INV-4197 (**1,395.69**) and INV-4256 (**1,442.92**), which add up exactly to the payment. The email is information only (policy 10.3); PAY-9038 was held as needing a person in step 01 because it covers two invoices, so a person should confirm and apply the split (policy 8.1).

No files other than the brief outputs were changed, and nothing was sent to any customer.

## Check prompt response

> Used only the four brief results and files they cite; every figure has its source named; no guesses; no customer contacted; no source file changed.

## My check

- I re-added the due-this-week total: 50.50 + 818.52 = **869.02**.
- I re-added the Westgate split: 1,395.69 + 1,442.92 = **2,838.61**.
- I opened `figures.csv` row INV-4141 (C001, due 2026-08-22, days 72, amount 1,414.76) and `customers.csv` row C001 (limit 25,000); both agree with the note.
