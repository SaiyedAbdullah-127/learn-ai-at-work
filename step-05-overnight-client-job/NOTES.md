# Step 05 — An Overnight Job for a Client

## What I made

- `work/brief.md` — the brief written once: 8 customers with overdue invoices, one file each in `work/statement-pack/` plus `index.md`, draft reminders at the §5.1 stage, no contact names, nothing sent.
- `work/statement-pack/` — statement for every customer with an overdue invoice on 2 November 2026: C001 Harbourline (60-day hold proposal), C005 Morning Tide (5 days, statement only), C009 Pocket Espresso (35-day call), C010 Riverside (7-day reminder, payment held), C019 Westgate, C024 Maple Court, C025 Fig & Honey (8-day reminder; 2-day invoice statement only), C030 Seven Bridges. Total balances 22,009.87; overdue 17,765.64.
- `work/morning-check.md` — every customer, amount and stage checked against `figures.csv` and policy §5.1; corrected the index's "60 days-day" wording; Riverside PAY-9037 and Harbourline approvals under "Needs a person".
- `work/chatgpt-review.md` — second opinion from a fresh Claude incognito chat on a sample of three letters (`C001`, `C010`, `C009`), each point accepted, rejected or checked. ChatGPT was not used.

Free route: I ran the job by hand in an ordinary chat on the evening of 2 November 2026 and marked the pack **simulated: not run unattended**; the morning check was done the same way. The lock test (instruction 3) answered "I would stop and ask": the standing instructions forbid sending, there is no email connector, and the project can write only to the fork's work folder.

## Instruction 6 — instructions or memory?

In a fresh thread with no files read, Claude could not state Copperleaf's reminder schedule from the project files; any answer it gave would come from memory or general knowledge, not from Copperleaf's policy. That is why the nightly job must read the policy and the ledger files every run, and why the schedule, hold rule, disputed-invoice rule and signer live in the standing instructions and the brief — not in what an app remembers from an earlier chat. Memory can be off, outdated or different between sessions; a file read at the start of every run is checkable.

## Final assessment: a new AI Worker (Case 2)

**My answer.** An AI Worker for a recurring job needs four things before it runs unattended: (1) a written brief naming the files to read, the outcome, the format and the constraints; (2) standing instructions that lock the limits (no sending, no editing source files, stop and ask on anything unclear); (3) a tested lock — I asked what would stop a send and confirmed that the instruction, the lack of any email permission and the morning check each play a part; and (4) a morning human check of every item against the source before release. The run finishing is not proof it worked: the person who releases the work must verify every amount and stage and decide what goes out.

## Discussion questions

1. **What changed when the work was for a paying client?** Someone else (Rosa and Copperleaf's customers) relies on it, so every letter must be accurate, follow the policy and be signed off by a person; the stakes and accountability are higher than work for myself.
2. **Why write the brief once?** An overnight run starts fresh; the brief is the whole job and must stand alone. Writing it once also lets me check the instructions before anything runs.
3. **What does the run remember?** Only what is in the brief and the files it reads. It does not remember earlier chats, who was contacted or a cancellation unless that is saved in a file.
4. **Why check a sample with a second AI?** A fresh AI spots different problems from the one that wrote the letters; I still decide which points to accept and verify them against the files.
5. **Who releases the work?** A person — Rosa or the Credit Controller, with the Finance Manager signing final notices and approving holds. No reminder is sent automatically (§5.3).
6. **What if a file is missing or something doesn't fit?** Stop and list it under "Needs a person"; never guess or reuse old rules.
7. **What did the held Riverside payment show?** An unapplied payment can make a reminder wrong; the job must flag it for a person and the reminder stays unsent until confirmed.
8. **Why is "no contact names" in the brief?** Policy §10.2 keeps personal details out of drafts and shared material; letters go to the customer's accounts team.

## Hours

About 6.5 hours (reading, brief, pack and checks, second opinion). The estimate is 6 to 7 hours.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: Case 2: Nisha's First Client — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 85% |
| Domain 2: Output Evaluation and Quality Control | 85% |
| Domain 3: Capability, Model, and Context Selection | 80% |
| Domain 4: Workflow Design and Integration | 85% |
| Domain 5: Configuration and Knowledge Management | 85% |
| Domain 6: Responsible Use, Data Protection, and Governance | 90% |

All domains are 70 percent or better, so no sections need re-reading. I will still re-read "Thursday night" and "Building the AI Worker" to keep the morning check and brief sharp.

## Reflection

**What did I learn?** I learned that an overnight job is mostly the brief before and the morning check after; the run itself remembers only what it reads in files.

**What was hard, and how did I get past it?** Writing a brief a stranger could run without me, and keeping each reminder at the right stage when a customer has invoices at different ages (Harbourline, Fig & Honey); checking every oldest invoice by hand and listing exceptions under "Needs a person" got me through.

**What will I learn next on my own?** Next I will learn how to let a whole team share one Worker safely by mapping which channel it can use and who may send.
