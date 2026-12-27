# Rerun — corrected run (step 23)

**Run:** rerun after incident. **Date:** 2026-11-03. **Job:** same weekly receivables run, corrected.

**What changed:** brief v2 names credit-limits.csv (current, not the archive sheet), policy v4.0 (30-day terms), and the KSoR concepts. The run uses only approved knowledge.

**Output:** 42 payments matched (31,367.91), 39 open invoices (36,382.79), 11 reminders (14,300.45). No holds proposed on customers under their limit. Harbourline flagged as 72 days overdue (not 45-day terms).

**Record:** files read: invoices.csv, customers.csv, credit-limits.csv (current), credit-and-collections-policy.md (v4.0), ksor/* (all five, approved). No errors. Output saved to work/rerun/output.md.