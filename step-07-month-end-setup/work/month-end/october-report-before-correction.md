# Copperleaf Supply — October month-end receivables report

**Run date:** Monday 2 November 2026  
**Payment batch:** `copperleaf/payments-week-44.csv` (week 44)  
**Inputs read:** `copperleaf/invoices.csv`; `copperleaf/payments-week-44.csv`; `copperleaf/customers.csv`; `copperleaf/policies/credit-and-collections-policy.md`, version 4.0; `step-07-month-end-setup/work/month-end/corrections.csv`  
**Status:** DRAFT for review and signature by the Finance Manager. Nothing has been sent and no customer has been contacted.

## Headline totals

- **Total open:** 36,878.25 across 40 open invoices
- **Total overdue (1 to 90 days):** 17,765.64 (excludes disputed invoices)
- **Disputed (shown on its own line):** 1,084.06

## Totals by age band

| Age band | Amount |
| --- | ---: |
| Not yet due | 18,028.55 |
| 1 to 30 days | 12,441.91 |
| 31 to 60 days | 3,908.97 |
| 61 to 90 days | 1,414.76 |
| Over 90 days | 0.00 |
| **Total overdue (1 to 90 days)** | **17,765.64** |
| Disputed (not in age bands) | 1,084.06 |
| **Total open** | **36,878.25** |

## Disputed invoices

| Invoice | Customer | Due date | Days overdue | Amount open |
| --- | --- | --- | ---: | ---: |
| INV-4199 | Brickyard Bistro | 2026-09-30 | 33 | 1,084.06 |
| **Total disputed** | | | | **1,084.06** |

Reminders stop for a disputed invoice until the dispute is settled (policy §6.2); disputed invoices are excluded from the age bands and overdue total.

## Unallocated payments

| Payment | Payer | Amount unallocated | Reference | Why held |
| --- | --- | ---: | --- | --- |
| PAY-9036 | Station Square Kiosks | 120.00 | INV-4242 | Overpayment against INV-4242: 281.05 applied; excess 120.00 held unallocated (policy §8.1, §8.3). |
| PAY-9037 | Riverside Deli | 495.46 | OCT STATEMENT | Reference 'OCT STATEMENT' is not an invoice number, so held unallocated until a person confirms the invoice (policy §8.1). |
| PAY-9039 | Sunny Side Diner | 792.45 | INV-4215 | Second payment for INV-4215, already settled by PAY-9001; whole payment unallocated (§8.1). |
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 | INV-4122 is already Paid; nothing open to apply it to (§8.1). |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 | Payer not in the customer list and reference not an invoice number (§8.1). |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 | Reference INV-9999 does not exist in the ledger (§8.1). |
| **Total unallocated** | | **2,413.22** | | |

The Credit Controller contacts the customer about unallocated money within 5 working days (policy §8.2). Never apply it by guesswork; any refund is only to the bank account on file with Finance Manager approval (§8.3).

## Five largest customer balances against credit limits

| Customer | Balance | Credit limit | Within / over limit |
| --- | ---: | ---: | --- |
| Harbourline Hotels Group (C001) | 10,211.79 | 25,000.00 | 14,788.21 within limit |
| The Lantern Room (C015) | 6,484.91 | 7,000.00 | 515.09 within limit |
| Westgate College Catering (C019) | 4,699.53 | 15,000.00 | 10,300.47 within limit |
| Maple Court Care Home (C024) | 2,417.84 | 7,000.00 | 4,582.16 within limit |
| Saltmarsh Inn (C007) | 2,157.01 | 10,000.00 | 7,842.99 within limit |

## Accounts meeting the hold rule (policy §4.1)

- **Harbourline Hotels Group (C001)** — balance 10,211.79 against a 25,000.00 limit; invoice more than 60 days overdue: INV-4141 (72 days). Proposed by the Credit Controller; approved by the Finance Manager; the Owner is told the same day because the limit is above 10,000 (§4.3). While on hold, no new orders are delivered on credit (§4.2).

