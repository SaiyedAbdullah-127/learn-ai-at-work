# Step 07 — One Setup for the Month-End

## What I made

- `work/month-end/instructions.md` — standing instructions for the month-end report: inputs, matching rules, corrections, aging, holds, final notices, no sending, no source edits.
- `work/month-end/corrections.csv` — header plus one confirmed correction: `PAY-9037, INV-4220, Ben, 2026-11-02` (Riverside phone confirmation).
- `work/month-end/build_report.py` — Python script that reads the ledger and policy, applies the correction, and writes `october-report.md`.
- `work/month-end/skill/copperleaf-month-end/SKILL.md` — run steps (read instructions, run script with run date, check totals, flag Needs a person, stop, never send).
- `work/month-end/october-report.md` — final report after correction: total open **36,382.79**, 1–30 band **11,946.45**, unallocated **1,917.76**, disputed 1,084.06, 39 open invoices, Harbourline hold, final-notice stage INV-4161/INV-4141. Before correction kept as `october-report-before-correction.md` with step 02's totals (36,878.25; 12,441.91; 2,413.22).
- `work/test-and-approval.md` — test by results against step 02, hold-list check against §4.1, correction diff, fresh-thread skill test (**simulated** by pasting the skill steps on the free route), Rosa's approval naming all four files and date.
- `work/defence-script.md` — five-minute defence plan; the **recording link is user-supplied** and not yet recorded.

## Four final-assessment questions

1. **What does a setup add that one chat cannot?** A setup makes the job repeatable: the project holds the files, `instructions.md` holds the standing rules, `SKILL.md` holds the steps, `build_report.py` does the arithmetic the same way every run, and `corrections.csv` carries confirmed fixes forward. A one-off chat depends on who is there and what they remember; the same request gives a slightly different report.
2. **How do you check a script without reading code?** Check it by its results. On 2 November 2026 it produced the totals I had already checked in step 02 (36,878.25; every band; 1,084.06 disputed; 2,413.22 unallocated). Then I tested something step 02 didn't cover: the hold list against §4.1 for all accounts — Harbourline only. Then I added one correction whose effect I could predict and checked that only those figures moved.
3. **What happens to a fix made by hand?** If you only change the report by hand, the next run rebuilds the old answer. A confirmed correction goes into `corrections.csv`, which every run reads, so the fix lasts and is visible with who confirmed it and when.
4. **What still needs a person?** Approving a hold (Finance Manager, Owner told if limit > 10,000), signing/sending a final notice (Finance Manager), contacting customers about unallocated payments within 5 working days, approving refunds, and deciding any case that doesn't fit the rules. The setup drafts and calculates; a person approves, signs and sends.

## Discussion questions

1. **Why put all of a client's files in one place?** So every run reads the same current sources and nothing is missed between folders; here `copperleaf/` and the step's `work/` are the named inputs.
2. **What belongs in a skill versus a script?** The skill gives the repeatable steps and checks in plain words; the script does exact arithmetic deterministically. Both are needed: the skill could be skipped, the script could be misapplied without the checks.
3. **Why keep a before-correction report?** It proves the script matched the already-checked step-02 figures before any change, and lets me verify the correction changed only what it should.
4. **What makes a correction safe?** It names the payment, invoice, who confirmed it and date, is stored in a file every run reads, and is still checked by the person reviewing the report.
5. **What did the fresh-thread test show?** With the skill steps in the chat, a fresh run returned the same report for the same run date — repeatability comes from the files and script, not from thread memory.
6. **What would you check before approving a setup?** Test by known results, test a case step 02 didn't cover (hold list), make a controlled change and check only it moved, confirm no sending or source edits, and record a named approval naming the files.

## Hours

About 7 hours (reading, instructions and correction file, script, testing, correction rerun, skill, approval, defence script). The estimate is 6 to 8 hours.

## Defence

**Recording link:** `[user-supplied — record and paste link here]`. I wrote `work/defence-script.md` with what to show (setup running, trace one figure to invoices, one thing it may never do with the layers that stop it, one change made after Claude's output). The recording itself has not been made in this automated session; the link must be added by me before submission.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: Case 4: Nisha's Month-End — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 85% |
| Domain 2: Output Evaluation and Quality Control | 90% |
| Domain 3: Capability, Model, and Context Selection | 80% |
| Domain 4: Workflow Design and Integration | 90% |
| Domain 5: Configuration and Knowledge Management | 85% |
| Domain 6: Responsible Use, Data Protection, and Governance | 85% |

All domains are 70 percent or better, so no sections need re-reading. I will still re-read "The run" and "What the setup did" to keep check-by-results sharp.

## Reflection

**What did I learn?** I learned how a project, instructions, skill and script divide one recurring job, and that checking a script by results on figures I already trust is enough for a non-programmer to rely on it.

**What was hard, and how did I get past it?** Making the script reproduce step 02's figures exactly for the awkward week-44 payments (part payment, overpayment, split, held Riverside money), then changing only one correction's effect. Comparing each band with the checked figures and making a before/after table got me through.

**What will I learn next on my own?** Next I will learn the big picture of the book's opening pages and how the certification paths fit together, so I can choose what to learn next.
