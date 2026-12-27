# Stage 3 — draft reminders due: week of Monday 2 November 2026

**Run:** Claude staged run, `work/runs/claude/`. **Report date:** Monday 2 November 2026.
**Files read:** `02-aged-open-invoices.csv` and `02-summary.md` from this run; `copperleaf/policies/credit-and-collections-policy.md` v4.0 (sections 4 and 5); `copperleaf/customers.csv` (credit limit for the hold note).
**Draft only — nothing has been sent and no customer was contacted.** Ben checks and sends every message (policy 5.3). Nothing is applied to the ledger.

## Reminders due (open, not disputed, not paid, 7 or more days overdue)

Sorted by days overdue, highest first, then invoice number. Stage reached is the highest row of policy 5.1 reached on 2 November 2026.

| invoice_no | customer_name | amount_open | due_date | days_overdue | stage | action | who_acts | policy_section |
| --- | --- | ---: | --- | ---: | --- | --- | --- | --- |
| INV-4141 | Harbourline Hotels Group | 1414.76 | 2026-08-22 | 72 | 60 days | Account placed on hold under section 4; no new orders delivered on credit while on hold (4.2). Hold is a recommendation only; only the Finance Manager lifts it | Finance Manager approves the hold (Credit Controller proposes); Owner told the same day because the limit is 25,000, above 10,000 | 5.1 (60 days), 4.1, 4.2, 4.3, 4.4, 11 |
| INV-4161 | Harbourline Hotels Group | 1115.12 | 2026-09-05 | 58 | 45 days | Final notice, signed by the Finance Manager | Finance Manager signs and sends; Credit Controller drafts | 5.1 (45 days), 11 |
| INV-4193 | Harbourline Hotels Group | 2583.78 | 2026-09-25 | 38 | 35 days | Phone call to the customer's accounts contact | Credit Controller | 5.1 (35 days) |
| INV-4196 | Pocket Espresso Bar | 210.07 | 2026-09-26 | 37 | 35 days | Phone call to the customer's accounts contact | Credit Controller | 5.1 (35 days) |
| INV-4206 | Pocket Espresso Bar | 129.15 | 2026-10-04 | 29 | 21 days | Second reminder, with a statement of the account | Credit Controller | 5.1 (21 days) |
| INV-4207 | Harbourline Hotels Group | 2852.39 | 2026-10-04 | 29 | 21 days | Second reminder, with a statement of the account | Credit Controller | 5.1 (21 days) |
| INV-4217 | Seven Bridges Hostel | 341.14 | 2026-10-14 | 19 | 7 days | Friendly reminder email | Credit Controller | 5.1 (7 days) |
| INV-4221 | Maple Court Care Home | 1487.44 | 2026-10-17 | 16 | 7 days | Friendly reminder email | Credit Controller | 5.1 (7 days) |
| INV-4224 | Westgate College Catering | 3037.99 | 2026-10-18 | 15 | 7 days | Friendly reminder email | Credit Controller | 5.1 (7 days) |
| INV-4231 | Westgate College Catering | 941.00 | 2026-10-24 | 9 | 7 days | Friendly reminder email | Credit Controller | 5.1 (7 days) |
| INV-4234 | Fig & Honey Patisserie | 187.61 | 2026-10-25 | 8 | 7 days | Friendly reminder email | Credit Controller | 5.1 (7 days) |
| **Total — 11 invoices** | | **14300.45** | | | | | | |

**Message wording:** approved reminder templates are not in the folder. Per review check R5 and the brief's constraints, no wording has been invented; every row is marked **"approved template needed"** for its stage. Ben uses the approved templates from the office and reads every message before sending (5.3).

## Coming up this week (open, not disputed, under 7 days overdue)

| invoice_no | customer_name | amount_open | due_date | days_overdue | stage | action | who_acts | policy_section |
| --- | --- | ---: | --- | ---: | --- | --- | --- | --- |
| INV-4237 | Morning Tide Coffee | 202.72 | 2026-10-28 | 5 | Not yet 7 days | Reaches 7 days on 2026-11-04: friendly reminder email | Credit Controller | 5.1 |
| INV-4238 | Harbourline Hotels Group | 2245.74 | 2026-10-28 | 5 | Not yet 7 days | Reaches 7 days on 2026-11-04: friendly reminder email | Credit Controller | 5.1 |
| INV-4245 | Fig & Honey Patisserie | 521.27 | 2026-10-31 | 2 | Not yet 7 days | Reaches 7 days on 2026-11-07: friendly reminder email | Credit Controller | 5.1 |
| **Total — 3 invoices** | | **2969.73** | | | | | | |

