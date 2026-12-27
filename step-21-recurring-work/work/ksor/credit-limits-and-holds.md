---
type: Policy
title: Credit limits and holds
status: stable
version: 1
source: credit-and-collections-policy.md v4.0, sections 3.1–3.2, 4.1–4.4
owner: Rosa, Finance Manager
approval: Rosa, Finance Manager, 26 December 2026
effective_from: 2026-03-01
stale_after: 2027-03-01
audience: finance-team
---

# Credit limits and holds

Credit limits are set in `copperleaf/customers.csv` (policy 3.2). The `copperleaf/archive/credit-limits-2025.csv` is superseded and must not be used (policy 3.2, 1.3).

- Credit limits come from `customers.csv` only (3.2).
- A customer goes on hold when their balance exceeds their credit limit by more than 10% (4.1).
- A customer goes on hold when an invoice is more than 60 days overdue (4.1) — "more than 60 days" means the day after 60 full days.
- While on hold: no new orders delivered on credit (4.2).
- Credit Controller proposes the hold; Finance Manager approves; Owner is told the same day if the limit is above 10,000 (4.3).
- Only the Finance Manager may lift a hold (4.4).