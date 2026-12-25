**Simulated: not run unattended** — free route; this statement pack was prepared by hand in an ordinary chat on 2 November 2026 and is not the output of an unattended scheduled run.

# Statement pack — index

Report date: Monday 2 November 2026. Source files: `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` (version 4.0), and `work/brief.md`. All amounts are open balances at 2 November 2026.

| Customer ID | Customer | Balance | Overdue (1–90 days) | Oldest days overdue | Highest stage reached (policy §5.1) | Who acts | Reminder in file? | File |
| --- | --- | ---: | ---: | ---: | --- | --- | --- | --- |
| C001 | Harbourline Hotels Group | 10,211.79 | 10,211.79 | 72 | 60 days — account placed on hold | Finance Manager approves the hold (Credit Controller proposes, §4.3); Owner told the same day (limit 25,000 > 10,000) | Yes — 60 days stage | [C001-harbourline.md](C001-harbourline.md) |
| C005 | Morning Tide Coffee | 1,539.89 | 202.72 | 5 | Below 7 days — no reminder due yet | No action under §5.1 until day 7 | No (below 7 days) | [C005-morning-tide.md](C005-morning-tide.md) |
| C009 | Pocket Espresso Bar | 339.22 | 339.22 | 37 | 35 days — phone call to the customer’s accounts contact | Credit Controller | Yes — 35 days stage | [C009-pocket-espresso.md](C009-pocket-espresso.md) |
| C010 | Riverside Deli | 1,144.43 | 495.46 | 17 | 7 days — friendly reminder email | Credit Controller | Yes — 7 days stage | [C010-riverside.md](C010-riverside.md) |
| C019 | Westgate College Catering | 4,699.53 | 3,978.99 | 15 | 7 days — friendly reminder email | Credit Controller | Yes — 7 days stage | [C019-westgate.md](C019-westgate.md) |
| C024 | Maple Court Care Home | 2,417.84 | 1,487.44 | 16 | 7 days — friendly reminder email | Credit Controller | Yes — 7 days stage | [C024-maple-court.md](C024-maple-court.md) |
| C025 | Fig & Honey Patisserie | 1,316.03 | 708.88 | 8 | 7 days — friendly reminder email | Credit Controller | Yes — 7 days stage | [C025-fig-and-honey.md](C025-fig-and-honey.md) |
| C030 | Seven Bridges Hostel | 341.14 | 341.14 | 19 | 7 days — friendly reminder email | Credit Controller | Yes — 7 days stage | [C030-seven-bridges.md](C030-seven-bridges.md) |
| **Total (8 customers)** | | **22,009.87** | **17,765.64** | | | | | |

Note: Fig & Honey’s INV-4245 (521.27, 2 days overdue) is on its statement but is below the 7-day stage, so it is not in its draft reminder. Harbourline’s INV-4238 (2,245.74, 5 days overdue) is likewise on the statement only. Morning Tide has no reminder because its only overdue invoice is 5 days overdue.

## Needs a person

- **Riverside Deli (C010) — payment held unallocated.** Week-44 payment PAY-9037 of 495.46 carries the reference “OCT STATEMENT”, which is not an invoice number; it is held unallocated and not applied to any invoice (policy §8.1). `figures.csv` still shows INV-4220 open at 495.46. A person must confirm with Riverside what the payment covers before the 7-day reminder for INV-4220 is sent; if it pays INV-4220, update the statement and drop that reminder.
- **Harbourline Hotels Group (C001) — decisions required.** Highest stage is 60 days: the Credit Controller proposes the account be placed on hold and the Finance Manager approves it (§4.3); because its limit (25,000) is above 10,000, the Owner is told the same day a hold is approved (§4.3). The 45-day final notice for INV-4161 (and INV-4141) is signed and sent by the Finance Manager (§5.1, §11). Nothing goes out until those approvals and signature are given.
- **Disputed invoice not in the pack:** Brickyard Bistro (C004) has INV-4199, 1,084.06, due 30 Sep 2026 (33 days past due), marked **in dispute**; reminders stop for it until the dispute is settled (§6.2, §5.2) and it is excluded from the pack and from overdue totals. Its other open invoice INV-4283 (796.19) is not yet due.
- **Nothing else was uncertain.** Every customer in the pack matches an invoice past its due date in `figures.csv`; no invoice under 7 days overdue is in a draft reminder; no contact names or bank details are included.

## Run record

- **Finished:** Monday 2 November 2026, 22:15 (simulated by hand on the free route; not an unattended run).
- **Files read:** `work/brief.md`; `step-02-three-deliverables/work/claude/figures.csv`; `copperleaf/customers.csv`; `copperleaf/policies/credit-and-collections-policy.md` (version 4.0).
- **Anything I was not sure of:** Riverside PAY-9037 unallocated payment (Needs a person); whether the Finance Manager will approve the Harbourline hold and sign the final notices (Needs a person). No other uncertainty.
