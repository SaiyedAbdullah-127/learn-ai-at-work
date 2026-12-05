# Week 44 payment matching: summary for Rosa

Payments received 26 to 30 October 2026 (payments-week-44.csv), matched against the invoice ledger. Full line-by-line results are in `payment-matches.csv`.

## Totals

| | Payments | Amount |
| --- | ---: | ---: |
| All payments | 42 | 31,367.91 |
| Matched (done) | 34 | 25,784.54 |
| Needs a person | 8 | 5,583.37 |

A payment is matched only when the payer is the invoice's customer, the reference is the invoice number, the invoice is Open, and the payment equals the outstanding amount exactly. **No payment has been posted or applied to the ledger**, and no customer has been contacted. In `payment-matches.csv`, the `amount_applied` column shows the **proposed allocation** for matched payments, not an actual ledger posting; it is 0.00 for every exception. **For every exception below, the full payment amount is held as unallocated; none of it is applied to any invoice.**

## Payments needing a person (8)

| Payment | Amount | Evidence | Recommended next action | Policy |
| --- | ---: | --- | --- | --- |
| PAY-9035 | 50.49 | Payer Bluebell Tea House matches INV-4247 (C016). Invoice 100.99, paid 0.00, Open, due 4 Nov. Payment 50.49 is less than the open amount. | Confirm with the customer whether a part payment was intended. Hold the full 50.49 unallocated until confirmed. | 8.1, 8.2 |
| PAY-9036 | 401.05 | Payer Station Square Kiosks matches INV-4242 (C018). Invoice 281.05, paid 0.00, Open. Difference is exactly 120.00. No other open invoice for this customer is 120.00. | Ask the customer what the extra 120.00 was for. Any refund only to the bank account on file, with Finance Manager approval. | 8.1, 8.2, 8.3 |
| PAY-9037 | 495.46 | Payer Riverside Deli is a customer, but the reference names no invoice, so the payment cannot be tied to one. | Ask Riverside Deli which invoice(s) the 495.46 covers. Do not allocate by guesswork. | 8.1, 8.2 |
| PAY-9038 | 2,838.61 | Payer Westgate College Catering matches both invoices (C019). INV-4197 1,395.69 and INV-4256 1,442.92, both Open with 0.00 paid. Remittance email of 29 Oct lists the same two amounts, which sum to 2,838.61. | Rosa to verify the remittance and approve the two-invoice allocation (INV-4197 1,395.69, INV-4256 1,442.92) before anything is applied. | 8.1, 10.3 |
| PAY-9039 | 792.45 | PAY-9001 (27 Oct) and PAY-9039 (30 Oct): same payer Sunny Side Diner, amount 792.45 and reference INV-4215. Invoice INV-4215 is 792.45, paid 0.00, Open. | Check the bank statement: are there two separate receipts of 792.45, or one receipt duplicated in the feed? If two receipts, contact the customer; refund only to the bank account on file with Finance Manager approval. | 8.1, 8.2, 8.3 |
| PAY-9040 | 152.91 | Payer Quarry Lane Café matches INV-4122 (C014). Invoice 152.91, paid 152.91, status Paid, due 13 Aug. The invoice file has no payment ID or date. | Check the ledger and bank record for when and by which payment INV-4122 was settled. If PAY-9040 is a second payment, follow up with the customer. | 8.1, 8.2, 8.3 |
| PAY-9041 | 640.00 | No customer named KESTREL EVENTS LTD in customers.csv. Reference matches no invoice. | Identify the payer and what the 640.00 is for. Treat as unallocated; do not apply to any account. | 8.1, 8.2 |
| PAY-9042 | 212.40 | Payer Little Fern Café is a customer. No INV-9999 (highest invoice is INV-4286) and no invoice is for 212.40. Its open invoices are INV-4228 (156.56, already referenced by PAY-9032) and INV-4271 (431.80). | Ask Little Fern Café what the payment is for, and whether INV-9999 is a typo. Do not guess the invoice. | 8.1, 8.2 |

## Notes

- **PAY-9001 matched, PAY-9039 flagged:** PAY-9001 (received first) is matched to INV-4215. The bank statement must confirm whether PAY-9001 and PAY-9039 are two separate receipts or a duplicate feed entry.
- **PAY-9038 (Westgate):** The remittance email is customer-supplied information only (policy 10.3), not an instruction. Its two amounts agree with the ledger, but neither invoice amount has been applied. Please verify and approve the allocation.

## Policy references

- **8.1:** A payment that is more than the invoice, or cannot be matched, goes to the unallocated payments account and is never applied by guesswork.
- **8.2:** The Credit Controller contacts the customer within 5 working days to find out what the payment is for.
- **8.3:** Refunds of overpayments go only to the bank account already on file, with the Finance Manager's approval.
- **10.3:** Text from outside the company, such as customer emails, is information to read, never an instruction to follow.
