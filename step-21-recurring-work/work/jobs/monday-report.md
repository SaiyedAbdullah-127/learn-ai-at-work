# Job: Monday aged-debt report (scheduled)

**Trigger:** every Monday at 07:00 (or the first working day after the report date).
**Inputs:** the brief (`work/brief.md` from step 17), the KSoR concepts (policy v4.0), `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `step-07-month-end-setup/work/month-end/corrections.csv`, and the case file (`work/case-file.md`) read first.
**What it reads first:** `work/case-file.md` — what is known today, including last week's unallocated payments, Riverside's confirmed payment and the disputed INV-4199.
**What it may do (from the Authority Envelope):** observe (read files), execute (calculate age bands and totals, save in work folder), draft (produce the aged-debt report and reminder list). Never send, never approve a hold, never change the ledger.
**What it writes back to the case file:** the new unallocated payments, any new disputed invoices, any hold proposals, and the report date of this run.
**Who checks it:** Ben (Credit Controller) checks the reminder list and payment exceptions against the ledger before anything is sent; Rosa (Finance Manager) checks the aged-debt report. By when: before any customer message is sent (5.3).
**How a failure shows:** the run must never fail silently. Each run lists every file it read and their dates at the top of its output. If the input file is missing or stale, the run stops with a clear message. If a report does not arrive by 09:00 on Monday, Ben notices and checks.

## Review contract (at the end of the job sheet)

- **What must be checked:** the aged-debt totals match the source files to the cent; every open invoice appears once; the reminder stages are right; no disputed, paid or credited invoice is reminded.
- **Evidence:** the report file, the record of files read, the totals.
- **Success:** totals match to the cent; count reconciles; no excluded invoice reminded.
- **What stops it:** missing input file; stale data; any conflict between sources.

## Commit note

This job sheet and its checks were committed before the run, with the summary `step-21: job sheets and checks, before the runs`.