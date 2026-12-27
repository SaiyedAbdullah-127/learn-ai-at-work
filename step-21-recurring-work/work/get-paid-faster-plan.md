# How Copperleaf could get paid faster — a plan for Amira (step 21)

**Question:** "How could Copperleaf get paid faster?"
**Prepared by:** the person putting AI to work, for Amira (Owner).
**Date:** 26 December 2026.
**Sources:** Copperleaf's files (invoices.csv, payments-week-44.csv, customers.csv, credit-and-collections-policy.md v4.0), step 17's aged-debt report, step 15's reminder list.

## What the figures show

Worked out from Copperleaf's files:

- **Total open receivables:** 36,382.79 (39 open invoices).
- **Total overdue (excluding disputed):** 17,270.18 (47% of open receivables).
- **Disputed:** 1,084.06 (INV-4199, Brickyard Bistro).
- **Not yet due:** 18,028.55.
- **Customers with overdue invoices:** 8 (Harbourline Hotels Group, Pocket Espresso Bar, Seven Bridges Hostel, Maple Court Care Home, Westgate College Catering, Fig & Honey Patisserie, Brickyard Bistro, Riverside Deli — the last is paid by correction).
- **Oldest overdue invoice:** INV-4141, Harbourline Hotels Group, 1,414.76, 72 days overdue.
- **Harbourline Hotels Group:** 4 invoices overdue totalling 7,966.05 (1,414.76 + 1,115.12 + 2,583.78 + 2,852.39). This is one customer owing 22% of all open receivables.
- **Overdue in the 60+ day band:** 1,414.76 (INV-4141 only, but it is 72 days old).
- **Payments received last week:** 42 payments totalling 31,367.91; 5 unallocated totalling 1,917.76.

## Three actions

### Action 1: Chase the one big overdue customer first

**Who owns it:** Ben (Credit Controller).
**What:** Harbourline Hotels Group owes 7,966.05 across four invoices, one of which (INV-4141) is 72 days overdue. Ben phones Harbourline's accounts contact this week (policy 5.1: 35 days = phone call; 45 days = final notice; 60 days = hold). INV-4141 has already passed the 60-day hold trigger.
**How we will know it worked:** Harbourline's balance drops below 5,000 within 30 days, or a payment plan is agreed and recorded in the case file.

### Action 2: Put the hold policy to work

**Who owns it:** Rosa (Finance Manager), with Ben proposing.
**What:** INV-4141 (Harbourline, 72 days) meets the hold trigger under policy 4.1 (more than 60 days overdue). Ben proposes the hold; Rosa approves; Amira is told the same day because the limit (25,000) is above 10,000. While on hold, no new orders on credit (4.2). Only Rosa may lift (4.4).
**How we will know it worked:** the hold is approved and recorded; Harbourline's new orders are on pro-forma or cash terms until the balance is within limit.

### Action 3: Send reminders on time, every week

**Who owns it:** the worker (drafts) and Ben (sends).
**What:** the weekly reminder run (step 17's brief) drafts the reminder list every Monday from the checked figures. Ben checks and sends from approved templates. This is already set up; the gap is that approved templates are missing (marked "approved template needed" in the run output). Rosa to supply them.
**How we will know it worked:** every invoice at 7+ days overdue has a reminder drafted within one week of reaching that stage; the count reconciliation (11 + 3 + 1 + 24 = 39) holds each week.

## What we are not doing

- Not changing payment terms (they are already 30 days; the old 45-day terms are superseded).
- Not offering cash discounts (the policy is silent; not in the KSoR).
- Not writing off any debt (no write-off approval has been sought; policy 7.2 requires Finance Manager or Owner approval).

## Sources

- `copperleaf/invoices.csv` (ledger)
- `copperleaf/payments-week-44.csv` (42 payments, 31,367.91)
- `copperleaf/customers.csv` (credit limits)
- `copperleaf/policies/credit-and-collections-policy.md` v4.0
- `step-17-four-part-brief/work/runs/claude/02-summary.md` (aged-debt totals)
- `step-17-four-part-brief/work/runs/claude/03-reminders-due.md` (reminder list)
- `step-15-operating-rhythm/work/rhythm-run/reminder-list.md` (checked reminder list)