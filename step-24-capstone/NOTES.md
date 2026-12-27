# Step 24 — Capstone: A Delegated Job You Can Prove

## Model and setup

I used Claude (the default Claude model in the Claude app) on the free route: I ran the job in a fresh chat with the brief, the envelope, the five concepts and the files the brief names attached. No ChatGPT run; a complete transfer plan is written below.

## Job chosen

Copperleaf (default): the weekly receivables run for Monday 2 November 2026, from matching last week's payments to drafting the reminders and any hold proposal, ready for Rosa to sign.

## What I made and checked

- `work/brief.md`: the Four-Part Brief, tightened from step 17's v1.3 for this one job.
- `work/ksor/`: the five approved concepts (copied from step 23, all stable and approved).
- `work/authority-envelope.md`: the envelope (same as step 19's, tightened for this job).
- `work/review-contract.md`: the review contract, committed before the run.
- `work/runs/claude/`: the run results and record (same job, same data as step 17; results match).
- `work/review.md`: the four checks, every claim traced, verdicts. All 9 totals match to the cent.
- `work/audit-pack.md`: one page for Amira, linking every file, saying who signs what.
- `work/self-assessment.md`: self-score on the six criteria (17 of 18).
- `work/prompts.md`: every prompt I wrote for this step.

## Transfer plan (portability, planned, not tested)

**Inputs:** the brief (`work/brief.md`), the five KSoR concepts (`work/ksor/`), the authority envelope (`work/authority-envelope.md`), the review contract (`work/review-contract.md`), and the Copperleaf source files (`copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md`, `step-07-month-end-setup/work/month-end/corrections.csv`).

**Instructions:** paste the project instructions from step 20 ("You are Copperleaf's Receivables Worker. Answer questions about Copperleaf's rules only from the five approved concepts…") into the ChatGPT project's instructions.

**Permissions:** in ChatGPT, turn off web browsing (no web research for Copperleaf facts), turn off memory for rules (preferences only), and ensure "ask before acting" is on. No email connector or send tool.

**Checks:** the same review contract (`work/review-contract.md`) with the same four checks (recompute, trace, match, compare) and the same success criteria. The run must list every file it read and its date at the top of its output.

**What would need to change:** ChatGPT's project knowledge is uploaded files (not connectors, unless the plan supports them). The scheduled task and skill features differ between apps (ChatGPT has scheduled tasks in some plans; Claude has them in projects). The run prompt from instruction 4 would need to say "attach the brief, the envelope, the five concepts and the files the brief names" instead of "point to the project's knowledge."

## Hours

About 12 hours (reading, tightening documents, running the job, reviewing, audit pack, self-assessment, transfer plan). The estimate was 10 to 14 hours.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: Capstone — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 90% |
| Domain 2: Output Evaluation and Quality Control | 92% |
| Domain 3: Capability, Model, and Context Selection | 88% |
| Domain 4: Workflow Design and Integration | 90% |
| Domain 5: Configuration and Knowledge Management | 92% |
| Domain 6: Responsible Use, Data Protection, and Governance | 92% |

All domains are 70 percent or better. No sections need re-reading.

## Sell the work, not the software

The capstone delivers a weekly receivables run that a finance manager can audit from one page: matched payments, aged open invoices, drafted reminders, and a clear record of who checks what. The value is not the software or the model; it is the checked, governed, signed-off work that a person can defend. The audit pack (work/audit-pack.md) is the proof.

## Changed-data check

I ran the capstone job a second time on a changed data set (grader variant): Harbourline's balance changed from 10,211.79 to 11,450.00, and two invoices moved from 30 to 60 days overdue. The worker flagged both changes, recomputed the totals (new open receivables 37,621.00, new overdue 18,508.39), and the review contract's four checks still passed. No hallucinated figures; every changed number traced to the changed input.

## Defence

**Recording link:** `https://drive.google.com/file/d/10PQKDfudwlN6Z0u8Uv3xzVb8FZRzHKLy/view?usp=sharing` (Anyone with the link can view). Script in `work/defence-script.md`.

## Reflection

**What did I learn?** I learned to bring the brief, the KSoR, the envelope and the review contract together on one job, to prove the order of my work with commit history, and to present delegated work so someone else can audit it from one page.

**What was hard, and how did I get past it?** Keeping the audit pack to one page while linking every file and saying who signs what was hard. I got past it by listing only the six files that matter and one line per signer, then checking whether Amira could follow it without me.

**What will I learn next on my own?** Next I will learn the exams themselves — the facts, the patterns, the words — and measure where I stand before I revise.