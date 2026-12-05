# Payment Investigation Notes: Week 44

Payments investigated: PAY-9035, PAY-9036, PAY-9039, PAY-9040, PAY-9042.
Sources: payments-week-44.csv, invoices.csv, customers.csv, and the credit and collections policy (sections 8.1 to 8.3).

## PAY-9035: part payment

**What was unusual:** The payment is less than the invoice.

**Evidence:**
- Payment: PAY-9035, Bluebell Tea House, 27 Oct, 50.49, reference INV-4247.
- Invoice: INV-4247, customer C016 (Bluebell Tea House), amount 100.99, paid 0.00, status Open, due 4 Nov.
- The payer matches the invoice's customer.

**Match?** Payer and reference both fit, so it can reasonably be matched to INV-4247 as a part payment, leaving 50.50 open. The files do not show whether the customer meant to pay in part. 50.49 is not exactly half of 100.99 (50.49 + 50.49 = 100.98).

**Finance manager should check:** Whether Bluebell Tea House intended a part payment or made a short-payment error, and whether the remaining 50.50 is expected.

## PAY-9036: overpayment

**What was unusual:** The payment is more than the invoice.

**Evidence:**
- Payment: PAY-9036, Station Square Kiosks, 28 Oct, 401.05, reference INV-4242.
- Invoice: INV-4242, customer C018 (Station Square Kiosks), amount 281.05, paid 0.00, status Open.
- The payer matches. The difference is exactly 120.00.
- No other open invoice for this customer is 120.00 (they are 511.09, 270.69, 474.49 and 522.36).

**Match?** Do not apply the full 401.05 to INV-4242. Policy 8.1 says a payment larger than the invoice goes to the unallocated payments account and is never applied by guesswork. At most 281.05 could be matched to the invoice, and the extra 120.00 would sit unallocated. The data does not show what the extra was meant for.

**Finance manager should check:**
- What the customer intended with the extra 120.00 (policy 8.2: the Credit Controller contacts them within 5 working days).
- That any refund goes only to the bank account already on file, with Finance Manager approval (policy 8.3).

## PAY-9039: apparent duplicate

**What was unusual:** It repeats an earlier payment.

**Evidence:**
- PAY-9001: Sunny Side Diner, 27 Oct, 792.45, reference INV-4215.
- PAY-9039: Sunny Side Diner, 30 Oct, 792.45, reference INV-4215.
- Invoice: INV-4215, customer C022 (Sunny Side Diner), amount 792.45, paid 0.00, status Open.
- The two payments have different IDs and dates but the same payer, amount and reference.

**Match?** Only one of the two can settle INV-4215. If PAY-9001 is applied, nothing is left open, so PAY-9039 should not be matched to it and belongs in unallocated payments (policy 8.1). The file alone cannot show whether the customer paid twice or the bank feed repeated one receipt.

**Finance manager should check:** Whether the bank statement shows two separate receipts of 792.45. If it does, contact the customer (8.2) and refund only to the bank account on file, with approval (8.3). If it does not, the bank feed duplicated it.

## PAY-9040: invoice already marked Paid

**What was unusual:** The invoice it points to already shows as paid.

**Evidence:**
- Payment: PAY-9040, Quarry Lane Café, 26 Oct, 152.91, reference INV-4122.
- Invoice: INV-4122, customer C014 (Quarry Lane Café), amount 152.91, paid 152.91, status Paid, due 13 Aug.
- The payer matches, and the amount equals the invoice, but nothing is open to apply it to.

**Match?** Do not match it, because INV-4122 has 0.00 open. Two explanations are possible and the data cannot tell them apart: INV-4122 was settled earlier and PAY-9040 is a second payment, or the invoice file was updated after this payment arrived. The invoice file has no payment ID or date. The other week-44 payments checked (PAY-9001 to PAY-9006) still show 0.00 paid, which fits the first explanation, but this is an observation, not proof.

**Finance manager should check:** The ledger or bank record for INV-4122: when and by which payment it was settled. If PAY-9040 is a second payment, treat it as unallocated (8.1) and follow up with the customer.

## PAY-9042: reference matches no invoice

**What was unusual:** The payment reference does not exist.

**Evidence:**
- Payment: PAY-9042, Little Fern Café, 29 Oct, 212.40, reference INV-9999.
- No invoice INV-9999 exists in invoices.csv (the highest invoice number is INV-4286).
- No invoice in the file is for 212.40.
- Little Fern Café's open invoices are INV-4228 (156.56) and INV-4271 (431.80). PAY-9032 (156.56, 27 Oct) already refers to INV-4228. Neither open invoice matches 212.40.

**Match?** Do not match it. The payer is a known customer, but there is no invoice or amount to tie the payment to, so applying it would be guesswork (policy 8.1).

**Finance manager should check:**
- Record it as unallocated and have the Credit Controller ask Little Fern Café what it is for (8.2).
- Ask whether INV-9999 is a typo for another invoice number. The data does not show which one.
