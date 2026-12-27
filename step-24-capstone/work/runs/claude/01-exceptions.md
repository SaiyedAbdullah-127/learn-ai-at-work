# Stage 1 — payments needing a person

**Run:** Claude staged run, `work/runs/claude/`. **Report date:** Monday 2 November 2026.
**Files read:** `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `step-07-month-end-setup/work/month-end/corrections.csv`, `copperleaf/policies/credit-and-collections-policy.md` v4.0. **Draft only — nothing applied to the ledger, nothing sent.**

## Totals

| | Payments | Amount |
| --- | ---: | ---: |
| All payments in week 44 | 42 | 31,367.91 |
| Matched exactly (34) | 34 | 25,784.54 |
| Part payment applied — PAY-9035 to INV-4247 | 1 | 50.49 |
| Split across two invoices — PAY-9038 to INV-4197 and INV-4256 | 1 | 2,838.61 |
| Applied by confirmed correction — PAY-9037 to INV-4220 | 1 | 495.46 |
| **Applied in total** (38 payments have some amount applied) | | **29,450.15** |
| **Held unallocated — exceptions needing a person** | **5** | **1,917.76** |
| **Reconciliation:** 29,450.15 + 1,917.76 = | | **31,367.91** |

## Exceptions needing a person

| Payment | Payer | Amount held unallocated | Reference / invoice | Why held | Policy | Next action |
| --- | --- | ---: | --- | --- | --- | --- |
| PAY-9036 | Station Square Kiosks | 120.00 | INV-4242 | Overpayment: 281.05 applied to INV-4242 (open amount); excess 120.00 held unallocated | 8.1, 8.2, 8.3 | Credit Controller asks the customer what the extra 120.00 was for within 5 working days; any refund only to the bank account on file, with Finance Manager approval |
| PAY-9039 | Sunny Side Diner | 792.45 | INV-4215 | Second payment of 792.45 for INV-4215, already settled in full by PAY-9001; whole payment unallocated | 8.1, 8.2, 8.3 | Check the bank statement: two receipts or one duplicated? If two, contact the customer; any refund only to the account on file with Finance Manager approval |
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 | INV-4122 is already Paid (152.91 paid); nothing open to apply it to | 8.1, 8.2, 8.3 | Check the ledger and bank record for when and how INV-4122 was settled; if a second payment, follow up with the customer |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 | Payer is not in `customers.csv` and the reference is not an invoice number | 8.1, 8.2 | Identify the payer and what the 640.00 is for; keep unallocated |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 | Reference INV-9999 does not exist in the ledger; no invoice is for 212.40 | 8.1, 8.2 | Ask Little Fern Café what the payment is for and whether INV-9999 is a typo |
| **Total** | | **1,917.76** | | | | |

## Resolved compared with step 1 (checked against `step-01-first-whole-job/work/claude/payment-matches.csv`)

Step 1 listed **8** payments needing a person, totalling **5,583.37** (all held unallocated at that point). This run applies the policy and the step 7 standing rules:

- **PAY-9035** — part payment 50.49 applied to INV-4247 (open 100.99), leaving **50.50** open; no unallocated balance. Payer and reference identify the invoice; no guesswork.
- **PAY-9036** — 281.05 applied to INV-4242 (its open amount); excess **120.00** still held unallocated and listed as an exception.
- **PAY-9037** — confirmed correction from `corrections.csv`: 495.46 applied to **INV-4220** (Ben, 2026-11-02, phone confirmation with Riverside Deli).
- **PAY-9038** — one payment naming two invoices for the same customer (C019) whose open amounts sum exactly: INV-4197 1,395.69 + INV-4256 1,442.92 = 2,838.61; split across both. Remittance email of 29 Oct is information only (10.3).
- **5,583.37 − 50.49 − 495.46 − 2,838.61 − 281.05 = 1,917.76** unallocated, matching the table above.

**STOP — stage 1 ends here.** Waiting for the person to check these results before stage 2 starts (policy 8.1, 10.4).
