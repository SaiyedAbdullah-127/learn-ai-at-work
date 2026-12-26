# Step 16 — The Architecture in One Picture

## Deliverables

- `work/architecture.md` — the six-layer map (channels, runtime, memory, KSoR, SSoR, DSoR) with each layer's verb, what it is at Copperleaf today, where it lives (Claude app, folder, file), and whether it is rented or owned, with a Claude column. Includes every copy of the rules found and which one wins, and honest gaps (SSoR partial, DSoR essentially absent).
- `work/move-test.md` — what Copperleaf would keep (every keep checked as a file in the repo), what it would lose, what it would set up again if it moved to the other vendor tomorrow, and what changes when Ben and Rosa, not only I, use the worker (chapter 4.10).
- `work/role-contract.md` — **Draft 3**: copied unchanged from step 15 and updated under "What it works with" to name the KSoR (policy v4.0, owner Rosa; customers.csv for limits), what Memory may and may not keep (preferences only; policy wins), and the case files (SSoR) it reads and writes; dated change-log line. Step 14 and step 15 copies untouched.
- `work/defence-script.md` — five-minute project defence script for milestone 3.
- `NOTES.md` — the answer for Amira below.

## Answer for Amira: if the AI company changes its product, what does Copperleaf lose?

*(under 300 words, in my own words)*

Amira — if Anthropic changed its product tomorrow, Copperleaf would lose very little that matters. What we rent — the chat app and the model that runs the work — is replaceable. What we own is everything that makes the worker ours: the Credit and Collections Policy v4.0, the customer list, the checked figures, the confirmed corrections register, the Role Contract, the run records, and the reminder skill and month-end script. They are files in Copperleaf's repository, with a dated history, not memories in a chat.

If Claude disappeared tomorrow, we would lose the conversation history, the app's memory and the scheduled tasks. We would rebuild the project on another app: attach the same files, write the project instructions from the contract, recreate the schedule and procedures, and re-test the work against the review contract (R1–R7). What would not change is the role: who owns it, what it may do, who approves holds and reminders, or what is owed and to whom.

The one real gap is that our state record — a case file per invoice, dispute and approval — is only partial today, and we have no direct connection to the ledger, bank or email; people still send and approve. Closing that gap, while keeping our knowledge, state and evidence in Copperleaf's own files, is the next step. Then a vendor change costs setup time, not our rules or our records.

## What I checked myself

- **Every "where it lives" and every "keep" checked against the repo/app:**
  - Existence checked in the repo: `copperleaf/policies/credit-and-collections-policy.md` (header: Version 4.0, Owner Rosa, approved by Amira 20 Feb 2026, effective 1 Mar 2026), `copperleaf/customers.csv`, `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/emails/`, `step-02-three-deliverables/work/claude/figures.csv`, `step-07-month-end-setup/work/month-end/corrections.csv` (row PAY-9037/INV-4220/Ben/2026-11-02), `build_report.py`, `instructions.md`, both `SKILL.md` files, `step-06-shared-worker/work/skill-approval.md`, `step-10-markdown/work/credit-policy-summary.md` and `policy-check.md`, `step-15-operating-rhythm/work/rhythm-run/reminder-list.md` and `record.md`, `step-15-operating-rhythm/work/first-10.md` and `final-10.md`, `step-01-first-whole-job/work/claude/payment-matches.csv`, `step-05-overnight-client-job/work/statement-pack/`, each step's `NOTES.md`.
  - Not present (named as a gap): approved reminder templates; a single per-matter case file; any DSoR connector. No file in the repo is a ledger, email or bank connection.
  - App-side facts: this bootcamp ran in the Claude app project thread on this computer; no customer channel and no ChatGPT app run. The Claude memory setting is an app-side setting, not visible in the repo; the map records memory as rented continuity that never wins over the rules, and step 13's fresh-chat test showed the conversation did not carry to a new chat while the files did. A ChatGPT column was not added because the optional ChatGPT repeat was skipped.
- **Every copy of the rules found:** master policy v4.0; `customers.csv` (limits); step 10 summary + policy check; step 6 reminder skill; step 7 month-end instructions, skill and `build_report.py`; role contracts (steps 14, 15, 16); step 15 `first-10.md`/`final-10.md`; Claude project instructions (in the app, not the repo); earlier step outputs quoting rules. **One wins:** the master policy file v4.0 (with `customers.csv` for limits), policy 1.3. Noted risk: the step 6 skill says take the stage from the *oldest* non-disputed overdue invoice on the account, whereas policy 5.1 read per invoice as step 15 applied it — a derived copy that could drift and should be aligned to the policy.
- **Memory never wins:** stated in the contract Draft 3 ("if memory and the policy disagree, the policy wins") and in the map.
- **Draft 3 logged:** change log has dated Draft 3 line, approved by Rosa (pending).

## One prompt I changed, and why

In instruction 3 (KSoR row) I added: *"Also check `step-15-operating-rhythm/work/first-10.md` and `work/final-10.md`, the step 6 and step 7 skill files, and the role contracts — name every copy of the rules, and say which copy wins where two disagree (for example the step 6 skill's 'oldest invoice on the account' wording)."* I changed it because the plain prompt said "the skill files from steps 6 and 7" without pointing at the step 15 review contract or requiring a ruling when copies conflict; the extra check found the step 6 skill wording difference and made the "one approved copy wins" answer evidence-based.

## Optional ChatGPT repeat

Skipped. No ChatGPT run, no ChatGPT column or comparison; the optional work earns no extra points. All work was in Claude.

## Defence

**Recording link:** `[user-supplied — record and paste link here]`. I wrote `work/defence-script.md` with what to show (the map; trace one row to the file it names; explain one thing Copperleaf must own and how the setup keeps it owned; show one change made to what the AI drafted). The recording itself has not been made in this automated session; the link must be added by me before submission. Privacy checklist: only Copperleaf's fictional files, no private chats, secrets or real account details, one clean window.

## Hours

About 6 hours (reading chapter 4, architecture map including checking copies of the rules, move test, contract Draft 3, defence script, exam round).

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: chapter 4, The Architecture in One Picture — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 80% |
| Domain 2: Output Evaluation and Quality Control | 85% |
| Domain 3: Capability, Model, and Context Selection | 85% |
| Domain 4: Workflow Design and Integration | 90% |
| Domain 5: Configuration and Knowledge Management | 95% |
| Domain 6: Responsible Use, Data Protection, and Governance | 90% |

All domains are 70 percent or better, so no sections need re-reading. I will still re-read "Rented above, owned below" and "DSoR acts" before the exam.

## Reflection

**What did I learn?** I learned that an AI Worker is six layers with six verbs — channels connect, runtime executes, memory remembers, KSoR knows, SSoR tracks, DSoR acts — and that a company can rent the top two while owning the knowledge, state and evidence below, which is what makes a vendor change survivable.

**What was hard, and how did I get past it?** Being honest about the gaps was hard: our setup has files for KSoR and a partial correction register for SSoR, but no real case file per matter and almost no acting layer. Writing "essentially absent" in the map, and checking every "keep" against an actual file in the repo rather than wishing it existed, made the answer to Amira truthful.

**What will I learn next on my own?** Next I will learn the Four-Part Brief — how to set the outcome, inputs, boundaries and checks for a delegated job before the worker starts.
