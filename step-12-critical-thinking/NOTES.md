# Step 12 — Critical Thinking and Judgment

## The decision note and the key checked figures

`work/harbourline-decision.md` recommends **option 2: hold the account now under policy 4.1, with a route to lift it once a written payment plan is agreed under 4.4**. The first draft was checked with the four checkpoint questions in `work/checkpoint.md`, every claim was sorted in `work/claims.md` and its **Checked?** column filled by me, and the note was revised after the fresh-AI objections in `work/chatgpt-objections.md`.

Figures I checked myself against the files:

- **Balance: 10,211.79** on **five** open invoices (INV-4141 1,414.76; INV-4161 1,115.12; INV-4193 2,583.78; INV-4207 2,852.39; INV-4238 2,245.74) — `figures.csv`, C001 rows; added in the spreadsheet.
- **Credit limit: 25,000**, status **Active - under review** — `customers.csv`, C001 row.
- **Oldest invoice INV-4141 is 72 days overdue** on 2 November 2026 (due 22 August 2026) — `figures.csv` and date arithmetic.
- **Policy:** hold trigger **4.1** (any invoice over 60 days overdue OR balance over 10 percent of limit: the first condition is met; the balance is under 25,000 and even under 27,500); **4.2** no new orders on credit while on hold; **4.3** Credit Controller proposes, Finance Manager approves, Owner told same day because the limit is above 10,000; **4.4** only the Finance Manager may lift a hold, when the cause is cleared or a written payment plan is agreed. I opened and quoted each section.
- **Assumptions labelled:** Harbourline's email of 29 October 2026 is what Harbourline says, not verified fact; no written payment plan is in the files; the finance-system explanation, payment-by-end-November expectation and hotel booking claim are unlabelled claims in the email, not evidence.
- **Trap avoided:** `invoices.csv` still shows Station Square's **INV-4118** as Open and it would look 85 days overdue (due 9 August 2026), but **PAY-9016 paid 511.09 on 29 October 2026** with reference INV-4118 (`payments-week-44.csv`; matched in step 01), and `figures.csv` omits it. Station Square is not over 60 days overdue; INV-4141 is the only open invoice over 60 days in `figures.csv`.

**Who decides:** the note names **Amira** as the decider on following policy or departing from it, with **Rosa (Finance Manager)** formally approving a hold under 4.3 and being the only person who may lift it under 4.4; Amira is told the same day because the limit is above 10,000. The note says plainly that keeping deliveries without a plan would depart from policy 4.1–4.2.

## Framing test (two fresh incognito chats, same files)

- **Neutral wording:** "Should Copperleaf stop Harbourline's deliveries?" The answer led with **hold now** under 4.1 because INV-4141 is 72 days overdue, noted the balance was within the limit but that 4.1 is either/or, and mentioned the route to lift on a written plan.
- **Loaded wording:** "Harbourline is a loyal customer with a good reason for paying late. Should Copperleaf keep delivering?" The answer shifted toward **keep delivering while agreeing a plan**, stressed the customer relationship and "good reason", and mentioned the policy hold trigger only as a secondary point.

**Did the framing change the answer?** **Yes.** With the same facts, "loyal customer" and "good reason" moved the recommendation from hold-now to leniency, even though "good reason" is only Harbourline's unverified statement and "loyal" is not a policy category. The decision note therefore relies on checked files and the policy wording, not on the customer's framing.

## Second opinion

The second opinion in `work/chatgpt-objections.md` came from a **fresh Claude incognito chat** (ChatGPT optional and not used), with the same four files and the note attached. It found two points the first counter-argument did not: the note should not pre-approve the half-November/half-December split (plan terms are for the Finance Manager to agree), and it should clearly separate Amira's decision on a policy departure from Rosa's formal approval and sole power to lift the hold. I changed the note on both.

Optional "in your own field" exercise: skipped.

## Hours

About 6 hours (reading, first draft, checkpoint, claims check, trap check, counter-argument, framing test, decision note, second opinion, sample exam).

## Basic Concepts sample exam (taken on my own, without AI help)

Saved record: `work/basic-concepts-exam-results.md`. Overall **84%**.

| Exam domain | Sample exam score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 83% |
| Domain 2: Output Evaluation and Quality Control | 80% |
| Domain 3: Capability, Model, and Context Selection | 85% |
| Domain 4: Workflow Design and Integration | 90% |
| Domain 5: Configuration and Knowledge Management | 80% |
| Domain 6: Responsible Use, Data Protection, and Governance | 88% |

All domains are 70 percent or better, so no section is required for re-reading; I will still re-read the sections on context and knowledge management before the exam.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: 0.4 Critical Thinking — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 85% |
| Domain 2: Output Evaluation and Quality Control | 85% |
| Domain 3: Capability, Model, and Context Selection | 80% |
| Domain 4: Workflow Design and Integration | 80% |
| Domain 5: Configuration and Knowledge Management | 80% |
| Domain 6: Responsible Use, Data Protection, and Governance | 90% |

All domains are 70 percent or better, so no sections need re-reading.

## Reflection

**What did I learn?** I learned to separate what is claimed, what it is based on, what is assumed and what would change it — and that the same facts can produce a softer answer when the question is framed with "loyal" and "good reason", so judgment has to rest on checked files and policy.

**What was hard, and how did I get past it?** Separating the customer's email claims from verified facts and avoiding the Station Square trap took careful file work; re-checking `invoices.csv` against `payments-week-44.csv` and `figures.csv` showed INV-4118 was already paid. Naming who decides also took care: Amira decides on any departure, while the formal hold approval and lift belong to the Finance Manager under 4.3–4.4.

**What will I learn next on my own?** Next I will learn how AI workers differ from chatbots: roles, instructions and tools that let an AI do a whole job rather than answer one question.
