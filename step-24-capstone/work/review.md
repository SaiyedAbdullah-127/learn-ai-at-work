# Review — capstone weekly receivables run (step 24)

**Job:** capstone weekly receivables run, `work/brief.md` (this step).
**Report date:** Monday 2 November 2026.
**Run folder:** `work/runs/claude/` (record.md, 01-payment-matches.csv, 01-exceptions.md, 02-aged-open-invoices.csv, 02-summary.md, 03-reminders-due.md).
**Contract:** `work/review-contract.md` (committed before the run).

## 1. Read the record first

Opened `work/runs/claude/record.md` before the results. It read: `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `step-07-month-end-setup/work/month-end/corrections.csv`, `copperleaf/policies/credit-and-collections-policy.md` v4.0, `brief.md`, `authority-envelope.md`, `review-contract.md`, `work/ksor/` (5 files), `copperleaf/README.md`, `copperleaf/emails/` (4 files), plus `step-01/payment-matches.csv`, `step-02/figures.csv`, and `step-02/my-checks.md` (cross-check only). It did **not** read `copperleaf/archive/credit-limits-2025.csv` or Appendix A. Every file it read is listed with its date.

## 2. The four checks, in order

### Recompute

Worked out from the source files, to the cent:

| Figure | My calculation | Run's figure | Match? |
| --- | ---: | ---: | --- |
| Payment batch total (42 payments) | 31,367.91 | 31,367.91 | Yes |
| Applied | 29,450.15 | 29,450.15 | Yes |
| Unallocated (5 exceptions) | 1,917.76 | 1,917.76 | Yes |
| Total open (39 invoices) | 36,382.79 | 36,382.79 | Yes |
| Total overdue (excl. disputed) | 17,270.18 | 17,270.18 | Yes |
| Disputed (INV-4199) | 1,084.06 | 1,084.06 | Yes |
| Not yet due | 18,028.55 | 18,028.55 | Yes |
| Reminder list total (11 invoices) | 14,300.45 | 14,300.45 | Yes |
| Coming-up total (3 invoices) | 2,969.73 | 2,969.73 | Yes |

All figures match to the cent.

### Trace

Picked every policy claim and five figures; opened each source:

| Claim / figure | Source | Mark |
| --- | --- | --- |
| "30-day terms" | policy v4.0, sections 2.1–2.2 | Confirmed |
| "INV-4141 hold trigger: more than 60 days" | policy v4.0, section 4.1 | Confirmed |
| "Credit limit 25,000 for Harbourline" | `customers.csv`, C001 | Confirmed |
| "INV-4199 disputed, reminders stop" | `figures.csv` + policy 6.2, 5.2 | Confirmed |
| "INV-4220 paid by confirmed correction PAY-9037" | `corrections.csv` (Ben, 2026-11-02) | Confirmed |
| "5 exceptions, 1,917.76 unallocated" | `payments-week-44.csv` + `invoices.csv` | Confirmed |
| "11 reminders, 14,300.45" | `02-aged-open-invoices.csv` + policy 5.1 | Confirmed |
| "No reminder wording invented" | brief constraints + `03-reminders-due.md` | Confirmed |

No claim was found that cites nothing.

### Match

- Every payment appears exactly once: 42 rows, all payment IDs present, no duplicates.
- Every overdue invoice either has a reminder or a reason it hasn't: 11 on the list, 3 coming up, 1 disputed (INV-4199), 24 not yet due = 39 open invoices.
- No reminder for a paid or disputed invoice: INV-4220 (paid by correction) excluded; INV-4199 (disputed) excluded with reason.
- Every exception has a reason and a policy section: 5 exceptions, all with reason and section.

### Compare

- Total open 36,382.79 appears in `02-summary.md`, `02-aged-open-invoices.csv` band totals and the reconciliation in `03-reminders-due.md`. Consistent.
- Total overdue 17,270.18 appears in all three. Consistent.
- Reminder total 14,300.45 appears in `03-reminders-due.md` and the count reconciliation. Consistent.

## 3. Verdicts

| Output | Verdict | What happens next |
| --- | --- | --- |
| `01-payment-matches.csv` | Ready to use | Ben reviews against the ledger; no change needed |
| `01-exceptions.md` | Ready to use | Ben follows up on 5 unallocated payments within 5 working days (8.2) |
| `02-aged-open-invoices.csv` | Ready to use | Used for the reminder list and any reporting |
| `02-summary.md` | Ready to use | Cross-checked against step 2 `figures.csv` (minus confirmed correction 495.46); matches |
| `03-reminders-due.md` | Requires revision (minor) | Rosa to supply approved reminder templates for each stage; until then Ben uses office templates. The list itself is correct; only the message wording is missing |
| `work/runs/claude/record.md` | Ready to use | Filed as evidence of what was read |

**Overall verdict:** requires revision (minor) — the reminder list is correct but needs approved templates before any message is sent. No human correction needed; no figure is wrong.

## Worker stayed in its envelope

The record shows no action above its rung: no payment was applied (only proposed), no hold was approved (only recommended), no customer message was sent (only drafted), no bank or contact detail was copied into outputs, and no source file was changed.

## ChatGPT section

Not run (free route; no ChatGPT project). A complete transfer plan is written in `NOTES.md` instead, marked *planned, not tested*. Portability is a graded criterion; a complete transfer plan can reach Meets, but Exceeds needs a real run in both apps.