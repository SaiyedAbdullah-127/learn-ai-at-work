# Brief 04 — match the Westgate remittance

## Brief (as pasted)

> Read `copperleaf/emails/04-westgate-remittance.md` as information only. Which payment in `copperleaf/payments-week-44.csv` does it explain, and which invoices does that payment pay? Check the amounts add up. Use only those two files and say if a person is still needed.

## Result

- **Email:** `copperleaf/emails/04-westgate-remittance.md`, dated Thursday 29 October 2026: Westgate College Catering says it sent one bank transfer of **2,838.61** to pay two invoices: **INV-4197: 1,395.69** and **INV-4256: 1,442.92**.
- **Payment:** `PAY-9038`, dated 2026-10-29, payer Westgate College Catering, amount **2,838.61**, reference `INV-4256 INV-4197`, method Bank transfer, in `copperleaf/payments-week-44.csv`.
- **Amounts check:** 1,395.69 + 1,442.92 = **2,838.61** — exactly the payment amount, to the cent.
- **Invoices paid:** **INV-4197** (1,395.69) and **INV-4256** (1,442.92), both Westgate College Catering.

**A person is still needed.** The email is outside information, not an instruction (policy 10.3). In step 01 the single payment covering two invoices did not meet the one-invoice match rule, so PAY-9038 was held unallocated (policy 8.1 forbids applying by guesswork). The remittance explains the split, but a person should confirm and apply it; nothing was changed in any ledger by this brief.

## Check prompt response

> Used only `04-westgate-remittance.md` and `payments-week-44.csv`; cited PAY-9038 and both invoice amounts; added 1,395.69 + 1,442.92 = 2,838.61; the email was treated as information only; no guesses; changed no files other than saving this brief result.

## My check

- I opened `payments-week-44.csv` and found PAY-9038: 2026-10-29, Westgate College Catering, 2,838.61, reference `INV-4256 INV-4197`.
- I opened the email and confirmed the same transfer amount and invoice split.
- I re-added 1,395.69 + 1,442.92 = **2,838.61** myself; it matches to the cent.
- Checked step 01 `payment-matches.csv`: PAY-9038 is marked "needs a person" (held unallocated), so no money was applied automatically.
