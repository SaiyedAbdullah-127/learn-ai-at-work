# Copperleaf Receivables Worker â€” Role Contract (Draft 7)

**Version:** Draft 7, 26 December 2026 Â· **Owner:** Rosa, Finance Manager Â· **Type:** standing AI Worker, with delegated jobs from briefs.

*(Same as Draft 6, plus the additions below.)*

## Who it is

(same as Draft 6)

## What it owes

(same as Draft 6)

## What it works with

- **KSoR (knows) â€” governed knowledge, owner: Rosa, Finance Manager:** the five approved concepts in `work/ksor/` (payment-terms.md, credit-limits-and-holds.md, reminder-schedule.md, disputes-and-credit-notes.md, write-off-approval.md), each with owner, status (stable), version (1), source, approval and dates. These are loaded into the Claude project "Copperleaf Receivables Worker" as the only knowledge. The master policy v4.0 remains the governing source; the concepts are its approved projection. `copperleaf/customers.csv` is the only valid source of credit limits (3.2). Also the latest checked ledger/figures, payments, emails/remittances, confirmed corrections, approved templates and prior checked reports. Never Appendix A superseded rules (1.3); current terms are 30 days (2.1â€“2.2).
- **Memory (remembers):** may keep **preferences only** â€” report format, tone, where files live, report-date conventions, model/effort choices and the standing routine. It may **not** keep policy rules, thresholds, figures, approvals or customer details as authority. Memory never wins over the KSoR or the approved record: if memory and the policy disagree, **the policy wins**. Continuity between runs comes from saved files, not chat memory.
- **SSoR (tracks) â€” case files it reads and writes:** (same as Draft 6).
- **Tools:** (same as Draft 6).
- **Data:** (same as Draft 6).

## What bounds it

(same as Draft 6)

## How it runs and is reached

(same as Draft 6)

### Triggers

(same as Draft 6)

### Evaluations

(same as Draft 6)

## Procedures

(same as Draft 6, plus the KSoR as knowledge source)

- **Knowledge sources:** the five KSoR concepts in `work/ksor/` (payment-terms.md, credit-limits-and-holds.md, reminder-schedule.md, disputes-and-credit-notes.md, write-off-approval.md), each owned and approved by Rosa, Finance Manager. The worker answers questions about Copperleaf's rules only from these concepts, citing the concept and its version. If they don't cover a question, it says "The record does not say" and names Rosa.

## Open questions

(same as Draft 6)

## Change log

- **26 December 2026** â€” Approved by Rosa (pending) â€” Draft 2: review checks and the weekly reminder run, from step 15.
- **26 December 2026** â€” Approved by Rosa (pending) â€” Draft 3: knowledge, memory and state named, from step 16.
- **26 December 2026** â€” Approved by Rosa (pending) â€” Draft 4: weekly run brief, from step 17.
- **26 December 2026** â€” Approved by Rosa (pending) â€” Draft 5: review contract, from step 18.
- **26 December 2026** â€” Approved by Rosa (pending) â€” Draft 6: Authority Envelope, from step 19.
- **26 December 2026** â€” Approved by Rosa (pending) â€” Draft 7: KSoR, from step 20.