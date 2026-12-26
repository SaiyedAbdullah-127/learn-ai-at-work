# The move test — if the Receivables Worker moved to the other vendor tomorrow

**Question:** if Copperleaf moved the Receivables Worker from Claude to ChatGPT tomorrow, what would it **keep** (because it owns it), what would it **lose**, and what would it have to **set up again**? Checked against chapter 4.6 and chapter 4.10.

## What Copperleaf keeps — every "keep" checked as a file in the repo

| Kept asset | File in the repo (verified) | Why Copperleaf keeps it |
| --- | --- | --- |
| Credit and Collections Policy v4.0 | `copperleaf/policies/credit-and-collections-policy.md` | Copperleaf's rule source; owned by Rosa, approved by Amira. |
| Customer list and limits | `copperleaf/customers.csv` | The only valid source of credit limits (3.2); 30 customers, limits total 198,500. |
| Ledger and payments inputs | `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/emails/` | Copperleaf's own records. |
| Checked figures snapshot | `step-02-three-deliverables/work/claude/figures.csv` | Saved output with report date 2 Nov 2026, 40 open rows. |
| Confirmed corrections register (start of a case file) | `step-07-month-end-setup/work/month-end/corrections.csv` | PAY-9037 pays INV-4220, confirmed by Ben 2026-11-02 — the state of that case. |
| Month-end instructions, skill and script | `step-07-month-end-setup/work/month-end/instructions.md`, `.../skill/copperleaf-month-end/SKILL.md`, `.../build_report.py` | Re-runnable procedure and code that produce the report from the files. |
| Reminder-drafting skill | `step-06-shared-worker/work/skills/copperleaf-reminder-drafting/SKILL.md` | Approved reminder procedure (skill approval recorded in `step-06-shared-worker/work/skill-approval.md`). |
| Role Contract Draft 3 | `step-16-architecture/work/role-contract.md` | The portable definition of the role, limits, owner, knowledge, memory and state. |
| Policy summary and check | `step-10-markdown/work/credit-policy-summary.md`, `work/policy-check.md` | Derived reference copy, checked against v4.0. |
| Run records and drafts (case history) | `step-15-operating-rhythm/work/rhythm-run/reminder-list.md`, `record.md`; `step-15-operating-rhythm/work/final-10.md`; `step-01-first-whole-job/work/claude/payment-matches.csv`; `step-05-overnight-client-job/work/statement-pack/` | Saved evidence of runs, checks, exceptions and decisions. |
| Review contract and first-10 plan | `step-15-operating-rhythm/work/first-10.md` | Agreed checks and limits that made the reminder run good. |
| Notes and reasoning trail | each step's `NOTES.md` | Learned lessons and decisions (e.g. step 13: files survived a fresh chat, the chat did not). |
| Git history and tags | the fork `SaiyedAbdullah-127/learn-ai-at-work`, commits `step-NN: …`, tags `step-NN-done` | The versioned, human-approved record of what was kept. |

**Not kept because it does not exist yet:** approved reminder templates (flagged missing in step 15) — Copperleaf would have to bring its own; a full case-file system (SSoR) for disputes, holds and approvals (only partial today); any DSoR connection (none exists).

## What Copperleaf loses

1. **The conversation history in Claude threads** — all prior chats in this project. (Step 13 proved a fresh chat recalls nothing; the saved files are what survive.)
2. **Claude project memory** — any preferences or facts stored in the app's memory setting. Not a source of rules, but convenient continuity; it does not transfer.
3. **The Claude project setup itself** — project instructions, project knowledge upload/indexing, and any connected project files. These would have to be rebuilt on the other vendor.
4. **Vendor-side scheduled tasks** — any Monday reminder or month-end schedule configured in Claude. Schedules are runtime features.
5. **The in-app skills installed as Claude skills** — the approved procedure survives as a file, but its installation as a Claude skill does not move; it must be recreated.
6. **Runtime behaviour and model tuning** — Claude Opus 5.5 / Haiku 5.5 choices, default effort, output style and prompting that worked here. Results may differ on ChatGPT's models until re-tested.
7. **The working chat environment** — project threads, incognito sessions, code execution session history.

## What Copperleaf would have to set up again (and how)

1. **New project/workspace in ChatGPT** with the Role Contract Draft 3, policy v4.0, `customers.csv`, checked figures, corrections register and earlier outputs attached as project knowledge (the same files, because they are owned).
2. **Project instructions** written in the new app from the contract and the bootcamp's working rules: cite policy sections, never send, drafts only, named approvals, data rules (no bank details, no contact names), ask when unclear.
3. **Code execution/interpreter** checked on the same test cases: the step 07 month-end script and the step 13 workbook / totals (e.g. 198,500 limits; 17,765.64 overdue; 869.02 due 2–6 Nov; 2,838.61 Westgate) to confirm the numbers reproduce.
4. **Scheduled tasks** recreated for the Monday reminder run and month-end trigger (drafts only, nothing sent).
5. **Skills/procedures recreated** as project instructions or the new app's equivalent, from the repo files; re-check each against policy v4.0.
6. **Approved templates** supplied (they are missing — send them in both apps).
7. **Review contract re-tested**: run one week's reminder and the month-end report on the new app, have Ben/Rosa check the review checks (R1–R7, stage arithmetic, exclusions, count reconciliation) and compare with the saved list/report.
8. **Contract update**: date the new runtime needs, record the new model/effort, and log "Draft 4: moved runtime from Claude to ChatGPT" with Rosa's approval (pending until tested). The role, limits, owner, knowledge, records and approvals do **not** change.
9. **Data-handling sign-off**: confirm the owner-approved tools for any contact data (10.2); bank details never uploaded. No connector exists today, so nothing to reconnect.

## What changes when Ben and Rosa, not only I, use the worker (chapter 4.10)

- **Shared access, not one person's computer:** today the files sit in my local folder and my Claude project. For Ben and Rosa the files must live somewhere both can reach (shared workspace/repo), with the worker running in a team project rather than a personal account.
- **Roles and least privilege:** Ben (Credit Controller) needs the reminder list, drafts, payment exceptions and dispute intake; Rosa (Finance Manager) needs hold, final-notice, credit-note and write-off packs and owns the contract. Not everyone needs everything; customer contact data stays restricted (10.1–10.2).
- **Approvals need a named identity and a record:** policy section 11 names who approves what. In a multi-user setup each approval must show **who** approved, when, and on what version — a real SSoR/approval log rather than a note in a chat.
- **Audit and evidence:** who asked for a run, what files it read, what changed, who checked and who sent. Today's commits and records are a start; with three people using it, each action needs its own attributable record.
- **Concurrent work and versioning:** two people editing outputs or running the same job need a clear owner for each file and a check that one run does not overwrite another; Git history helps but is not a workflow.
- **Channels widen:** Ben may want to reach the worker from a shared project or team chat, Rosa from a review queue; still no customer channel, and no send without a person.
- **Training and accountability:** Ben and Rosa must know what the worker may not do, how to check its output and how to report a problem; Rosa remains the accountable owner, and people remain responsible for what they send (10.4).
- **Dependency risk grows:** a personal account can be changed or lost; a team setup needs owner-controlled access, backup of owned records (the repo) and a plan for vendor change — which is exactly what this move test covers.
