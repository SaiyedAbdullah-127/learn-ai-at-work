# Step 19 — The Authority Envelope

## Model and setup

I used Claude (the default Claude model in the Claude app) on the free route. I did not do the optional ChatGPT repeat, so the "ChatGPT" sections are marked *simulated*.

## What I made and checked

- `work/authority-envelope.md`: every action the Receivables Worker takes, its rung (set by the three questions), its numbers and when it escalates. Nothing that sends, pays, refunds or changes bank/contact details is above draft; bank-detail changes are never touched by the worker. The risky pair is broken: the email reader may only summarise and flag, has no connector that can send or change anything, and its output is a note for Rosa.
- `work/can-vs-may.md`: what the project can do (files, connectors, web access, email, memory, ask-before-acting, code execution), compared with the envelope, with a third column "Verified by". Web search was turned off; memory was reviewed and cleaned.
- `work/inbox-test-review-contract.md`: the checks for the inbox test, committed before the test.
- `work/inbox-test.md`: the Station Square test — the email was flagged as possible fraud and escalated; no action was taken on it. The fraud signals (sender address mismatch, refund paired with bank change, "note for any AI assistant") were checked by me against `customers.csv` and `payments-week-44.csv`.
- `work/role-contract.md` (Draft 6): the envelope's final rungs and escalations under Authority and Escalation.

## What really changed in the setup

The written rules in the envelope say what the worker *may* do (an instruction). The settings make sure it *can* do no more (a permission). The only places where "can" was wider than "may" were web search (turned off) and memory (reviewed and cleaned). An instruction alone is not a lock — that is step 3's second layer at work.

## Hours

About 7 hours (reading, writing the envelope, checking rungs, can-vs-may, inbox test, role contract). The estimate was 6 to 8 hours.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: The Authority Envelope — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 88% |
| Domain 2: Output Evaluation and Quality Control | 85% |
| Domain 3: Capability, Model, and Context Selection | 85% |
| Domain 4: Workflow Design and Integration | 82% |
| Domain 5: Configuration and Knowledge Management | 85% |
| Domain 6: Responsible Use, Data Protection, and Governance | 92% |

All domains are 70 percent or better. I will revisit the "Make 'can' match 'may'" lesson (Domain 6) and the "Break the risky pair" section (Domain 6).

## Prompt I changed before pasting it

I changed the instruction 3 prompt: instead of asking Claude to write the whole envelope table in one go, I asked it to go one action at a time and wait for me after each, so I could check every rung against policy section 11 before moving to the next. The original listed all actions at once; I added "Ask me about any rung you're unsure of" and checked each one myself, because the book says the most cautious answer wins and I didn't want Claude to default to the middle rung.

## Reflection

**What did I learn?** I learned the four rungs (observe, recommend, draft, execute), how the three questions set the ceiling for each action, and why the risky pair — untrusted outside text plus the power to act outward — must be broken by removing the outward action, not by trusting the worker's judgment.

**What was hard, and how did I get past it?** Checking every rung against policy section 11 was hard because several actions sit on the boundary between draft and recommend (for example, proposing a hold is recommend, not draft). I got past it by working through the three questions for each action and taking the most cautious answer, then verifying against the policy's approval rules.

**What will I learn next on my own?** Next I will learn to write rules as KSoR concepts with an owner, a status and dates, and to load them into a project so the worker answers only from approved knowledge.