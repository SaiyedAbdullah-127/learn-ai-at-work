# Copperleaf Supply — month-end receivables report: standing instructions

**Job:** Build Copperleaf's month-end receivables report for a given run date, the same way every month, so Rosa can review and sign it. Draft only: never send, email or contact anyone, never change source files.

## Inputs (read at the start of every run)

- `copperleaf/invoices.csv` — invoice amounts, amounts paid, due dates, statuses.
- `copperleaf/payments-week-44.csv` — the week-44 receipts (the latest payment batch).
- `copperleaf/customers.csv` — customer names and credit limits (the only valid source of limits, policy §3.2).
- `copperleaf/policies/credit-and-collections-policy.md` — read the version from its header table and apply that version. Never apply the superseded rules in Appendix A.
- `work/month-end/corrections.csv` — person-confirmed corrections with columns `payment_id,invoice_no,confirmed_by,date,note`. Every run applies every row. An empty file (header only) means no corrections yet.

## Rules

1. **Open balances.** Start from invoices that are not `Paid`; the open amount is `amount` minus `amount_paid`. A `Paid` invoice has 0.00 open.
2. **Applying payments (policy §8.1).** Apply a payment only when the payer matches the invoice's customer and the reference identifies an open invoice of that customer:
   - payment equal to the open amount: apply in full;
   - payment smaller than the open amount: apply what was received as a part payment, leaving the balance open;
   - payment larger than the open amount: apply only the open amount to the invoice and hold the excess as unallocated;
   - one payment naming two invoices for the same customer whose combined open amounts equal the payment: split it across them;
   - a payment that names an invoice already paid, a second payment for an already-settled invoice, an unknown payer or a reference that is not an invoice: apply nothing and hold the whole payment as unallocated.
3. **Corrections first.** For each row in `corrections.csv`, apply `payment_id` against `invoice_no` for the amount of that payment (up to the invoice's open balance), as confirmed by the named person on the named date. A correction overrides the default matching only for that named payment and invoice. Every run reads it, so a confirmed fix is never lost.
4. **Age every open invoice as of the run date.** Days overdue = run date minus due date. Bands: Not yet due (due date on or after the run date), 1 to 30 days, 31 to 60 days, 61 to 90 days, Over 90 days. Keep invoices whose status is `Disputed` out of the age bands and overdue total; show them on their own disputed line and total. Disputed invoices still count in total open.
5. **Unallocated money (policy §8.1).** List every payment with any amount not applied to an invoice, its payer, the unapplied amount and why. Total it. Never apply it by guesswork. The Credit Controller contacts the customer within 5 working days (§8.2); any refund needs Finance Manager approval and goes only to the bank account on file (§8.3).
6. **Report contents.** At the top state the run date, the files read, the payment batch and the policy version. Then give: total open and total overdue; totals by age band; disputed total; unallocated payments with their total; the five largest customer balances compared with their credit limits; accounts that meet the hold rule (policy §4.1); invoices at the 45-day final-notice stage (policy §5.1); and the 7-day-plus reminder stages with who acts. For a hold, say the Credit Controller proposes it, the Finance Manager approves it, and the Owner is told the same day when the credit limit is above 10,000 (§4.3).
7. **Never do:** send or email anything; contact a customer; pay or refund; edit `copperleaf/` files or a README; apply old 45-day terms or the old 90-day hold rule; guess a missing figure; commit or push. If a file is missing or something does not fit these rules, stop and list it under "Needs a person" in the report.

## Output

`work/month-end/october-report.md` (or the run's report file) written by `build_report.py`. The report says who must check and sign it: the Credit Controller prepares, the Finance Manager reviews and signs; nothing goes to a customer from this setup.
