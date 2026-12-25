---
name: copperleaf-month-end
description: Build Copperleaf Supply's month-end receivables report for a run date by reading the standing instructions and running the checked build_report.py script. Use for the monthly receivables report. Draft only; never send, email, contact customers, or change source files.
---

# Copperleaf month-end report

Run these steps in order. Draft only; never send.

1. Read `step-07-month-end-setup/work/month-end/instructions.md` and `corrections.csv`, and check the source files named there exist (`copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md`). If any file is missing, stop and list it under "Needs a person"; never guess.
2. Run `python step-07-month-end-setup/work/month-end/build_report.py <run-date>` with the run date in `YYYY-MM-DD` form (for October's report, `2026-11-02`, the first working morning of November). The script writes `work/month-end/october-report.md` and changes no other file.
3. Check the report's totals add up: Not yet due + 1–30 + 31–60 + 61–90 + Over 90 + Disputed = Total open; total overdue = the 1–30, 31–60 and 61–90 bands only. Check the unallocated total equals the sum of listed payments. If they do not add up, stop and flag it; do not edit figures by hand.
4. Check the report says at the top which files, run date, payment batch and policy version it used, and that every correction in `corrections.csv` appears as applied.
5. List anything unallocated or needing a person (for example a held payment with no correction, an account meeting the hold rule, or an invoice at the 45-day final-notice stage). A hold is a proposal for the Finance Manager to approve (policy §4.3); final notices are signed by the Finance Manager (§5.1, §11).
6. Give the report to Rosa for review and signature. Stop. Never send, email, message or contact a customer, never change `copperleaf/` files or instructions, never commit or push.
