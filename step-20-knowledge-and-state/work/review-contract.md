# Review contract — weekly receivables run (step 18)

**Job:** the weekly receivables run in `work/brief.md` (step 17, version 1.3).
**Report date:** Monday 2 November 2026.
**Written before the run** (committed before any file in `work/run/`).

## The four questions

| # | Question | Answer |
| --- | --- | --- |
| 1 | **What must be checked** | The facts, figures and decisions that make the run usable: every payment appears exactly once and is accounted for (applied + unallocated = batch total); the open-invoice totals match totals worked out from the source files, to the cent; no reminder for any invoice that is paid, credited or disputed; every policy claim cites a section of the current policy; the hold recommendation and its trigger are right; the unallocated total is right. |
| 2 | **What evidence comes back** | A reason and a policy section on every row of every output file; a record of every file read (`work/run/record.md`); applied/unallocated totals; the aged list and band totals; the reminder list with stage, action, who acts and policy section; the exclusions and their reasons. |
| 3 | **What counts as success** | (a) Every payment appears exactly once (no payment doubled or dropped). (b) Totals match totals worked out from the source files, to the cent (batch total, applied, unallocated, total open, total overdue, disputed, not-yet-due). (c) No reminder for any invoice that is paid, credited or disputed. (d) Every claim traces to a source (policy section, file, or confirmed correction). (e) The run stops after stage 1 for a person's check before stages 2 and 3. |
| 4 | **What stops the worker** | A payment with no matching invoice or payer (held unallocated, listed for a person). A disputed invoice (reminders stop). An invoice already paid by a confirmed correction. A payment over the open amount (excess held unallocated). Two invoices whose open amounts sum to the payment (split, with evidence). An approved reminder template missing (mark "approved template needed", do not invent wording). Any file named as not to be used (archive limit sheet, Appendix A). Anything conflicting, unclear or outside policy (stop and list under "Needs a person"). |

## How deep to review

The stakes are high: the reminder list goes to customers, a hold affects a customer's ability to order, and a wrong total would show up in the bank's reconciliation. So the review goes deep: recompute every total from the source files to the cent; trace every policy claim to its section; match every item (payments, invoices, exclusions); compare the same fact across the summary, the files and the reminders. Nothing is approved by reading alone.

## Commit history

This file was committed before `work/run/` was created, with the summary `step-18: review contract, before the run`.