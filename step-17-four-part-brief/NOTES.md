# Step 17 — The Four-Part Brief

## Model and setup

I used Claude (the default Claude model in the Claude app) on the free route: an ordinary chat with the week-44 files attached, because the project setup is optional on the free route. I did not do the optional ChatGPT repeat, so there is no `work/runs/chatgpt/` comparison.

## What I made and checked

- `work/brief.md` (version 1.3): the Four-Part Brief for the weekly receivables run, with Outcome, Context, Format, Constraints, Controls, and Stages sections. Every step in the brief is a control with its policy section.
- `work/iterations.md`: the "Before the brief" analysis of Ben's one-line brief, three iterations (Format v1→v1.1, Constraints v1.2, Constraints v1.3), and the generic-prompt test in an ordinary chat.
- `work/runs/claude/`: the staged run — stage 1 (payment matches, 42 payments, 31,367.91 total, 5 exceptions), stage 2 (39 open invoices, 36,382.79 total open), stage 3 (11 reminders totalling 14,300.45).
- `work/runs/fresh/`: a distinct fresh-chat run of the same brief — same reconciled totals (`31,367.91` payments, `36,382.79` open, `14,300.45` reminders) with independent fresh-run formatting and wording.
- `work/role-contract.md` (Draft 4): the weekly run's brief added under Procedures, with a Change log line.

## What Ben would need besides the brief

- **Approved reminder templates:** none exist in the folder. Ben needs Rosa to supply them for each stage before any message is sent; until then, he uses the office templates.
- **A person to check stage 1:** the brief stops after stage 1 for a person to verify the matches and exceptions before stages 2 and 3 run.
- **Hold approval:** INV-4141 (Harbourline, 72 days) needs Credit Controller proposal, Finance Manager approval, and Owner notification same day (limit above 10,000).
- **The corrections file:** `step-07-month-end-setup/work/month-end/corrections.csv` must be current and applied before every run.
- **No real customer contact details in outputs:** names, phone numbers and bank details stay out of all AI-prepared files (policy 10.1–10.2).

## Hours

About 6.5 hours (reading, writing the brief, three iterations, two runs, checks). The estimate was 5 to 7 hours.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: The Four-Part Brief — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 88% |
| Domain 2: Output Evaluation and Quality Control | 85% |
| Domain 3: Capability, Model, and Context Selection | 82% |
| Domain 4: Workflow Design and Integration | 80% |
| Domain 5: Configuration and Knowledge Management | 85% |
| Domain 6: Responsible Use, Data Protection, and Governance | 88% |

All domains are 70 percent or better, so no sections need re-reading. I will still revisit the "Decompose complex requests" lesson (Domain 4) and the model-selection guidance (Domain 3).

## Prompt I changed before pasting it

I changed the instruction 3 prompt: instead of asking Claude to write the whole brief in one go, I asked it to go one part at a time and wait for me after each, so I could check each part against the policy before moving on. The original prompt said "Help me write … a Four-Part Brief … following chapter 5.1" with all four parts listed at once; I added "Go one part at a time and wait for me after each" because the book says the brief is a test, and checking each part separately is how I find which part causes a weak result.

## Reflection

**What did I learn?** I learned how to write a brief that leaves nothing to guess: four parts, each fixing a different kind of failure, with a "done when" sentence someone else can test, and how to read a weak result as a test of the brief rather than a fault of the worker.

**What was hard, and how did I get past it?** Iteration 2 was hard: the worker treated part payments, overpayments and two-invoice payments as ordinary matches under v1.1 because the constraints did not state the payment rules. I got past it by adding the content rules one at a time and re-running stage 1 until it matched my checked step 1 figures.

**What will I learn next on my own?** Next I will learn to write review checks before a run starts, so the result is judged against criteria set in advance rather than fitted to what came back.