The hold is a proposal awaiting the Finance Manager's approval; it is not yet in force until approved.

## Invoices at the 45-day final-notice stage (policy §5.1)

Invoices at or past 45 days overdue (final notice is signed and sent by the Finance Manager; at 60 days the account is also placed on hold):

| Invoice | Customer | Days overdue | Amount open | Due date | Stage |
| --- | --- | ---: | ---: | --- | --- |
| INV-4141 | Harbourline Hotels Group | 72 | 1,414.76 | 2026-08-22 | 60 days — account placed on hold (§4.1, §5.1) |
| INV-4161 | Harbourline Hotels Group | 58 | 1,115.12 | 2026-09-05 | 45 days — final notice, signed by the Finance Manager (§5.1, §11) |

## Reminder stages due (policy §5.1)

Open non-disputed invoices 7 or more days overdue, with the highest stage reached:

| Invoice | Customer | Days overdue | Amount open | Stage (highest reached on the account) | Who acts |
| --- | --- | ---: | ---: | --- | --- |
| INV-4141 | Harbourline Hotels Group | 72 | 1,414.76 | 60 days — account placed on hold (§4.1, §5.1) | Finance Manager approves the hold (Credit Controller proposes, §4.3); Owner told the same day |
| INV-4161 | Harbourline Hotels Group | 58 | 1,115.12 | 45 days — final notice, signed by the Finance Manager (§5.1, §11) | Finance Manager signs and sends |
| INV-4193 | Harbourline Hotels Group | 38 | 2,583.78 | 35 days — phone call to the customer's accounts contact (§5.1) | Credit Controller |
| INV-4196 | Pocket Espresso Bar | 37 | 210.07 | 35 days — phone call to the customer's accounts contact (§5.1) | Credit Controller |
| INV-4206 | Pocket Espresso Bar | 29 | 129.15 | 21 days — second reminder, with a statement of the account (§5.1) | Credit Controller |
| INV-4207 | Harbourline Hotels Group | 29 | 2,852.39 | 21 days — second reminder, with a statement of the account (§5.1) | Credit Controller |
| INV-4217 | Seven Bridges Hostel | 19 | 341.14 | 7 days — friendly reminder email (§5.1) | Credit Controller |
| INV-4220 | Riverside Deli | 17 | 495.46 | 7 days — friendly reminder email (§5.1) | Credit Controller |
| INV-4221 | Maple Court Care Home | 16 | 1,487.44 | 7 days — friendly reminder email (§5.1) | Credit Controller |
| INV-4224 | Westgate College Catering | 15 | 3,037.99 | 7 days — friendly reminder email (§5.1) | Credit Controller |
| INV-4231 | Westgate College Catering | 9 | 941.00 | 7 days — friendly reminder email (§5.1) | Credit Controller |
| INV-4234 | Fig & Honey Patisserie | 8 | 187.61 | 7 days — friendly reminder email (§5.1) | Credit Controller |

Draft only. A person reads and sends every customer message; no reminder is sent automatically (§5.3). No reminder is sent for a paid, credited or disputed invoice (§5.2).

## Corrections applied from `corrections.csv`

No corrections were applied on this run (the corrections file had no rows).

## Needs a person / review before use

- The Finance Manager reviews and signs this report; the Credit Controller prepares it. Nothing is sent to a customer from this setup.
- Approve or decline the proposed hold(s) listed above (§4.3); if approved and the limit is above 10,000, tell the Owner the same day.
- Final notices at 45 days are signed and sent by the Finance Manager (§5.1, §11); at 60 days the account goes on hold (§4.1).
- The Credit Controller contacts customers about the unallocated payments within 5 working days (§8.2); any refund needs Finance Manager approval and goes only to the bank account on file (§8.3).
- No payment is applied by guesswork; if a source file is missing or a row does not fit the policy, stop and list it here.
