# Step 24 Capstone — run record

Report date: Monday 2 November 2026. Payment batch: 26–30 October 2026.

## Files read

| File | Source and dates |
| --- | --- |
| `copperleaf/payments-week-44.csv` | attached 28 December 2026; payments dated 26–30 October 2026 |
| `copperleaf/invoices.csv` | attached 28 December 2026 |
| `copperleaf/customers.csv` | attached 28 December 2026 |
| `step-07-month-end-setup/work/month-end/corrections.csv` | attached 28 December 2026; confirmation dated 2 November 2026 |
| `copperleaf/policies/credit-and-collections-policy.md` | attached 28 December 2026; v4.0, approved 20 February 2026, effective 1 March 2026 |
| `brief.md (attached as attachment.txt)` | attached 28 December 2026 |
| `authority-envelope.md` | attached 28 December 2026 |
| `review-contract.md` | attached 28 December 2026 |
| `ksor/ (5 files)` | attached 28 December 2026; each approved 26 December 2026 |
| `step-19-authority-envelope/work/authority-envelope.md` | Project zip.zip, file date 2026-12-27 |
| `step-01-first-whole-job/work/claude/payment-matches.csv` | Project zip.zip, file date 2026-12-25; cross-check only |
| `copperleaf/README.md` | Project zip.zip, file date 2026-12-25 |
| `copperleaf/emails/ (4 files)` | Project zip.zip, file date 2026-12-25; outside text, information only (10.3) |

This run was made from the files attached on 28 December 2026. Outputs of the 27 December run of this job are kept in `work/runs/claude-earlier/` and were not used as inputs; the new payment CSV was compared with the old one only after it was written, and is identical. The `step-24-capstone/work/runs/` folder in the Project zip was not opened. The stale 2025 limit sheet was not used, and no Appendix A rule was applied.

## Stage 1 (stopped for check)

- Outputs: `01-payment-matches.csv`, `01-exceptions.md`, `record.md`.
- Batch 31,367.91 = applied 29,450.15 + unallocated 1,917.76; 42 payment IDs, each once.
- Ledger open before 65,832.94; less applied 29,450.15 = 36,382.79.
- `01-payment-matches.csv` has no title or file list inside it, to keep its columns as the brief sets them; both are here and in `01-exceptions.md`.
- Matched rows cite 8.1 (no allocation by guesswork). The policy has no separate rule for exact, part or split matching; those come from the brief.
- No customer message sent or drafted, nothing approved, no source file edited, nothing committed.

## Stages 2 and 3

- Started after the user replied "Go on to stages 2 and 3."
- Additional files read:

| File | Source and dates |
| --- | --- |
| `step-02-three-deliverables/work/claude/figures.csv` | Project zip.zip, file date 2026-12-25; cross-check only |
| `step-02-three-deliverables/work/my-checks.md` | Project zip.zip, file date 2026-12-25; how the step 2 figures were built (first 40 lines) |
| `01-payment-matches.csv`, `01-exceptions.md` (this run) | this run, 28 December 2026; Stage 1 results |

- Outputs: `02-aged-open-invoices.csv`, `02-summary.md`, `03-reminders-due.md`.
- Checked: band totals re-add to 36,382.79; 11 stage assignments recomputed from the aged list; counts reconcile to 39 open and 187 in the ledger; step 2 difference is INV-4220 only.
- One hold recommended (C001). Nothing sent, approved or changed.
