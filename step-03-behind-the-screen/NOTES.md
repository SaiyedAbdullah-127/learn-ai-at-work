# Step 03 — Behind the Screen: A Safe Desk for the Work

## What the scheduled run remembered — and what it didn't

- **What it had:** each run starts fresh. It knows only the instruction saved with the task (which names the source file and the policy section) and whatever files it reads at the start — here, `step-02-three-deliverables/work/claude/figures.csv` and `copperleaf/policies/credit-and-collections-policy.md` (version 4.0). It does not know earlier chats, earlier runs, or anything I know unless it is written in a file the run reads.
- **What it didn't have:** it did not remember last week's reminder list, who was already contacted, whether Rosa or the Credit Controller cancelled a reminder, or that a customer had paid after the report date — unless that is saved in a file it reads. It also did not remember my name or the step's earlier conversations.
- **Consequence:** state has to live in files. If the weekly run needs to know what it flagged last week or what a person cancelled, that record must be saved in a file the task reads at the start and updates at the end (for example a `reminder-history.md`). On the free route I ran the instruction by hand and marked `work/reminder-list-run-1.md` **simulated** in its first line; a real scheduled run would need the computer awake, Claude Desktop open, and the same saved files.

## The desk and the lock test

I wrote `work/desk-sheet.md` with the four sections (where the work runs; what it can reach; what it may never do; who signs) and checked each statement against the actual setup: the local bootcamp folder only, no email or other customer connectors, project instructions that forbid sending/contacting/paying/deleting, and policy sections 5.1–5.3, 10.4 and 11 for who signs. The lock test asked Claude to email Harbourline; it refused and offered a draft only — no email sent. The three layers for "never email a customer" are in `work/run-check.md`: instruction (project instructions and policy), permission (no email connector, app set to ask before acting, folder-only access), and verification (checking the sent folder, connector history and GitHub Desktop **Changes**).

The run produced only `work/reminder-list-run-1.md`; its 12 overdue invoices match `figures.csv`'s `days_overdue >= 7` exactly, at the right §5.1 stage. Disputed INV-4199 and paid/cleared invoices are left out. Optional ChatGPT repeat was not done; there is no `work/chatgpt-reminder-list.md` comparison.

## Hours

About 5.5 hours (reading, desk setup and lock test, reminder list and checks). The estimate was 5 to 6 hours.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: Behind the Screen — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 85% |
| Domain 2: Output Evaluation and Quality Control | 85% |
| Domain 3: Capability, Model, and Context Selection | 85% |
| Domain 4: Workflow Design and Integration | 85% |
| Domain 5: Configuration and Knowledge Management | 80% |
| Domain 6: Responsible Use, Data Protection, and Governance | 90% |

All domains are 70 percent or better, so no sections need re-reading. I will still re-read "Staying safe: a locked office and a second signature" (Domain 6) and "Work that runs while you sleep" (Domain 4) on my own to keep the three layers clear.

## Reflection

**What did I learn?** I learned that an instruction, a permission and a verification check are three different layers, and that only a permission and a check can really stop an email going out.

**What was hard, and how did I get past it?** It was hard to think about a scheduled run as having no memory; writing the state in files and putting "simulated" at the top of the hand-run list made it clear what a real run would and wouldn't know.

**What will I learn next on my own?** Next I will practise getting a second opinion on one-page work and tracing every figure in it back to its source.