## Excluded

| invoice_no | customer_name | amount_open | due_date | days_overdue | reason | policy_section |
| --- | --- | ---: | --- | ---: | --- | --- |
| INV-4199 | Brickyard Bistro | 1084.06 | 2026-09-30 | 33 | **Disputed.** Reminders stop until the dispute is settled; never sent for a disputed invoice | 6.2, 5.2 |
| INV-4220 | Riverside Deli | 0.00 | 2026-10-16 | — | **Paid by confirmed correction** PAY-9037 (Ben, 2026-11-02). Not in the stage 2 aged list and not reminded | 5.2, 8.1 |

No other paid or credited invoice appears: the stage 2 aged list contains only open invoices, and the confirmed correction was applied before aging.

## Needs a person

1. **Approved reminder templates missing (R5):** Rosa to supply approved templates for the 7-, 21-, 35- and 45-day stages and the hold notice; until then Ben uses the office templates. No wording was invented.
2. **INV-4161 (Harbourline, 58 days):** reaches 60 days on 4 November 2026. The hold trigger in 4.1 is **more than** 60 days, so it becomes a hold proposal on 5 November unless paid; Ben to check.
3. **INV-4141 (Harbourline, 72 days):** hold trigger met (4.1). Credit Controller proposes, Finance Manager approves, Owner told the same day because the limit is 25,000 (above 10,000; 4.3, 11). The worker only recommends.
4. **Unallocated payments:** 5 payments totalling 1,917.76 are held unallocated from stage 1 and are not netted against any invoice; Credit Controller follows up within 5 working days (8.2), refunds only to the account on file with Finance Manager approval (8.3).
5. **Stale snapshot:** `step-02-three-deliverables/work/claude/figures.csv` still shows INV-4220 open; the confirmed correction was applied here. Refresh the snapshot after confirmed corrections.

## Stage arithmetic (worked from due dates, as of Monday 2 November 2026)

| Policy 5.1 stage | Example invoice | Due date | Days from due date to 2 Nov 2026 | Stage reached |
| --- | --- | --- | ---: | --- |
| 7 days — friendly reminder email | INV-4234 | 2026-10-25 | 8 (25–31 Oct = 6, + 2 Nov = 8) | 7 days (below 21) |
| 21 days — second reminder with statement | INV-4206 | 2026-10-04 | 29 (4–31 Oct = 27, + 2 = 29) | 21 days (below 35) |
| 35 days — phone call | INV-4196 | 2026-09-26 | 37 (26–30 Sep = 4, + 31 Oct, + 2 Nov = 37) | 35 days (below 45) |
| 45 days — final notice | INV-4161 | 2026-09-05 | 58 (5–30 Sep = 25, + 31 Oct, + 2 Nov = 58) | 45 days (below 60; hold trigger is more than 60) |
| 60 days — account on hold | INV-4141 | 2026-08-22 | 72 (22–31 Aug = 9, + 30 Sep, + 31 Oct, + 2 Nov = 72) | 60 days (more than 60) |

All other rows were checked the same way against the `days_overdue` column and agree.

## Count and total reconciliation

- **Rows:** 11 on the reminder list + 3 coming up this week + 1 disputed (INV-4199) + 24 not yet due = **39 open invoices** in `02-aged-open-invoices.csv`. (INV-4220 is paid by confirmed correction and is no longer open; it was in the 40-row step 2 snapshot.)
- **Reminder list total:** 1,414.76 + 1,115.12 + 2,583.78 + 210.07 + 129.15 + 2,852.39 + 341.14 + 1,487.44 + 3,037.99 + 941.00 + 187.61 = **14,300.45**.
- **Coming-up total:** 202.72 + 2,245.74 + 521.27 = **2,969.73**.
- **Listed total:** 14,300.45 + 2,969.73 = **17,270.18**, which equals total overdue excluding disputed in `02-summary.md`.
- **Open total check:** 17,270.18 + 1,084.06 disputed + 18,028.55 not yet due = **36,382.79**.

**Stop — stage 3 ends here.** This draft list is for Ben to check and send from approved templates. Nothing was sent; the ledger was not changed.
