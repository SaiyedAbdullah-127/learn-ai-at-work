# Job: unmatched payment check (event-triggered)

**Trigger:** starts when a new payments file arrives in `work/inbox/` (for example, `work/inbox/payments-2026-11-03.csv`).
**Inputs:** the brief (`work/brief.md`), the KSoR concepts, `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `copperleaf/payments-week-44.csv` (or the new payments file), `step-07-month-end-setup/work/month-end/corrections.csv`, and the case file (`work/case-file.md`) read first.
**What it reads first:** `work/case-file.md` — what is known today, including last week's unallocated payments and the disputed INV-4199.
**What it may do (from the Authority Envelope):** observe (read files), draft (propose matches with evidence, or list as unallocated for Ben). **Never allocate a payment itself** (policy 8.1, 8.2). Never send, never change the ledger.
**What it writes back to the case file:** the proposed matches, the unallocated payments, and any new exceptions.
**Who checks it:** Ben (Credit Controller) checks every proposed match against the ledger before applying. By when: within 5 working days (8.2).
**How a failure shows:** the run must never fail silently. Each run lists every file it read. If the payment cannot be matched, it is listed as unallocated for Ben, not guessed.

## Review contract (at the end of the job sheet)

- **What must be checked:** every payment is either proposed with evidence or held unallocated; no payment is allocated by the worker; the payer is identified (or flagged as unknown).
- **Evidence:** the payment file, the ledger, the case file, the proposed match with its reason and policy section.
- **Success:** every payment accounted for; no allocation by guesswork; unknown payers flagged.
- **What stops it:** a payment with no matching invoice (held unallocated, listed for Ben); a payer not in `customers.csv`; a reference that is not an invoice number.

## Commit note

This job sheet and its checks were committed before the run, with the summary `step-21: job sheets and checks, before the runs`.