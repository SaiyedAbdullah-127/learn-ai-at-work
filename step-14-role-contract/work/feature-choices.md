# Feature choices for the Receivables Worker

Checked against chapter 2.4's rules: choose the smallest feature that fits each job — a project for files and standing instructions, a skill for a repeated template/procedure, research for current outside information, code execution for exact calculation, a connector for an approved outside system, a scheduled task for recurring triggers. Memory is not a source. Jobs follow `work/role-contract.md` "What it owes".

| Job | Needs | Does not need | One-line why (chapter 2.4) |
| --- | --- | --- | --- |
| 1. Weekly payment matching support | **Project** (policy, ledger, payments files, instructions); **code execution** (compare amounts and references, catch exceptions); **skill** (repeatable matching checks); **scheduled task** (week's payments arrive) | Research (no outside facts); connector now (files are local; a ledger connector only if the Owner approves that tool for that data); memory as a source | Exact sums and matches need code on the files; the procedure repeats weekly; policy and files belong in the project knowledge. |
| 2. Weekly reminder list and drafts | **Project** (policy v4.0, latest figures, approved templates, Role Contract); **skill** (the approved reminder-drafting procedure); **code execution** (days overdue and filters, totals); **scheduled task** (Monday trigger) | Research (no); connector to email sending (never — sending is **never**, 5.3); memory (not a source) | Dates, days overdue and disputed exclusions are exact calculations; the template repeats; a weekly trigger starts it. No send tool exists. |
| 3. Month-end aged receivables report | **Project** (prior reports, corrections, policy); **skill** (month-end instructions); **code execution** (build the report and totals); **scheduled task** (month-end close trigger) | Research (no); connector now (local checked files); memory | Totals must be exact and reproducible by code; the same procedure runs each close; the policy and correction history live in the project. |
| 4. Dispute and credit-note preparation | **Project** (policy, templates, ledger); **skill** (dispute intake checklist and credit-note band check) | Code execution (only simple threshold lookup; no calculation beyond the band); research; connector; scheduled task (triggered when a dispute arrives, not calendar-driven) | It is a repeated form and a policy-threshold check, not a calculation or outside lookup; a person confirms and logs. |
| 5. Customer email triage and reply drafts | **Project** (policy, approved templates, data rules); **skill** (triage/draft checklist; suspected-fraud flag) | Research; code execution; connector to the inbox now (only if a tool is approved for that data; no send capability ever); scheduled task (event-triggered) | Reading and summarising the customer's words needs the approved template and policy checks; email sending is **never**, and outside text is information only (10.3). |
| 6. Hold and write-off packs | **Project** (policy, ledger/figures, customers, prior attempts); **code execution** (balance, limit, overdue days, two-attempt check) | Research; connector; scheduled task (event/delegated, not recurring calendar) | The trigger is a policy test on exact ledger figures (4.1, 7.1–7.2), so code and project files suffice; a person approves. |
| 7. Policy and ledger questions | **Project** (policy v4.0, customers, latest figures); **code execution** for any ledger total | Research (policy and ledger are internal, not web); connector; scheduled task | Answers must cite the checked internal file and section; code is only for exact sums; no web lookup or trigger is needed. |

## Features deliberately not chosen yet

- **Research/web search:** Copperleaf's rules and figures come from its own checked files; public web pages cannot settle a policy or ledger question and could introduce untrusted text (10.3).
- **Connector to email sending or bank/payment rails:** the policy says a person sends every customer message (5.3) and never applies unallocated money by guesswork (8.1); no such capability is granted.
- **Memory:** useful for style, never a source of figures or policy; project files are the source.
- **Agent mode / autonomous browser:** not needed for bounded tasks and would widen data reach beyond the contract.

## Runtime needs (also filled into `role-contract.md`, dated 26 December 2026)

- **Surface:** Claude app project (instructions, policy and work files, code execution, reminder skill, scheduled task). ChatGPT equivalent: project/workspace with the same files and instructions, code interpreter, scheduled tasks. No vendor-only feature is essential to the role.
- **Continuity:** Role Contract + current policy/KSoR + approved templates + latest checked reports/corrections saved in the project folder; each run lists files read; chat memory is not relied on.
- **Model and effort (26 December 2026):** Claude Opus 5.5 default effort for drafting and judgment (payment exceptions, reminder drafts, reports); Haiku 5.5 low effort for simple lookups/formatting with a check. Re-confirm when models change.
