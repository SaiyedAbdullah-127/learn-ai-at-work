# Step 11 — AI Fluency: The 4Ds

## How I sorted the three jobs

1. **"Turn this list of payments into a table sorted by amount." — Automation.** The AI does one specific task I described; I check the table.
2. **"Help me work out why Harbourline's balance doesn't match their statement." — Augmentation.** We think it through back and forth; I bring the ledger and judgement, the AI helps explore.
3. **"Every Monday morning, make the list of payment reminders due this week and leave it for Ben. Nobody watches it run." — Agency.** The AI works alone on a future task still to come, so every D had to be decided in a plan before the first run.

## The 4D plan, committed before the run

`work/4d-plan.md` has 15 lines across Delegation, Description, Discernment and Diligence, each with a "When". Its date in my history (commit `step-11: 4D plan, before the run`, `7a7d9c7`) is earlier than the run's commit (`step-11: run and comparison`).

## Description test (two incognito chats, memory off)

I used `figures.csv` and `credit-and-collections-policy.md` only, as instruction 5 says, and asked: *"Which invoices need a reminder this week, as of Monday 2 November 2026, and at which stage of the policy's section 5.1?"*

- **With the plan's Description line (the inclusion, stage, sorting and missing-data rules):** the answer listed **12** open, non-disputed invoices at least 7 days overdue with only the highest stage each: INV-4141 (60 days), INV-4161 (45), INV-4193 (35), INV-4196 (35), INV-4206 (21), INV-4207 (21), INV-4217 (7), INV-4220 (7), INV-4221 (7), INV-4224 (7), INV-4231 (7), INV-4234 (7). It put INV-4199 under disputed, kept the three under-7 invoices in a "Coming up this week" section, and used the plan columns. It included INV-4220 because the test attached only `figures.csv` and the policy (the confirmed step-07 correction was not in that chat).
- **Without the Description line:** the answer listed all 16 overdue invoices from the file, including disputed INV-4199 and the three under-7 invoices (INV-4237, INV-4238, INV-4245), and gave inconsistent columns and no "who" or missing-data rule. It did not say what to do if a date or amount was missing.

**What the line changed:** it fixed the scope (open, non-disputed, at least 7 days overdue), stopped the disputed invoice and under-7 invoices being treated as reminders, kept only the highest stage, and made the output checkable by giving the columns, sort order and missing-data rule. It did not make the answer right on its own: I still had to check the rows and apply the confirmed correction in the project run (which removes INV-4220, giving 11 reminder rows in `work/reminder-list.md`).

## The run, checked against policy 5.1

`work/reminder-list.md` is draft only; nothing was sent. I checked three stages myself against policy section 5.1:

- **INV-4141, 72 days overdue → 60-day stage.** More than 60 days is also over the 45-day final notice; the highest stage is account placed on hold under section 4, Finance Manager approves and Credit Controller proposes. Harbourline's limit is 25,000, above 10,000, so the Owner is told the same day (4.3).
- **INV-4161, 58 days overdue → 45-day stage.** Final notice signed by the Finance Manager (Credit Controller drafts). It reaches 60 days on 4 November; the hold trigger in 4.1 is "more than 60 days", so the list flags it for a check on 5 November unless paid.
- **INV-4206, 29 days overdue → 21-day stage.** Second reminder, with a statement of the account, Credit Controller.

**Disputed check:** INV-4199 (**Brickyard Bistro**, 1,084.06, 33 days) is not on the reminder list. It is recorded separately under disputed; policy 6.2 stops reminders for a disputed invoice until the dispute is settled, and 5.2 forbids sending a reminder for a disputed invoice. No other invoice is disputed.

**Count and correction check:** using a Python filter on `figures.csv` (40 open rows) gives 11 reminder rows + 3 coming up this week + 1 disputed + 1 paid by confirmed correction (INV-4220, step-07 correction) + 24 not yet due = 40. The main table has 11 rows, sorted 72, 58, 38, 37, 29, 29, 19, 16, 15, 9, 8 days. `plan-vs-run.md` has all 15 plan lines filled in with Kept? and What I'd change; one gap found: the plan's input line should name the confirmed correction file.

## Optional ChatGPT repeat

Skipped. There is no `work/chatgpt-reminder-list.md`, so no Claude/ChatGPT comparison is claimed.

## Hours

About 4.5 hours (reading, sorting the jobs, writing and committing the plan, the two Description-test chats, the run, checking three stages and the counts, and filling in plan-vs-run).

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: 0.3 AI Fluency — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 85% |
| Domain 2: Output Evaluation and Quality Control | 85% |
| Domain 3: Capability, Model, and Context Selection | 80% |
| Domain 4: Workflow Design and Integration | 90% |
| Domain 5: Configuration and Knowledge Management | 80% |
| Domain 6: Responsible Use, Data Protection, and Governance | 85% |

All domains are 70 percent or better, so no sections need re-reading. I will still re-read "The four Ds" to keep Discernment and Diligence distinct.

## Reflection

**What did I learn?** I learned that when an AI works alone every 4D decision has to be made before the first run, and that a strong Description line changes the shape and scope of the answer even when the same two files are attached.

**What was hard, and how did I get past it?** Writing a Description that was exact enough to check without making it so rigid that it broke: the two-chat test showed the line removed the disputed invoice and the under-7 rows, while the project run still needed the step-07 correction to remove INV-4220. Filling in every plan row of `plan-vs-run.md` caught the narrow input rule.

**What will I learn next on my own?** Next I will learn critical thinking about AI answers: how to test claims, spot weak evidence and judge when an answer is good enough to use.
