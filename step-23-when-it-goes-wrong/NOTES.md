# Step 23 — When the Worker Goes Wrong

## Model and setup

I used Claude (the default Claude model in the Claude app) on the free route. I did not do the optional ChatGPT repeat.

## What I made and checked

- `work/incident.md`: stop and hold, diagnosis from the record, five causes checked cheapest first, my own figures (The Lantern Room's balance and both limits, Harbourline's days overdue under both terms), the one fix, the rerun ("ran" and "worked"), and what changed in the workflow.
- `work/rerun/`: the rerun after the fix, with the record showing every file read. The Lantern Room is off the hold list; Harbourline's hold is there; reminder stages are right.
- `work/role-contract.md`: complete version, with the incident and the fix in the change log. All open questions answered.
- `work/transfer/`: made-up inputs (purchasing policy, three supplier quotes), Four-Part Brief, review contract (committed before the run), three-line Authority Envelope, and the checked output with traces.

## Transfer challenge — what carried over

- **Which part of the method carried over unchanged:** the Four-Part Brief structure (outcome, context, format, constraints) and the review contract committed before the run. Both worked the same way on a purchasing job as on receivables.
- **Which part I had to adapt:** the Authority Envelope was much shorter (three lines instead of a full table) because the job was a one-off comparison, not a standing worker. The KSoR was just two files (policy and quotes), not five concepts.
- **One check that caught something:** the match check confirmed that Valley Cups & Containers was the cheapest but failed three policy rules (trading under 2 years, 14-day terms, outstanding dispute). Without the rule-by-rule check, the cheapest quote would have been recommended.

## How Claude shows a run's record

Claude's task record shows: the files it read, the steps it took with timestamps, any errors, and where the work landed. For the failed run, the record showed that it chose the archive sheet because the brief said "the credit-limit sheet" without naming which file. For the rerun, the record showed that it read `customers.csv` and policy v4.0, and did not touch the archive sheet.

## Hours

About 8 hours (reading, diagnosis, five causes, figures, fix, rerun, role contract, transfer challenge). The estimate was 7 to 9 hours.

## Defence

**Recording link:** `https://drive.google.com/file/d/19MyVxrlO8sPMcOeaixGh2XGmt5neg4ss/view?usp=drive_link` (Anyone with the link can view). Script in `work/defence-script.md`.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: When the Worker Goes Wrong — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 88% |
| Domain 2: Output Evaluation and Quality Control | 88% |
| Domain 3: Capability, Model, and Context Selection | 85% |
| Domain 4: Workflow Design and Integration | 90% |
| Domain 5: Configuration and Knowledge Management | 92% |
| Domain 6: Responsible Use, Data Protection, and Governance | 88% |

All domains are 70 percent or better. I will revisit the "Where a failure lives" lesson (Domain 5) and the "Fix one thing, and make the fix last" section (Domain 5).

## Prompts I wrote myself (Construct step)

1. **Incident diagnosis prompt:** "Check each of the five causes one by one, cheapest first (brief, inputs, tools/permissions, capacity, task fit), with exact evidence from `failed-run/task-record.md` and `copperleaf/` source files, and wait for me to verify each before moving on."
2. **Transfer challenge prompt (`work/transfer/`):** "Using only `purchasing-policy.md` and `supplier-quotes.md` inside `transfer/envelope.md` and `transfer/review-contract.md`, compare the three quotes against all six rules and recommend the cheapest quote that meets spec without placing any order."

## Reflection

**What did I learn?** I learned the first three moves when a run goes wrong (stop, read the record, check it worked), the five causes checked cheapest first (brief, inputs, tools/permissions, capacity, task fit), and how to fix one thing at a time, test it, and make the fix last by moving it into the setup and logging it in the change log.

**What was hard, and how did I get past it?** Working out The Lantern Room's balance and both limits was hard because I had to cross-reference `customers.csv`, `archive/credit-limits-2025.csv` and `figures.csv` to find which invoices belonged to C015. I got past it by searching `figures.csv` for C015 and finding all 5 open invoices (`INV-4262`, `INV-4272`, `INV-4279`, `INV-4282`, `INV-4284`, all not yet due), which sum to 6,484.91 — under the 7,000 limit in `customers.csv`.

**What will I learn next on my own?** Next I will learn to bring everything together on one real job, the way the book's Part II capstone does, and prove it from brief to result.