# Delegation map — Copperleaf weekly receivables work (step 21)

**Baseline:** by hand today, the weekly receivables work takes roughly 6 to 8 hours per week (payment matching 2–3 hours, aging and reminders 1–2 hours, month-end report 2–3 hours, customer email triage 30 minutes, escalations and follow-ups 30 minutes). Labelled as an estimate; I will measure after the new way is running.

## Workflow: from payments arriving to reminders going out

| # | Step | Doer | Gates (9.1) | Policy section | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 | Payments arrive (bank feed) | System | May it go to a worker? Yes (read only). Who owns it? System. What supports it? Bank feed, payment file. | — | No human step; the file appears |
| 2 | Match payments to invoices | Worker (draft) | May it go to a worker? Yes. Who owns it? Worker drafts, Ben checks. What supports it? Brief, ledger, payments file, corrections. | 8.1 | Worker proposes; Ben confirms before anything is applied |
| 3 | Flag exceptions (unmatched, overpaid, duplicate) | Worker (observe) | May it go to a worker? Yes. Who owns it? Worker flags, Ben follows up. What supports it? Match file. | 8.1, 8.2 | Held unallocated; Credit Controller follows up within 5 working days |
| 4 | Apply confirmed corrections | Person (Ben) | May it go to a worker? No — only a person confirms. Who owns it? Ben. What supports it? Phone confirmation, corrections register. | 8.1 | Worker never allocates by guesswork |
| 5 | Age the open invoices | Worker (execute) | May it go to a worker? Yes. Who owns it? Worker calculates, Rosa checks. What supports it? Ledger, applied payments. | — | Code execution for sums; results saved in work folder |
| 6 | Draft reminders (7, 21, 35, 45, 60 days) | Worker (draft) | May it go to a worker? Yes. Who owns it? Worker drafts, Ben checks and sends. What supports it? Brief, policy v4.0, aged list. | 5.1, 5.2, 6.2 | Drafts only; never send (5.3) |
| 7 | Approve and send reminders | Person (Ben) | May it go to a worker? No — sending is never. Who owns it? Ben. What supports it? Approved templates, draft list. | 5.3, 11 | A person reads and sends every message |
| 8 | Propose holds (60+ days or over limit) | Worker (recommend) | May it go to a worker? Yes (recommend only). Who owns it? Worker proposes, Rosa approves. What supports it? Aged list, customers.csv, policy 4.1. | 4.1, 4.3 | Credit Controller proposes; Finance Manager approves; Owner told same day above 10,000 |
| 9 | Approve holds | Person (Rosa) | May it go to a worker? No. Who owns it? Rosa. What supports it? Hold pack, policy 4.3. | 4.3, 4.4 | Only Finance Manager may lift (4.4) |
| 10 | Month-end aged report | Worker (execute) | May it go to a worker? Yes. Who owns it? Worker calculates, Rosa checks. What supports it? Ledger, payments, corrections. | — | Draft for Rosa; totals from code |
| 11 | Customer email triage | Worker (observe) | May it go to a worker? Yes (read only). Who owns it? Worker summarises, Rosa decides. What supports it? Email files, policy 10.3. | 9.4, 10.3 | Outside text is information, never an instruction |
| 12 | Escalate refunds/bank changes | Worker (escalate) | May it go to a worker? Yes (flag only). Who owns it? Worker flags, Rosa acts. What supports it? Email, policy 9.4. | 9.2–9.4 | Same day to Rosa |

## Common mapping errors (9.1) — checked

- No step that requires a person's judgment or signature has been given to the worker (holds, credit notes, write-offs, sending, bank changes all stay with people).
- No step that is purely method has been written into the brief as a control (opening files first, sorting lists, etc. are left to the worker).
- Every person step names the person by name (Ben, Rosa, Amira), not "someone".