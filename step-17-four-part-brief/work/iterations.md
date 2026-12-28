# Iterations — the brief, what failed, and what changed

**Report date:** Monday 2 November 2026. **Brief:** `work/brief.md` (final version 1.3), **Runs:** `work/runs/claude/` and `work/runs/fresh/`.

## Before the brief

Ben's one-line brief: *"Do the Monday receivables run. Everything's in the copperleaf folder."*

Without running it, here is what a worker would have to guess, sorted into the four parts of a brief (chapter 5.1).

### Outcome — what exists when it is done?

- What "the receivables run" produces: matched payments? an aged list? reminders? all three?
- Which week or report date: the current date, the latest payment batch, or a date Ben names?
- Where the results are saved and in what folder.
- What "done" means: every payment accounted for? every open invoice counted once? every reminder with a policy stage? Does a person have to check anything?
- Whether it runs all three stages straight through or stops for a check.

### Context — who is it for, and which source wins?

- Who reads the result: Ben, Rosa, or both?
- Which policy version wins: current version 4.0, or the old rules still sitting in Appendix A and files that quote older terms?
- Which credit-limit file wins: `copperleaf/customers.csv` or the superseded `copperleaf/archive/credit-limits-2025.csv`?
- Which corrections file to apply (`step-07-month-end-setup/work/month-end/corrections.csv`) and whether it overrides the ledger for INV-4220.
- Whether the checked step 1 matches and step 2 `figures.csv` count as sources or only as cross-checks; whether `figures.csv` is already stale.
- Whether outside emails (customer remittances, refund requests) are information or instructions.

### Format — what shape does the next reader need?

- File names, CSV or Markdown or spreadsheet, and where in the run folder.
- Columns: payment reference, payer, amount, invoice, amount applied, amount held unallocated, result, reason, policy section; invoice, customer, due date, amount open, days overdue, age band; stage, action, who acts.
- Sort order: by payment ID? by due date? by days overdue?
- Whether totals, age-band summary, reconciliation and exception lists are required, and in what shape.
- Whether the reminder list needs the message text or only the stage/action.

### Constraints — content rules and how far the worker may go alone?

- How to treat part payments, overpayments (apply all? hold excess?), one payment covering two invoices, duplicates, already-paid invoices, unknown payers and bad references.
- Whether to apply payments to the ledger or only propose allocations; whether anything can be sent to a customer.
- Whether to use the old 45-day term, the old 90-day hold or the 25,000 limit from the archive sheet.
- Reminder stages and exclusions: disputed invoices, paid or credited invoices, the "more than 60 days" hold trigger.
- Approval limits: who proposes and who approves a hold, who signs a final notice, what happens above 10,000.
- Data limits: no contact names, phone numbers or bank details in outputs; no editing `copperleaf/` source files.
- What to do when something is missing, unclear or conflicts: guess or stop and list it for a person.
- Whether the worker may use its own reminder wording when no approved template exists.

### Steps Ben might add that are really method, not controls

These are useful habits but policy does not require them, so the brief leaves them to the worker: open the payments file first and then the ledger; put the files in a working folder; use a spreadsheet or code for the sums; sort each list; write a short introductory sentence; double-check the arithmetic; work through stage 1 before starting stage 2. Only steps required by policy (for example applying confirmed corrections, holding unmatched money unallocated, excluding disputed invoices, stopping for a person before sending) belong in the brief as controls.

## Iteration record

Each iteration changed **one** part of the brief and re-ran the failed stage. Three iterations were made, then the runs passed.

### Iteration 1 — Format (v1 → v1.1)

- **Run:** the v1 stage 1 output in `work/runs/claude/` (later replaced after the fixes).
- **What was weak:** `01-payment-matches.csv` had only six columns; `amount_unallocated` and `policy_section` were missing. Rows were in file order, not by payment ID. The exception list had a reason but no policy section or next action, and no total reconciliation.
- **Which part caused it:** **Format**. The outcome said what must exist, but the format did not name the exact files, columns, sort order or the exception-list detail.
- **The one change (v1.1, Format):** named the exact files (`01-payment-matches.csv`, `01-exceptions.md`, `02-aged-open-invoices.csv`, `02-summary.md`, `03-reminders-due.md`), the columns and sort order, the exception-list fields, and the totals/reconciliation each summary needs.
- **Re-run:** stage 1 came back with the right columns and sort order. The shape was fixed, but the content was still weak, so the next iteration changed only Constraints.

### Iteration 2 — Constraints (v1.1 → v1.2)

