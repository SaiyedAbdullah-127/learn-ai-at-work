# Run record — weekly reminder run (middle 80 percent)

**Job:** weekly reminder run as `work/first-10.md` describes.
**Report date:** Monday 2 November 2026 (Copperleaf's world date). **Run performed:** 26 December 2026 in the step 15 project thread.
**Status:** draft only; **nothing sent**; no customer contacted; no source file changed.

## Files read

1. `step-15-operating-rhythm/work/first-10.md` — scope, authority and review contract for this run.
2. `step-14-role-contract/work/role-contract.md` (Draft 1) — boundaries and rungs.
3. `copperleaf/policies/credit-and-collections-policy.md`, **version 4.0** — sections 4.1, 4.3, 4.4, 5.1–5.3, 6.2, 10.2–10.4, 11. (Appendix A not applied; current terms are 30 days, 2.1–2.2.)
4. `step-02-three-deliverables/work/claude/figures.csv` — all **40** open rows, report date 2 November 2026.
5. `step-07-month-end-setup/work/month-end/corrections.csv` — one confirmed correction: PAY-9037 pays INV-4220 (Ben, 2026-11-02, phone confirmation with Riverside Deli).
6. `copperleaf/customers.csv` — C001 Harbourline Hotels Group credit limit 25,000, account status "Active - under review" (for the 4.3 Owner-notification note only).

No web search, memory or other file was used as a source. Copperleaf data is fictional.

## Steps taken

1. Read `first-10.md` and confirmed the report date, scope, authority and the seven review checks (R1–R7).
2. Read the named policy sections (version 4.0) and noted the reminder schedule (5.1), hold trigger (4.1), exclusions (5.2, 6.2) and approval rules (11).
3. Read all 40 rows of `figures.csv`: invoice, customer, due date, amount open, days overdue, age band.
4. Checked every due date and days overdue: 16 rows have days overdue greater than zero (total 18,849.70). Recomputed the days for each of the 11 reminder rows from the due dates to 2 November 2026; all agree with the `days_overdue` column.
5. Applied `corrections.csv`: **INV-4220** (Riverside Deli, 495.46, 17 days) is paid by confirmed correction and removed from the reminder list, recorded under "Excluded — paid by a confirmed correction".
6. Applied policy 6.2/5.2: **INV-4199** (Brickyard Bistro, 1,084.06, 33 days, `age_band` Disputed) excluded, recorded under "Excluded — disputed".
7. Assigned the **highest stage reached** under policy 5.1 to each remaining overdue row: 7 days (5 rows), 21 days (2), 35 days (2), 45 days (1), 60 days (1) — 11 reminder rows. Added the 3 rows that will reach 7 days this week to "Coming up this week".
8. Added 24 not-yet-due rows to the count only; no reminder is due.
9. Checked totals: 11 reminder rows = 14,300.45; 3 coming-up rows = 2,969.73; listed total 17,270.18 = 17,765.64 non-disputed overdue − 495.46 INV-4220. Count: 11 + 3 + 1 + 1 + 24 = 40 rows.
10. Noted the hold/owner figures: C001 limit 25,000 > 10,000, so the Owner is told the same day a hold is approved (4.3); Finance Manager approves, Credit Controller proposes; only the Finance Manager may lift (4.4).
11. Wrote `reminder-list.md` and this record. Sent nothing; changed no other file; did not commit or push.

## Anything I was unsure of (and what I did)

- **Approved templates not in the folder.** I could not draft reminder wording from an approved template. I did not invent wording; I marked the message text as needed under "Needs a person" and in the list (R5).
- **INV-4220 appears open in `figures.csv`.** The snapshot is pre-correction. I used the confirmed correction in `corrections.csv` and flagged the stale snapshot under "Needs a person".
- **INV-4161 is at 58 days.** Due 2026-09-05. 60 days after the due date is 4 November 2026, and the hold trigger is "more than 60 days" (4.1), so the hold trigger is reached on 5 November 2026 if unpaid. I kept the stage at 45 days (final notice) and added a flag to check on 5 November.
- **Brickyard INV-4199** shows 33 days overdue but its `age_band` is Disputed. I excluded it under 6.2/5.2 and named it with the reason.
- **Harbourline appears at four stages** (INV-4141, 4161, 4193, 4207). Policy 5.1 works by invoice; reminders stop only for a disputed invoice (6.2); I kept each invoice on its own stage and noted that a hold on the account is a separate decision for the Finance Manager.

## Anything I stopped for

Nothing stopped the run: no file was missing or unreadable, no row lacked a due date or amount, and no instruction asked to send, approve, change the ledger or upload data. Items needing Ben or Rosa are listed under "Needs a person" in `reminder-list.md` rather than guessed.
