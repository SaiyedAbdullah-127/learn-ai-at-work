# Fact-check — bank summary

Summary checked: `step-04-second-opinion/work/bank-summary.md`, final version as of 2 November 2026. I traced every figure and every policy claim in the summary to its source and confirmed it. Sources: `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` (version 4.0).

## Figures

| Claim or figure in the summary | Source and how I checked it | Confirmed? |
| --- | --- | --- |
| As of Monday 2 November 2026 | Report date used to compute every `days_overdue` in `figures.csv` (date minus due date) | Yes |
| Customers owe 36,878.25 | Sum of `amount_open` in all 40 rows of `figures.csv`. By hand in bands: 18,028.55 + 12,441.91 + 3,908.97 + 1,414.76 + 0.00 + 1,084.06 = 36,878.25; also Summary B12 of the workbook | Yes |
| 40 open invoices | Count of rows in `figures.csv` (24 + 11 + 3 + 1 + 0 + 1 = 40) | Yes |
| 17,765.64 overdue (1 to 90 days) | Sum of the 1 to 30, 31 to 60 and 61 to 90 bands: 12,441.91 + 3,908.97 + 1,414.76 = 17,765.64; excludes the disputed invoice | Yes |
| 18,028.55 not yet due | SUMIF of `Not yet due` rows in `figures.csv` (24 invoices) | Yes |
| 1 to 30 days: 12,441.91 | 11 invoices in the 1–30 band: sum of INV-4206 129.15, INV-4207 2,852.39, INV-4217 341.14, INV-4220 495.46, INV-4221 1,487.44, INV-4224 3,037.99, INV-4231 941.00, INV-4234 187.61, INV-4237 202.72, INV-4238 2,245.74 and INV-4245 521.27 = 12,441.91 | Yes |
| 31 to 60 days: 3,908.97 | Three invoices: INV-4161 1,115.12 + INV-4193 2,583.78 + INV-4196 210.07 = 3,908.97 | Yes |
| 61 to 90 days: 1,414.76 | One invoice: INV-4141, 1,414.76, due 22 Aug 2026 → 72 days | Yes |
| Over 90 days: 0.00 | No open invoice has `days_overdue` > 90 | Yes |
| Disputed — INV-4199, Brickyard Bistro: 1,084.06 | `figures.csv` row INV-4199, band Disputed, amount 1,084.06; also `copperleaf/invoices.csv` status Disputed | Yes |
| Disputed not counted in overdue | Overdue total 17,765.64 = bands 1–30 + 31–60 + 61–90, which does not include the Disputed band | Yes |
| Harbourline Hotels Group (C001): 10,211.79 | Sum of the 5 C001 rows in `figures.csv`: 1,414.76 + 1,115.12 + 2,583.78 + 2,852.39 + 2,245.74 = 10,211.79; largest of all customers | Yes |
| 27.7% of total still open | 10,211.79 ÷ 36,878.25 = 0.27690… → 27.7% | Yes |
| Five open invoices for Harbourline | Count of C001 rows in `figures.csv` = 5 | Yes |
| 14,788.21 within its 25,000 credit limit | `customers.csv` C001 credit_limit = 25000; 25,000 − 10,211.79 = 14,788.21 | Yes |
| Oldest invoice INV-4141 (1,414.76), 72 days overdue | `figures.csv` INV-4141 due 2026-08-22, days_overdue 72 (22 Aug→31 Aug 9 + Sep 30 + Oct 31 + 2 Nov = 72). Longest C001 days | Yes |
| No customer's open balance is over its credit limit | Checked all 19 customers with open invoices in `figures.csv` against `credit_limit` in `customers.csv`: every balance ≤ limit (highest use: The Lantern Room 6,484.91 of 7,000) | Yes |
| Policy version 4.0, effective 1 March 2026 | Header table of the policy: Version 4.0; Effective from 1 March 2026 | Yes |
| Eight customers have overdue invoices (1 to 90 days) | Distinct customer_ids in `figures.csv` with 1 ≤ days_overdue ≤ 90 and not disputed: C001, C005, C009, C010, C019, C024, C025, C030 = 8 | Yes |
| Harbourline is the only customer with an invoice more than 60 days overdue | Only open non-disputed rows with days_overdue > 60: INV-4141 (C001, 72 days); next highest is 58 days | Yes |

