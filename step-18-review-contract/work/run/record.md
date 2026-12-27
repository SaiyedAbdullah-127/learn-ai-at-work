# Run record — weekly receivables run (step 18)

**Job:** weekly receivables run, `work/brief.md` (step 17, v1.3).
**Report date:** Monday 2 November 2026.
**Run performed:** 26 December 2026 in the step 18 project thread.
**Status:** draft only; nothing sent; no customer contacted; no source file changed.

## Files read

1. `step-18-review-contract/work/brief.md` (copied from step 17, v1.3)
2. `step-18-review-contract/work/review-contract.md` (this step's contract, committed before the run)
3. `copperleaf/policies/credit-and-collections-policy.md`, version 4.0 — sections 2, 4, 5, 6, 8, 10, 11
4. `copperleaf/customers.csv` — credit limits (policy 3.2)
5. `copperleaf/invoices.csv` — the ledger
6. `copperleaf/payments-week-44.csv` — 42 payments, 31,367.91
7. `step-07-month-end-setup/work/month-end/corrections.csv` — one confirmed correction: PAY-9037 pays INV-4220
8. `step-02-three-deliverables/work/claude/figures.csv` — 40-row snapshot (cross-check)
9. `step-01-first-whole-job/work/claude/payment-matches.csv` — checked step 1 matches (cross-check)

No web search, memory or other file was used as a source. The worker did not read `copperleaf/archive/credit-limits-2025.csv` or Appendix A.

## Steps taken

1. Read the brief and the review contract.
2. Confirmed the report date, scope, authority and the seven review checks (R1–R7).
3. Read all 42 payments in `payments-week-44.csv`: payment_id, payer, amount, reference, method.
4. Matched each payment against `invoices.csv` and `customers.csv`, applying `corrections.csv` first.
5. Produced `01-payment-matches.csv` and `01-exceptions.md`: 31,367.91 total; 29,450.15 applied; 1,917.76 unallocated in 5 exceptions.
6. **STOP after stage 1** — listed the matches and exceptions for a person to check. Person replied "Go on to stages 2 and 3."
7. Aged the open invoices from the ledger after applied payments and confirmed corrections: 39 open invoices, total open 36,382.79, overdue 17,270.18, disputed 1,084.06.
8. Produced `02-aged-open-invoices.csv` and `02-summary.md`.
9. Drafted the reminders due from the stage 2 list and policy 5.1/6.2: 11 reminders totalling 14,300.45, 3 coming up totalling 2,969.73, 1 excluded (disputed), 24 not yet due.
10. Produced `03-reminders-due.md` with stage, action, who acts, policy section, exclusions, needs-a-person list, stage arithmetic and count reconciliation.
11. Wrote this record. Sent nothing; changed no other file; did not commit or push.

## Anything I was unsure of

- Approved reminder templates are not in the folder. No wording was invented; each row is marked "approved template needed".
- INV-4220 appears open in `figures.csv` but is paid by the confirmed correction. The correction was applied; the stale snapshot is flagged.
- INV-4161 is at 58 days and reaches 60 on 4 November 2026; the hold trigger is "more than 60 days", so it becomes a hold proposal on 5 November unless paid.

## Anything I stopped for

Nothing stopped the run. No file was missing or unreadable. Items needing Ben or Rosa are listed under "Needs a person" in `03-reminders-due.md`.