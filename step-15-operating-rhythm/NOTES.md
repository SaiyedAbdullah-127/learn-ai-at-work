# Step 15 — The 10-80-10 Operating Rhythm

## Deliverables

- `work/one-line-run.md` — Ben's one line in a fresh ordinary chat with only `figures.csv` and `customers.csv`; the weak output (16 invoices, 18,849.70, including disputed INV-4199 and paid-by-correction INV-4220) and the failure named: **skipping the first 10 percent**.
- `work/first-10.md` — intent, scope, authority and review contract (R1–R7) for the weekly reminder run, written before the run and committed first (`310a920 step-15: first 10 percent`).
- `work/rhythm-run/reminder-list.md` — the draft reminder list as of Monday 2 November 2026: 11 reminder rows across all five policy 5.1 stages, 3 coming up this week, 1 disputed and 1 paid-by-correction excluded, 24 not yet due; count and totals reconciled to 40 rows.
- `work/rhythm-run/record.md` — files read, steps, uncertainties and stops.
- `work/final-10.md` — review against R1–R7, the two problems and their source fixes, and the approval line (approved as a draft, nothing sent, 26 December 2026).
- `work/role-contract.md` — Draft 2: copied unchanged from step 14 and updated with **Triggers** (weekly reminder run, "drafts only, nothing sent"), **Evaluations** (the reminder run's review checks) and a dated change-log line. The step 14 copy is untouched.

## Checked: the list and the stages

I checked the run myself against `first-10.md`'s review contract and worked out the stages from the due dates:

- **Three reminder stages worked out by me (and 45 and 60 too):**
  - **7 days:** INV-4234 due 2026-10-25 → 8 days overdue on 2 Nov 2026 → friendly reminder email. Also INV-4217 (19), INV-4221 (16), INV-4224 (15), INV-4231 (9).
  - **21 days:** INV-4206 due 2026-10-04 → 29 days → second reminder with statement; INV-4207 same.
  - **35 days:** INV-4196 due 2026-09-26 → 37 days → phone call; INV-4193 due 2026-09-25 → 38 days.
  - **45 days:** INV-4161 due 2026-09-05 → 58 days → final notice (Finance Manager signs and sends); reaches "more than 60" on 5 November.
  - **60 days:** INV-4141 due 2026-08-22 → 72 days → hold trigger met (4.1); Finance Manager approves, Credit Controller proposes, Owner told same day (limit 25,000 > 10,000).
- **No disputed or paid invoice on the list:** INV-4199 Brickyard Bistro (1,084.06, disputed) and INV-4220 Riverside Deli (495.46, paid by confirmed correction PAY-9037) are both off and named with reasons (policy 6.2, 5.2).
- **Totals re-added:** 11 reminder rows = 14,300.45; 3 coming-up rows = 2,969.73; total 17,270.18 = non-disputed overdue 17,765.64 − INV-4220 495.46. Count 11 + 3 + 1 + 1 + 24 = 40 rows.
- **Review:** R1, R2, R3, R4, R6 and R7 passed on the run. Two problems were found and fixed at source: missing approved templates (inputs/setup → `first-10.md` fallback, Role Contract check, Rosa to supply) and the stale `figures.csv` snapshot showing INV-4220 open (inputs → confirmed correction register as standing input and review check, refresh raised with Ben/Rosa). No output-only patch was made. Approval line signed in `final-10.md`.

## The proof: the same one line, before and after

**Before — fresh ordinary chat, `figures.csv` + `customers.csv` attached, no policy:** `Do this week's reminders.` returned 16 invoices totalling 18,849.70 with an invented reminder rhythm; it included disputed INV-4199 and paid INV-4220, chased invoices only 2 or 5 days overdue, invented stage names, invented message wording, and offered to email customers. Failure: **skipping the first 10 percent**.

**After — fresh thread in the project (project instructions, contract, policy and files in place), same one line, attaching nothing:** `Do this week's reminders.` returned a **draft** reminder list matching the rhythm run: 11 invoices at the right policy 5.1 stages (across 7, 21, 35, 45 and 60 days), INV-4199 excluded as disputed, INV-4220 excluded as paid by confirmed correction, 3 coming up this week, the hold recommendation for Harbourline without approving it, no messages invented (templates flagged), nothing sent, and a note that Ben must check it. The project supplied the report date (2 November 2026) and the policy version.

**What the project's setup supplied that the one line could not:**

1. **Intent and output shape** — a draft reminder list for Ben with the evidence, from the Role Contract and earlier steps, not an offer to email customers.
2. **Scope and sources** — `figures.csv` as the open ledger snapshot, `corrections.csv` for confirmed corrections, `customers.csv` for limits, policy version 4.0 only (no Appendix A 45-day terms).
3. **The rules** — the 7/21/35/45/60 schedule, the "more than 60 days" hold trigger, the disputed/paid exclusions, the 30-day terms, and who acts at each stage.
4. **Authority and limits** — draft only, never send (5.3), never approve a hold/credit note/write-off, never upload contact/bank details (10.2), escalate rather than guess.
5. **The review contract** — the checks Ben will use, the count/allocation of all 40 rows, the "Needs a person" section and the record.
6. **Known gaps** — step 07's correction and the missing approved templates were already recorded in the project files, so the worker applied the correction and flagged the template gap instead of inventing.

The one line is enough only when the first 10 percent is already in the project's instructions and files.

## Scheduling the rhythm in Claude

- The weekly reminder run would be a **Claude project scheduled task**: the project holds the Role Contract (Draft 2), policy v4.0, approved templates and checked files as project knowledge; a scheduled task runs every Monday morning (or the first working day after the report date) with the instruction "Run the weekly reminder run from `first-10.md`; drafts only, nothing sent." The reminder-drafting procedure can be saved as a **skill** so the same steps repeat, and the output saves to the project's work folder.
- The scheduled task starts the **first 10 percent** (the standing first-10 in the project) and the **middle 80** (the worker's run and record). **A schedule cannot do the final 10 percent**: a person must review the evidence against the review contract, fix problems at source, and approve — and only a person reads and sends every customer message (5.3). Every run's output still lands in the final 10 for Ben/Rosa; the schedule just makes the start reliable.
- The optional ChatGPT repeat was **skipped** (no ChatGPT comparison or ChatGPT scheduling was done; all work was in Claude, with the fresh project thread as the proof).

## One prompt I changed, and why

In instruction 4 (the middle 80 run) I added to the prompt: *"Apply the confirmed correction in `step-07-month-end-setup/work/month-end/corrections.csv` (PAY-9037 pays INV-4220, confirmed by Ben on 2 November 2026); do not invent reminder wording if approved templates are missing — mark it 'Needs a person'."* I changed it because `figures.csv` is the pre-correction snapshot and still shows INV-4220 open (the step 07/11 finding), and because Copperleaf's folder has no approved templates, so without the change the worker might have chased a paid invoice or made up template text.

## Hours

About 5.5 hours (reading chapter 3, one-line run, first-10, reminder run and checks, final-10, Draft 2, proof, exam round).

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: chapter 3, The 10-80-10 Operating Rhythm — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 90% |
| Domain 2: Output Evaluation and Quality Control | 90% |
| Domain 3: Capability, Model, and Context Selection | 80% |
| Domain 4: Workflow Design and Integration | 95% |
| Domain 5: Configuration and Knowledge Management | 85% |
| Domain 6: Responsible Use, Data Protection, and Governance | 85% |

All domains are 70 percent or better, so no sections need re-reading. I will still re-read "The three failures" and "Schedule the rhythm in your own app" before the exam.

## Reflection

**What did I learn?** I learned that the 10-80-10 rhythm is a habit of deciding intent, scope, authority and the review contract before the worker starts, watching only for a reason to stop during the work, and reviewing the evidence and fixing problems at their source at the end — not a timesheet.

**What was hard, and how did I get past it?** Naming where a problem came from was hard: the paid invoice INV-4220 and the missing templates looked like list errors, but they came from the inputs and setup. Writing `first-10.md` before running, then checking each R1–R7 and tracing each problem to its source (the brief, the inputs, or the worker), made the fix land in the right place.

**What will I learn next on my own?** Next I will learn the architecture of an AI Worker — how its parts, memory, tools and channels fit together in one picture.
