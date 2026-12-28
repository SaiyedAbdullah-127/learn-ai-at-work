# Step 13 — From Chatbots to AI Workers

## Answer to Amira: which jobs AI can really take today

- **Today, AI can take bounded chat/task work with the right files and a person checking the result:** looking up credit limits and policy terms, building the overdue spreadsheet, listing invoices due this week, explaining the Westgate remittance against the payment file, drafting the weekly reminder list/drafts, summarising a customer email, and running the checked month-end script. Each is a **chat** or **task** on the ladder, not a worker: it runs when a person starts it and its result is saved as a file. None is an **AI Worker** yet.
- **AI cannot take the decisions or actions the policy keeps for people:** a hold is proposed by the Credit Controller and approved by the Finance Manager, with the Owner told the same day above 10,000 (4.3); only the Finance Manager may lift a hold (4.4); credit notes follow the 500/2,500/above-2,500 bands (6.3); write-offs need two documented attempts and approval up to 250 by the Finance Manager, above by the Owner (7.1–7.2); bank/contact changes need a callback and Finance Manager approval (9.2–9.3); no reminder is sent automatically and a person sends every customer message (5.3); unallocated payments are never applied by guesswork (8.1); only the named people in section 11 approve.
- **What an AI Worker would add:** continuity across weeks, an execution environment that runs without someone watching, persistence of results and state, a defined role with limits and an owner, and a review contract. A good first candidate later would be the weekly reminder draft or month-end report — under a named owner and review contract — while every approval and send stays human.
- Full placement in `work/ladder.md`. No job is at the AI Worker rung today.

## One prompt I changed, and why

In **brief 3** I changed the word **"amount"** to **"the open amount (`amount_open`, the unpaid balance)"**. `figures.csv` shows INV-4247 as 50.50 open because it was part-paid, so asking for the original invoice amount would have given the wrong figure. Adding `amount_open` kept the due-this-week total right (50.50 + 818.52 = **869.02**). I also added "Use only that file" so the check could confirm the source.

## Checks on the five briefs (each checked twice)

Every brief has the check-prompt response and my own check in its file in `work/briefs/`. My own re-adds and source-row openings:

| Brief | Total re-added by me | Source row opened |
| --- | --- | --- |
| 01 credit limits | 30 limits = **198,500** | C001 in `customers.csv`: `credit_limit` 25,000 |
| 02 overdue sheet | overdue **17,765.64**, balances **22,009.87**, 8 customers | INV-4141 in `figures.csv`: C001, due 2026-08-22, 72 days, 1,414.76 |
| 03 due 2–6 Nov | 50.50 + 818.52 = **869.02** | INV-4247 (50.50, due 2026-11-04) and INV-4251 (818.52, due 2026-11-06) in `figures.csv` |
| 04 Westgate remittance | 1,395.69 + 1,442.92 = **2,838.61** | PAY-9038 in `payments-week-44.csv`; email `04-westgate-remittance.md` |
| 05 note for Rosa | re-added 869.02 and 2,838.61 | C001 limit 25,000; INV-4141 row; matches briefs 01–04 |

- **Brief 4 adds up to the cent:** PAY-9038 is 2,838.61; INV-4197 (1,395.69) + INV-4256 (1,442.92) = 2,838.61. The email is information only; a person confirms and applies (step 01 held it as "needs a person", policy 8.1/10.3).
- **Overdue sheet:** `work/briefs/02-overdue.xlsx` has 8 customers, excludes Brickyard's disputed INV-4199 per policy 6.2, and matches step 02 (22,009.87 balances; 17,765.64 overdue).

## Hand-off and where the work lives

- **Hand-off:** brief 3 was handed off on the **free route** in a fresh ordinary chat with the complete instruction and no other context, marked **simulated: not run unattended**. It ran on this computer (not cloud), took about 1 minute, changed only `work/hand-off-result.md`, sent nothing, and the result **matched brief 3 exactly** (INV-4247 50.50, INV-4251 818.52, total 869.02). No scheduled task or cloud branch was used.
- **Where it lives:** `work/where-it-lives.md` records the thread and file path for each brief. Fresh-thread check on 28 December 2026: an ordinary chat outside the project asked "What did we find in the five briefs?" could not recall anything; the saved files in `work/briefs/` were still there and held all five results. The files survived; the chat did not.
- **Announcement:** `work/announcement-for-amira.md` reads OpenAI's 22 December 2026 "ChatGPT for Financial Services gets smarter with GPT-6.3 Astra" announcement with the book's four questions. I opened and checked it; its benchmark is a vendor claim and it is an enterprise product for financial institutions, not a Copperleaf receivables worker.

## Optional ChatGPT repeat

Skipped. There is no ChatGPT comparison; all work and the check prompts were done in Claude.

## Hours

About 6.5 hours (reading, ladder, five briefs and their checks, workbook, where-it-lives and next-day check, hand-off, announcement note, exam round).

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: 1. From Chatbots to AI Workers — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 85% |
| Domain 2: Output Evaluation and Quality Control | 85% |
| Domain 3: Capability, Model, and Context Selection | 90% |
| Domain 4: Workflow Design and Integration | 90% |
| Domain 5: Configuration and Knowledge Management | 85% |
| Domain 6: Responsible Use, Data Protection, and Governance | 80% |

All domains are 70 percent or better, so no sections need re-reading. I will still re-read "Continuity, execution and persistence" and "The paradigm and the products" before the exam.

## Reflection

**What did I learn?** I learned that the same text box can lead to a search answer, a conversation, a one-off task or an ongoing worker, and that a worker needs continuity, an execution environment, persistence and an owner — none of which Copperleaf's current chat/task jobs have yet.

**What was hard, and how did I get past it?** Telling "task" from "worker" for jobs like the overdue sheet and reminder list, and keeping the hand-off honest on the free route (marked simulated, not called unattended). Writing the instructions so a fresh chat could do brief 3 alone, and comparing its result with brief 3, made the difference between a saved result and a remembered chat concrete.

**What will I learn next on my own?** Next I will learn the Role Contract: how to give an AI worker a clear role, owner, boundaries and review before it does recurring work.
