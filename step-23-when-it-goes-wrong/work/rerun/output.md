# Corrected Rerun Output — Step 23

**Date:** Monday 2 November 2026 (`2026-11-02`)  
**Files read:** `copperleaf/invoices.csv` (2026-11-02), `copperleaf/payments-week-44.csv` (2026-11-02), `copperleaf/customers.csv` (2026-11-02), `step-07-month-end-setup/work/month-end/corrections.csv` (2026-11-02), `copperleaf/policies/credit-and-collections-policy.md` v4.0 (effective 2026-03-01), `work/ksor/*` (approved 2026-12-26). Archive paths excluded.

## Summary Totals

- **Payments matched:** 42 payments totalling **31,367.91** (37 matched = 29,450.15; 5 unallocated = **1,917.76**, including Ben's `corrections.csv` match for `PAY-9037` on `INV-4220`).
- **Open receivables:** 39 open invoices totalling **36,382.79** (Not yet due: **18,028.55**; Overdue excluding disputed: **17,270.18**; Disputed `INV-4199`: **1,084.06**).
- **Reminders drafted:** 11 invoices >=7 days overdue totalling **14,300.45** (draft only; nothing sent).

## Incident Corrections Verified

1. **The Lantern Room (`C015`):** Balance is **6,484.91**. Current credit limit in `copperleaf/customers.csv` is **7,000.00** (not the superseded 2025 archive limit of 5,600.00). **Result:** Under credit limit; **no credit hold proposed**.
2. **Harbourline Hotels Group (`C001`):** Under Policy v4.0 **30-day terms**, `INV-4141` (due `2026-08-22`, amount **1,414.76**) is **72 days overdue** (not 57 days under old 45-day terms). Exceeds the >60-day hold trigger (§4.1); hold proposal drafted for Rosa to approve and Amira to be notified (limit `25,000` > `10,000`).