## Policy claims

| Claim in the summary | Policy section and exact wording checked | Confirmed? |
| --- | --- | --- |
| 30 days from invoice date | §2.1: "Our standard payment terms are 30 days from the invoice date." | Yes |
| Changed from 45 to 30 days on 1 March 2026 | §2.2: "From 1 March 2026, the standard terms changed from 45 days to 30 days for every account" | Yes |
| Friendly reminder at 7 days | §5.1 table: 7 → Friendly reminder email → Credit Controller | Yes |
| Second reminder with statement at 21 days | §5.1 table: 21 → Second reminder, with a statement of the account → Credit Controller | Yes |
| Phone call to accounts contact at 35 days | §5.1 table: 35 → Phone call to the customer's accounts contact → Credit Controller | Yes |
| Final notice at 45 days signed by the Finance Manager | §5.1 table: 45 → Final notice, signed by the Finance Manager → Finance Manager; §11: Final notice (45 days) → Finance Manager signs and sends | Yes |
| Account placed on hold at 60 days | §5.1 table: 60 → Account placed on hold (section 4) → Finance Manager | Yes |
| Hold when any invoice more than 60 days overdue | §4.1: "any invoice is more than 60 days overdue" | Yes |
| Hold when balance more than 10% over credit limit | §4.1: "the balance is more than 10 percent over the credit limit" | Yes |
| While on hold, no new orders delivered on credit | §4.2: "While an account is on hold, no new orders are delivered on credit." | Yes |
| Credit Controller proposes a hold; Finance Manager approves | §4.3: "The Credit Controller proposes a hold. The Finance Manager approves it." | Yes |
| Owner told same day for limits above 10,000 | §4.3: "For a customer whose limit is above 10,000, the Owner is told the same day." Harbourline limit 25000 > 10000 | Yes |
| Only Finance Manager may lift a hold | §4.4: "Only the Finance Manager may lift a hold" | Yes |
| Reminders never sent for paid, credited or disputed invoice | §5.2: "A reminder is never sent for an invoice that has been paid, credited or disputed." | Yes |
| Reminders never sent automatically; a person reads and sends every message | §5.3: "No reminder may be sent by any tool automatically. A person reads and sends every customer message." | Yes |
| Reminders stop for disputed invoice until settled | §6.2: "Reminders stop for a disputed invoice until the dispute is settled." | Yes |
| Credit limits taken only from customer list | §3.2: "The current limit for each customer is the figure in Copperleaf's customer list (customers.csv). No other list, spreadsheet or email is a valid source of credit limits." | Yes |
| Write-off only after at least two documented attempts and when collection unlikely | §7.1: "A debt is written off only after at least two documented attempts to collect it, and only when collection is unlikely." | Yes |
| Finance Manager approves up to 250; Owner larger | §7.2: "The Finance Manager may approve a write-off up to 250. Any larger write-off needs the Owner's approval." | Yes |
| Sources line: `figures.csv`, `customers.csv`, policy v4.0 | All three files exist at the named paths; report date 2 November 2026; policy header says Version 4.0 | Yes |

## Nothing extra

Every number and every claim in the final summary appears in the two tables above. I also checked the superseded-rules appendix (Appendix A) so no old rule slipped in: the 45-day terms and the 90-day hold rule are superseded and not used. No figure or claim in the summary is untraced; no change needed after the second-opinion edits.

**Checked by Syed Muhammad Abdullah Maududi, 2 November 2026.**
