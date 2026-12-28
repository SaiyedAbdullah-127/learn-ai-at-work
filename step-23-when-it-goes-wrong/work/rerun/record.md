# Rerun — corrected run (step 23)

**Run:** rerun after incident. **Date:** Monday 2 November 2026 (`2026-11-02`). **Job:** same weekly receivables run, corrected.

**What changed:** `work/brief.md` (v2.0) explicitly names `copperleaf/customers.csv` (current, not the archive sheet), policy v4.0 (30-day terms), `copperleaf/payments-week-44.csv`, `step-07-month-end-setup/work/month-end/corrections.csv`, and `work/ksor/*`, and requires every run to list all files read and their dates at the top of its output.

**Output:** 42 payments matched (31,367.91), 39 open invoices (36,382.79), 11 reminders (14,300.45). No holds proposed on customers under their limit (The Lantern Room 6,484.91 < 7,000.00). Harbourline `INV-4141` flagged as 72 days overdue under 30-day terms (not 57 days under 45-day terms).

**Record — files read (all dated 2026-11-02 / v4.0 effective 2026-03-01):**
- `copperleaf/invoices.csv` (2026-11-02)
- `copperleaf/payments-week-44.csv` (2026-11-02)
- `copperleaf/customers.csv` (2026-11-02)
- `step-07-month-end-setup/work/month-end/corrections.csv` (2026-11-02)
- `copperleaf/policies/credit-and-collections-policy.md` v4.0 (effective 2026-03-01)
- `work/ksor/*` (all five concepts, stable, approved 2026-12-26)
- `copperleaf/archive/credit-limits-2025.csv`: **not read**.

No errors. Output saved to `work/rerun/output.md`.
