# Rerun — corrected run (step 23)

**Run:** rerun after incident. **Date:** 2026-11-03. **Job:** same weekly receivables run, corrected.

**What changed:** brief v2 names `copperleaf/customers.csv` (current, not the archive sheet), policy v4.0 (30-day terms), and the KSoR concepts, and requires every run to list the files read and their dates at the top of its output.

**Output:** 42 payments matched (31,367.91), 39 open invoices (36,382.79), 11 reminders (14,300.45). No holds proposed on customers under their limit (The Lantern Room 6,484.91 < 7,000.00). Harbourline `INV-4141` flagged as 72 days overdue under 30-day terms (not 57 days under 45-day terms).

**Record:** files read: `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` (v4.0), `work/ksor/*` (all five, approved). `copperleaf/archive/credit-limits-2025.csv` not read. No errors. Output saved to `work/rerun/output.md`.