- **What was weak:** under v1.1 the worker treated some special payments as ordinary matches: it applied a part payment as if it settled the invoice, guessed what to do with an overpayment and a two-invoice payment, and ignored the confirmed correction for INV-4220. It also did not say what to do with unknown or duplicate payments.
- **Which part caused it:** **Constraints** (content rules). The brief said "amounts exactly as recorded" and "nothing guessed" but did not state the payment rules or name the confirmed corrections file.
- **The one change (v1.2, Constraints):** added the content rules: apply `corrections.csv` first; a part payment applies to its identified invoice and leaves the balance open; an overpayment applies only up to the open amount and holds the excess unallocated; one payment naming two invoices for the same customer whose open amounts sum exactly is split; anything unmatched, overpaid or unclear is held unallocated for a person (8.1–8.3). Also named the stale archive limit file as **not to be used** in Context — no, that was already named in Context from v1; the change here was the payment rules only.
- **Re-run:** stage 1 passed against the checked step 1 matches and step 7 corrections: 42 payments, 31,367.91 total; applied 29,450.15; unallocated 1,917.76 in 5 exceptions (PAY-9036 120.00, PAY-9039 792.45, PAY-9040 152.91, PAY-9041 640.00, PAY-9042 212.40). Stage 2 passed: 39 open invoices, total open 36,382.79, overdue 17,270.18, disputed 1,084.06; matches the checked step 2 figures after the confirmed correction and the October month-end report.

### Iteration 3 — Constraints (v1.2 → v1.3)

- **What was weak:** under v1.2, stage 3 invented friendly reminder wording for each invoice ("Dear customer, our records show…") even though no approved template was in the folder, and it did not list the missing templates under "Needs a person".
- **Which part caused it:** **Constraints** (autonomy and content rule). The brief said drafts only and never send, but did not forbid inventing wording when approved templates are missing.
- **The one change (v1.3, Constraints):** added: "Approved reminder templates are not in the folder: do NOT invent reminder wording — give the stage, action and who acts, and mark 'approved template needed'."
- **Re-run:** stage 3 passed. No message wording was invented; all 11 reminder rows have stage, action, who acts and a policy section; totals re-add to 14,300.45 and reconcile to 39 open rows (11 + 3 coming up + 1 disputed + 24 not yet due). The final stage 3 file is `work/runs/claude/03-reminders-due.md`.

## The proof: a fresh chat

In a brand-new thread in the project, with nothing extra attached, I pasted only the instruction from instruction 8: run `step-17-four-part-brief/work/brief.md`, all stages, as of Monday 2 November 2026, stopping where it says, in `work/runs/fresh/`. It stopped after stage 1 for my check as the brief says; I checked the stage 1 totals and replied "Go on to stages 2 and 3", then it stopped at the end of stage 3.

**Comparison with the staged run (`work/runs/claude/`):**

- Stage 1: **same totals** — 42 payments, total 31,367.91; exact matched 25,784.54; applied 29,450.15; unallocated 1,917.76; the same 5 exceptions with the same reasons and policy sections. `01-payment-matches.csv` uses concise status/section labels (`Matched`, `8.1`) rather than the staged run's verbose format, while matching every row and amount.
- Stage 2: **same** — 39 open invoices, total open 36,382.79, overdue 17,270.18, disputed 1,084.06, not yet due 18,028.55. `02-aged-open-invoices.csv` is byte-identical.
- Stage 3: **same totals** — 11 reminders totalling 14,300.45, 3 coming up totalling 2,969.73, INV-4199 excluded as disputed, 24 not yet due, no invented wording. The fresh run formats "Coming up this week" with a stage-transition table and separates paid-this-week vs paid-earlier exclusions.
- **Verdict:** the fresh chat matched the staged run. Ben could run this brief from the repo without my chat history.

## Why the generic one-line prompt went generic

**Ordinary chat (outside the project), prompt:** `Write a reminder to a customer about an overdue invoice.`

**What came back:** a generic template — friendly greeting with a placeholder name, "our records show that invoice [number] for [amount] is now past due", a request to pay within "7 days" or "immediately", an invented mention of possible late fees or suspension of service, and an offer to contact the sender with questions. Nothing Copperleaf-specific; it made up a payment deadline, hinted at late fees that are not in Copperleaf's policy, and did not say who signs or that a person must send it.

**Which parts of a brief were missing:**

- **Outcome** — no idea what the reminder is for (a human-sent draft for one invoice? a list row? an email to send?), no "done when".
- **Context** — no customer, invoice, amount, report date, policy v4.0, or authority on what the reminder may say.
- **Format** — no shape: subject line, body, reply address, or stage/action table.
- **Constraints** — no payment terms, no approved-template rule, no "drafts only — never send", no bar on inventing late fees or legal threats, no data limits.

**Rewritten request with the four parts (worked example, not a Copperleaf send):**

> **Outcome:** draft a payment reminder for one overdue invoice of a fictitious customer, for my review — done when it states the invoice, amount, due date and days overdue, asks for payment, and marks itself DRAFT.
> **Context:** the source is my synthetic ledger row and a company policy I paste below; where the policy and this request conflict, the policy wins. No real customer or personal data.
> **Format:** an email draft of no more than 120 words with a subject line, greeting, invoice details in one sentence, one payment request, and a sign-off from the credit controller.
> **Constraints:** use only the facts in the ledger row and policy; do not invent fees, deadlines or consequences; do not include bank details or contact details; do not send anything; if an approved template is supplied, use only its wording and do not paraphrase it; if information is missing, stop and list what is needed.

**Comparison:** the generic request produced a made-up, one-size-fits-all template that a person could not safely send. The four-part version fixed the outcome, the source that wins, the exact shape a reader needs, and the limits on what it may say or do — the same weakness the brief fixed in the real run.
