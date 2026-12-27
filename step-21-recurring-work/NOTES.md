# Step 21 — Work That Runs Without You

## Model and setup

I used Claude (the default Claude model in the Claude app) on the free route: I ran each job by hand at its trigger (Monday 07:00 and when I created the inbox file), and marked both runs *simulated*. I did not do the optional ChatGPT repeat.

## What I made and checked

- `work/delegation-map.md`: the weekly receivables workflow, step by step, with who does each step, the three gates, the policy section, and a baseline (6–8 hours per week by hand).
- `work/jobs/monday-report.md` and `work/jobs/unmatched-payment-check.md`: each job's trigger, inputs, case file, limits, checker, failure mode, and review contract. Committed before the runs.
- `work/case-file.md`: what is known today (last week's unallocated payments, Riverside's confirmed payment, the disputed INV-4199, open invoices).
- `work/runs/monday-report/`: one run of the Monday report and its review (simulated — run by hand).
- `work/runs/payment-check/`: one run of the payment check for PAY-9043 (Harbour Line Hotels, 1,414.76, reference "HARBOURLINE OCT"). The payer's name doesn't match exactly and the reference isn't an invoice number, so it was proposed (not allocated) with evidence, and listed for Ben. Nothing was applied.
- `work/initiative.md`: what the worker may do unasked, rung by rung, with the execute rule.
- `work/note-for-the-team.md`: one page for Rosa and Ben covering the six things, plus who may ask the worker for what.
- `work/get-paid-faster-plan.md`: one deliverable from question to plan, with figures worked out from Copperleaf's files and sources cited.
- `work/role-contract.md` (Draft 8): both jobs under Triggers.

## How the apps compared

Not run in ChatGPT (free route; no ChatGPT project). Marked *simulated*. On ChatGPT, the equivalent would be a scheduled task in a project with the job sheet and files attached, and a manual run of the payment check with the inbox file.

## Hours

About 8 hours (reading, delegation map, job sheets, case file, two runs, initiative, note, plan, role contract). The estimate was 7 to 9 hours.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: Work That Runs Without You — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 85% |
| Domain 2: Output Evaluation and Quality Control | 85% |
| Domain 3: Capability, Model, and Context Selection | 82% |
| Domain 4: Workflow Design and Integration | 90% |
| Domain 5: Configuration and Knowledge Management | 85% |
| Domain 6: Responsible Use, Data Protection, and Governance | 88% |

All domains are 70 percent or better. I will revisit the "Decide what runs without you" lesson (Domain 4) and the "Govern what it does unasked" section (Domain 6).

## Prompt I changed before pasting it

I changed the instruction 2 prompt: instead of asking Claude to write the delegation map with all steps at once, I asked it to go one step at a time and wait for me to check each against policy section 11 before moving to the next. The original listed the full workflow at once; I added "pass 9.1's gates and avoid its common mapping errors" and checked each "person" step against section 11 myself, because the book says a delegation map is only as good as its person steps and I wanted to be sure nothing that needs a signature was given to the worker.

## Prompts I wrote myself (Construct step)

1. **Delegation map:** "Map Copperleaf's weekly receivables workflow step by step against policy section 11. For each step, state whether it is Worker, Worker with human sign-off, or Person only, and stop after each step for me to verify."
2. **Job sheets (`monday-report.md` & `unmatched-payment-check.md`):** "Write a standalone job sheet for this recurring run naming its exact trigger, inputs, case file, authority envelope limits, checker, and failure mode. Use only Copperleaf's approved KSoR."
3. **Get-paid-faster plan:** "Using only `copperleaf/invoices.csv`, `payments-week-44.csv`, `customers.csv`, and Policy v4.0, compute the exact overdue totals and propose three concrete actions with named owners and measurable success criteria."

## Reflection

**What did I learn?** I learned to decide which work should run without me, to give every run what it needs (trigger, inputs, case file, limits, checker, failure mode), to govern initiative so it stays inside the envelope, and to carry one deliverable from question to plan with figures worked out from the files.

**What was hard, and how did I get past it?** The get-paid-faster plan was hard because it required working out every figure from Copperleaf's files rather than asking Claude to estimate. I got past it by going through invoices.csv, payments-week-44.csv and customers.csv line by line and computing the totals myself.

**What will I learn next on my own?** Next I will learn to govern the worker: rate each proposed use, set data rules, name knowledge owners, and mark where a person must sign.