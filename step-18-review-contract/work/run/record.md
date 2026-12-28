# Run record: Step 18, Stages 1 to 3

Report date: Monday 2 November 2026. Brief v1.3 under the step 18 review contract. Output folder `work/run/`, as the request said (the brief names `work/runs/claude/` or `work/runs/fresh/`).

## Files read

| File | Used for |
| --- | --- |
| Attached `brief.md`, `review-contract.md` | Instructions; both compared as identical to the repository copies |
| Attached `run-17.zip` | File list only (five earlier outputs; contents not opened) |
| Project file `zip.zip` | Repository holding the sources below |
| `copperleaf/payments-week-44.csv` | Payments |
| `copperleaf/invoices.csv` | Ledger |
| `copperleaf/customers.csv` | Customer names (contact columns not copied into outputs) |
| `copperleaf/policies/credit-and-collections-policy.md` (v4.0) | Rules |
| `step-07-month-end-setup/work/month-end/corrections.csv` | Confirmed allocation (PAY-9037) |
| `copperleaf/README.md` | Background |
| `copperleaf/emails/` (four emails) | Information only |
| `step-01-first-whole-job/work/claude/payment-matches.csv` | Cross-check, after matching |

Not used: `copperleaf/archive/credit-limits-2025.csv`, policy Appendix A, and any step 17 or 18 run output.

## Checks run

- 42 payments in the source, 42 rows in the output, each ID once; names and amounts agree with the source.
- Batch 31,367.91 = applied 29,450.15 + unallocated 1,917.76, on every row and in total. The batch total was also summed separately from the source file.
- Cross-check with step 1 (applied 25,784.54): differences only on PAY-9035, 9036, 9037 and 9038, which step 1 left for a person. They total 3,665.61, the whole difference. They are now applied under the brief's part-payment, overpayment and split rules and the confirmed correction.

## Notes for the reviewer

- Policy 4.0 has no section for an exact match, a part payment or a split. Those rows cite 8.1 (no guesswork) as the nearest rule.
- The repository already holds files in `step-18-review-contract/work/run/`. They were not opened or overwritten.
- These checks are the worker's own, not an independent review.

## Stages 2 and 3

The person replied "Go on to stages 2 and 3" after the stage 1 handoff.

- Also read: `step-02-three-deliverables/work/claude/figures.csv` (cross-check only) and the stage 1 output.
- 39 open invoices, 36,382.79: equals ledger open less applied payments; each invoice appears once.
- 11 invoices on the reminder list match every non-disputed invoice 7 or more days overdue; none is disputed or paid.
- Only difference from step 2: INV-4220 (495.46), paid under the confirmed correction.
- The review contract asks for a reason and policy section on every row; the brief fixes the columns of file 02 without them. The brief's columns were kept and the reasons put in `02-03-row-evidence.csv`. A person should decide whether that is enough.

## Status

All three stages drafted. Nothing sent, no hold placed, nothing committed, no source file edited.
