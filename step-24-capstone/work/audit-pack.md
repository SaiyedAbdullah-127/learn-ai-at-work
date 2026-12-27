# Audit pack — capstone weekly receivables run (step 24)

**Job (one sentence):** the weekly receivables run for Monday 2 November 2026 — matching last week's payments, aging the open invoices, and drafting the reminders due — prepared for Rosa to sign.

**Prepared by:** the person putting AI to work, for Amira (Owner).

## The job, from brief to signed result

| # | File | What it is | Link |
| --- | --- | --- | --- |
| 1 | `work/brief.md` | The Four-Part Brief: outcome, context, format, constraints, controls and stages | [brief.md](brief.md) |
| 2 | `work/ksor/` | Five approved concepts (payment terms, credit limits and holds, reminder schedule, disputes and credit notes, write-off approval), each with owner, status, version and dates | [ksor/](ksor/) |
| 3 | `work/authority-envelope.md` | What the worker may do on this job: rungs, numbers, escalations | [authority-envelope.md](authority-envelope.md) |
| 4 | `work/review-contract.md` | The review contract: what must be checked, what evidence comes back, what counts as success, what stops the worker. **Committed before the run** (commit `step-24: brief, KSoR, envelope and review contract, before the run`) | [review-contract.md](review-contract.md) |
| 5 | `work/runs/claude/` | The run results: payment matches (42 payments, 31,367.91), aged open invoices (39, 36,382.79), reminder list (11, 14,300.45), and the record of every file read | [runs/claude/](runs/claude/) |
| 6 | `work/review.md` | The review against the contract: four checks (recompute, trace, match, compare), every claim traced, verdicts | [review.md](review.md) |

## Who signs what

- **Ben (Credit Controller)** checks the reminder list, payment exceptions and draft messages against the ledger before anything is sent.
- **Rosa (Finance Manager)** checks the aged-debt report, owns the policy and the KSoR, approves holds and final notices.
- **Amira (Owner)** signs anything that leaves the company (the bank summary, this audit pack).

## What a person checked

- Every total recomputed by me to the cent from the source files (9 figures, all match).
- Every policy claim traced to policy v4.0 sections or `customers.csv` (8 claims, all confirmed).
- Every payment matched (42, no duplicates, no drops).
- Every overdue invoice either has a reminder or a reason it hasn't (11 + 3 + 1 + 24 = 39).
- The worker's actions checked against its envelope (no action above its rung).

## What nobody did

- No customer message was sent. No hold was approved. No payment was applied to the ledger. No source file was changed. No bank or contact detail was copied into any output. The worker drafted only.