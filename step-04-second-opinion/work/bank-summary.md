# Copperleaf Supply — Receivables summary for the bank

**As of Monday 2 November 2026.** Prepared for the overdraft renewal. All amounts are from Copperleaf's invoice ledger at that date.

## What customers owe

Customers owe **36,878.25** across **40 open invoices**. Of this, **17,765.64 is overdue** (1 to 90 days past its due date) and 18,028.55 is not yet due.

| Age band | Amount |
| --- | ---: |
| Not yet due | 18,028.55 |
| 1 to 30 days overdue | 12,441.91 |
| 31 to 60 days overdue | 3,908.97 |
| 61 to 90 days overdue | 1,414.76 |
| Over 90 days overdue | 0.00 |
| **Overdue total (1 to 90 days)** | **17,765.64** |
| Disputed — INV-4199, Brickyard Bistro (on its own line) | 1,084.06 |
| **Total still open** | **36,878.25** |

The disputed invoice INV-4199 (1,084.06) is shown on its own line and is **not** counted in the overdue total. Reminders for it stop until the dispute is settled (policy §6.2).

## Largest single exposure

The largest customer balance is **Harbourline Hotels Group (C001): 10,211.79**, or 27.7% of the total still open, across five open invoices. That is **14,788.21 within its 25,000 credit limit**. Its oldest invoice, INV-4141 (1,414.76), is **72 days overdue**, which triggers the hold rule below. No customer's open balance is over its credit limit.

## What the credit policy does about late accounts

Copperleaf's Credit and Collections Policy (version 4.0, effective 1 March 2026) sets:

- **Payment terms:** 30 days from the invoice date (§2.1); the standard changed from 45 to 30 days on 1 March 2026 (§2.2).
- **Reminder schedule:** friendly reminder at 7 days overdue; second reminder with a statement of the account at 21 days; phone call to the customer's accounts contact at 35 days; final notice at 45 days, signed by the Finance Manager; account placed on hold at 60 days (§5.1).
- **Holds:** an account is placed on hold when any invoice is **more than 60 days overdue**, or when its balance is more than 10% over its credit limit (§4.1). While on hold, no new orders are delivered on credit (§4.2). The Credit Controller proposes a hold and the Finance Manager approves it; only the Finance Manager may lift a hold (§4.3–4.4). For Harbourline, whose limit is above 10,000, the Owner is told the same day a hold is approved (§4.3).
- **Safeguards:** reminders are never sent for a paid, credited or disputed invoice (§5.2) and are never sent automatically — a person reads and sends every customer message (§5.3). Credit limits are taken only from the customer list (§3.2).
- **Write-offs:** a debt is written off only after at least two documented attempts to collect it and only when collection is unlikely (§7.1); the Finance Manager approves up to 250 and the Owner anything larger (§7.2).

**Current position:** eight customers have overdue invoices (1 to 90 days); Harbourline is the only customer with an invoice more than 60 days overdue (INV-4141, 72 days), so its account meets the hold rule under §4.1.

**Sources:** figures from `step-02-three-deliverables/work/claude/figures.csv` (report date 2 November 2026) and `copperleaf/customers.csv` (credit limit); policy from `copperleaf/policies/credit-and-collections-policy.md`, version 4.0.
