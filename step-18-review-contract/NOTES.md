# Step 18 — The Review Contract

## Model and setup

I used Claude (the default Claude model in the Claude app) on the free route: an ordinary chat with the week-44 files attached. I did not do the optional ChatGPT repeat, so there is no `work/chatgpt/` comparison and no ChatGPT section in `review.md`.

## What I made and checked

- `work/review-contract.md`: the four questions (what must be checked, what evidence comes back, what counts as success, what stops the worker), plus "how deep to review" using the stakes. Committed before the run.
- `work/run/record.md`: the run's record — every file read, every step, what was unsure, what stopped.
- `work/run/`: the run results (01-payment-matches.csv, 01-exceptions.md, 02-aged-open-invoices.csv, 02-summary.md, 03-reminders-due.md) — same results as step 17's staged run.
- `work/review.md`: the four checks in order (recompute, trace, match, compare), each finding, and verdicts. All totals recomputed by me to the cent from the source files.
- `work/research-check.md`: 10 citations from Claude's research feature: 4 confirmed (primary legislative URLs opened), 1 wrong, 5 unverified / not found (no primary URL opened).
- `work/role-contract.md` (Draft 5): the review contract added under Evaluations.

## What each check caught

- **Recompute:** all 9 figures matched to the cent. No discrepancy found; this confirms the run's arithmetic is right.
- **Trace:** every policy claim traced to policy v4.0 sections or `customers.csv`. No claim that cites nothing. Matched rows in `01-payment-matches.csv` cite `8.1`, and `02-03-row-evidence.csv` supplies row-level reasons.
- **Match:** 42 payments, all present once; 5 exceptions with reasons and sections; 11 reminders, 3 coming up, 1 excluded (disputed), 24 not yet due = 39 open invoices. No reminder for a paid or disputed invoice.
- **Compare:** total open 36,382.79, total overdue 17,270.18, reminder total 14,300.45 — consistent across summary, files and reminders.

## Research check

4 of 10 citations confirmed (primary legislative URLs opened). 1 wrong (claim 5 said 30-day grace period; the secondary summary said 15 days). 5 unverified / not found (claims 3, 4, 6, 8, 9 had no direct primary URL opened). Only the 4 confirmed claims may be relied on by Rosa.

## Hours

About 7 hours (reading, writing the contract, running the job, four checks, research and citation check). The estimate was 6 to 8 hours.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: The Review Contract — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 85% |
| Domain 2: Output Evaluation and Quality Control | 90% |
| Domain 3: Capability, Model, and Context Selection | 80% |
| Domain 4: Workflow Design and Integration | 82% |
| Domain 5: Configuration and Knowledge Management | 85% |
| Domain 6: Responsible Use, Data Protection, and Governance | 88% |

All domains are 70 percent or better. I will revisit the "Run the four checks" lesson (Domain 2) and the "Readers and the record" section (Domain 2) to strengthen my trace and match skills.

## Prompt I changed before pasting it

I changed the instruction 2 prompt: instead of asking Claude to write the review contract in one go, I asked it to go one row at a time and wait for me after each, so I could answer each of the four questions in my own words before moving to the next. The original said "Help me write … a table with four rows, and I'll answer each" but didn't say to go one row at a time. I added that because the book says the contract fixes what "good" means before the result arrives, and rushing through all four rows at once risks accepting whatever Claude suggests.

## Reflection

**What did I learn?** I learned to agree the checks before the run starts, so the result is judged against criteria set in advance, not moved to fit what came back. I also learned to recompute every total from the source files rather than trusting the worker's arithmetic, and to open every research citation before relying on it.

**What was hard, and how did I get past it?** The research citation check was hard: one citation was wrong and five could not be verified against a primary URL, and it would have been easy to mark them confirmed without opening them. I got past it by opening every link and marking each one confirmed, wrong or unverified before counting.

**What will I learn next on my own?** Next I will learn to set the Authority Envelope: which rung each action gets, and how to make "can" match "may" in the apps.