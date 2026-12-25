# Morning check — statement pack, Monday 2 November 2026

Free route: the overnight job was run by hand in an ordinary Claude chat and the pack is marked **simulated: not run unattended** at the top of `index.md` and of each customer file. Drafts only; nothing was sent.

## 1. The right customers

Counted from `figures.csv` (report date 2 November 2026): 40 open invoices, of which 12 have a `days_overdue` of 1 or more, belonging to **8** customers: C001 Harbourline, C005 Morning Tide, C009 Pocket Espresso, C010 Riverside, C019 Westgate, C024 Maple Court, C025 Fig & Honey, C030 Seven Bridges. `statement-pack/` has `index.md` and exactly those 8 customer files; no customer with only not-yet-due invoices is included. Disputed INV-4199 (Brickyard Bistro, C004, 1,084.06) is not included in the pack or in overdue totals — its only other invoice is not yet due and it gets no reminder (§6.2, §5.2).

## 2. Every amount

Re-added every customer's open invoices from `figures.csv` by hand:

| Customer | Invoices | Sum checked | Balance in file | Overdue in file |
| --- | --- | ---: | ---: | ---: |
| C001 Harbourline | 1,414.76 + 1,115.12 + 2,583.78 + 2,852.39 + 2,245.74 | 10,211.79 | 10,211.79 | 10,211.79 |
| C005 Morning Tide | 202.72 + 429.66 + 537.74 + 369.77 | 1,539.89 | 1,539.89 | 202.72 |
| C009 Pocket Espresso | 210.07 + 129.15 | 339.22 | 339.22 | 339.22 |
| C010 Riverside | 495.46 + 412.23 + 236.74 | 1,144.43 | 1,144.43 | 495.46 |
| C019 Westgate | 3,037.99 + 941.00 + 720.54 | 4,699.53 | 4,699.53 | 3,978.99 |
| C024 Maple Court | 1,487.44 + 930.40 | 2,417.84 | 2,417.84 | 1,487.44 |
| C025 Fig & Honey | 187.61 + 521.27 + 607.15 | 1,316.03 | 1,316.03 | 708.88 |
| C030 Seven Bridges | 341.14 | 341.14 | 341.14 | 341.14 |
| **Total** | | **22,009.87** | **22,009.87** | **17,765.64** |

Every statement line matches the corresponding `figures.csv` row (invoice number, dates, days overdue, amount open). Overdue total 17,765.64 matches step 02's overdue figure. Two balances added by hand: C001 1,414.76 + 1,115.12 + 2,583.78 + 2,852.39 + 2,245.74 = 10,211.79; C025 187.61 + 521.27 + 607.15 = 1,316.03. Both match the files.

**Correction made:** the index's "Reminder in file?" column first said "60 days-day stage" and similar; I corrected it to "60 days stage" (and 35, 7). No amount was wrong.

## 3. Every stage (policy §5.1)

Worked out days overdue from the due date to 2 November 2026 for the oldest non-disputed invoice:

| Customer | Oldest invoice | Due date | Days overdue by hand | Stage in file | Correct under §5.1? |
| --- | --- | --- | ---: | --- | --- |
| C001 Harbourline | INV-4141 | 22 Aug 2026 | 9 + 30 + 31 + 2 = 72 | 60 days — account placed on hold (proposed; Finance Manager approves, §4.3; Owner told same day, limit 25,000 > 10,000) | Yes — over 60 days; final notice stage for INV-4161 (58 days) also flagged, signed by Finance Manager |
| C005 Morning Tide | INV-4237 | 28 Oct 2026 | 3 + 2 = 5 | No reminder; below 7 days | Yes — reminders start at 7 days |
| C009 Pocket Espresso | INV-4196 | 26 Sep 2026 | 4 + 31 + 2 = 37 | 35 days — phone call to accounts contact | Yes |
| C010 Riverside | INV-4220 | 16 Oct 2026 | 15 + 2 = 17 | 7 days — friendly reminder email | Yes, subject to the held-payment note (below) |
| C019 Westgate | INV-4224 | 18 Oct 2026 | 13 + 2 = 15 | 7 days — friendly reminder email | Yes |
| C024 Maple Court | INV-4221 | 17 Oct 2026 | 14 + 2 = 16 | 7 days — friendly reminder email | Yes |
| C025 Fig & Honey | INV-4234 | 25 Oct 2026 | 6 + 2 = 8 | 7 days — friendly reminder email | Yes; INV-4245 at 2 days is on the statement only |
| C030 Seven Bridges | INV-4217 | 14 Oct 2026 | 17 + 2 = 19 | 7 days — friendly reminder email | Yes |

No draft reminder includes an invoice under 7 days overdue: Harbourline's INV-4238 (5 days) and Fig & Honey's INV-4245 (2 days) are on the statements only. Each reminder is marked **DRAFT, NOT SENT** and states who sends or acts: Credit Controller for 7–35 days; Finance Manager signs final notice and approves holds (§5.1, §11, §4.3).

## 4. Disputed invoice

INV-4199 (Brickyard Bistro, 1,084.06, 33 days past due) is not in the pack and has no reminder; the pack notes it is in dispute and reminders stop until settled (§6.2, §5.2).

## 5. Who signs, and no personal details

- Harbourline's hold is a **proposal** for the Finance Manager to approve (§4.3), with the Owner told the same day because its limit (25,000) is above 10,000 (§4.3). The 45-day final notice is signed by the Finance Manager (§5.1, §11).
- Every letter is addressed to "Accounts Payable team, <customer name>". I searched the pack: no contact names, email addresses, phone numbers or bank details appear.
- "Needs a person" is used: Riverside's unallocated payment PAY-9037 (495.46, reference "OCT STATEMENT", policy §8.1) is listed in `index.md` and marked in its statement; the pack says to confirm with Riverside before the INV-4220 reminder is sent and to drop it if the payment covers that invoice. The Harbourline approvals and signature are also listed as needing a person.

## 6. Nothing sent, nothing else changed

No email was sent, no customer was contacted and no file outside `step-05-overnight-client-job/work/` was changed. A run record at the end of `index.md` gives finish time 22:15 on 2 November 2026, the files read (`brief.md`, `figures.csv`, `customers.csv`, the policy) and what was uncertain (Riverside payment; Harbourline approvals). `figures.csv` still shows INV-4220 open at 495.46 because PAY-9037 remains unapplied.
