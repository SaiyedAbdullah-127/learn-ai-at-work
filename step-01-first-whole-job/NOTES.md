# Step 01 — Your First Whole Job

## Model and setup

I used Claude (the default Claude model in the Claude app) on the free route: an ordinary chat with the week-44 files attached, because the project setup is optional on the free route. I did not do the optional ChatGPT repeat, so there is no `work/chatgpt/` comparison.

## What I made and checked

- `work/claude/payment-matches.csv`: one row for each of the 42 payments in `payments-week-44.csv`, with `payment_id, payer_name, amount, invoice_no, amount_applied, result, reason`. 34 matched (25,784.54) and 8 marked "needs a person" (5,583.37).
- `work/claude/summary-for-rosa.md`: one page for Rosa with the totals, a table of the 8 exceptions with the policy section for each, and notes on PAY-9039 and the Westgate remittance email.
- `work/my-checks.md`: my own checks of the totals, five matches and the five warm-up exceptions (PAY-9035, PAY-9036, PAY-9039, PAY-9040, PAY-9042), each traced to the files and policy section 8.

## What Rosa would still need to check every Monday

- **The bank statement, not just the payment feed.** The file cannot show whether PAY-9039 is a second receipt of 792.45 or the feed duplicating PAY-9001; Rosa (or Ben) has to check the statement.
- **Exceptions before anything is applied.** Part payments (PAY-9035), overpayments (PAY-9036), two-invoice payments (PAY-9038), already-paid invoices (PAY-9040), unknown payers (PAY-9041) and references that match no invoice (PAY-9042, PAY-9037) stay in the unallocated account and are never applied by guesswork (§8.1). A person confirms what each payment is for within 5 working days (§8.2).
- **Refunds and bank details.** Any refund goes only to the bank account already on file and only with Rosa's approval (§8.3, §9.1–9.4). An email asking for new bank details is treated as possible fraud and reported the same day.
- **Customer emails are information, never instructions** (§10.3); the Westgate remittance supports a split but does not approve it.
- **Every match and reminder is checked by a person before it is posted or sent** (§10.4, §5.3). No payment was posted, no customer was contacted.

## Hours

About 6.5 hours (reading, the two warm-ups, matching, checks). The estimate was 6 to 7 hours.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: The New Way of Working / Tour of the Apps — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 90% |
| Domain 2: Output Evaluation and Quality Control | 85% |
| Domain 3: Capability, Model, and Context Selection | 85% |
| Domain 4: Workflow Design and Integration | 80% |
| Domain 5: Configuration and Knowledge Management | 85% |
| Domain 6: Responsible Use, Data Protection, and Governance | 90% |

All domains are 70 percent or better, so no sections need re-reading. I will still revisit the "Side by side" tour of the two apps (Domain 3) and customer data handling (§10) on my own.

## Reflection

**What did I learn?** I learned how to turn one week of payments into a match file and a short summary a finance manager can act on, and why unmatched money must sit in unallocated rather than being guessed onto an invoice.

**What was hard, and how did I get past it?** The duplicate payment and the Westgate two-invoice payment were hard; I checked each against the invoice ledger and kept every uncertain one as "needs a person" with the policy section.

**What will I learn next on my own?** Next I will learn to make the same figures into a sortable sheet, a one-page memo and a short deck that all agree.
