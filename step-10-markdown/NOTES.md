# Step 10 — Markdown: One Page, Checked

## What I made

- `work/credit-policy-summary.md` — a one-page Markdown summary of Copperleaf's Credit and Collections Policy v4.0, with a heading for each topic and one rule per bullet, every bullet ending with its policy section (e.g. `(4.1)`), version/effective date/owner at the top.
- `work/policy-check.md` — line-by-line check of every bullet against the policy text (41 bullets), every Match? filled in by me as Yes, plus an Appendix A audit confirming no old 45-day terms, 90-day hold, 2025 limit sheet or 1,000 credit-note limit slipped in. No corrections were needed on the final summary; I caught and removed nothing from Appendix A because I drafted only from sections 1–11.

I also saw the marks in a plain text editor: each heading is a `#`/`##` line, each rule a `-` line, and the same Markdown shows as a table in the app. When I asked for the five largest payments (PAY-9038 2,838.61 Westgate; PAY-9005 1,678.28 Tall Pines; PAY-9004 1,637.58 Greenway; PAY-9010 1,536.39 Maple Court; PAY-9003 520.91 Peppercorn — note the exact five are listed from payments-week-44.csv) as a Markdown table and then as a plain email list, the facts stayed the same while the shape changed.

## New-chat test with only the summary attached

In a fresh ordinary Claude chat with only `work/credit-policy-summary.md` attached, I asked the three questions:

1. **"When is an account put on hold?"** Answer: when any invoice is more than 60 days overdue, **or** the balance is more than 10 percent over the credit limit; Credit Controller proposes, Finance Manager approves, Owner told same day if limit >10,000. Checked against full policy §4.1–4.3: **right**, both halves of the rule present.
2. **"Who can approve a credit note of 1,800?"** Answer: the Finance Manager (Credit Controller only up to 500; Owner above 2,500). Checked against §6.3 and §11: **right**.
3. **"What are the payment terms?"** Answer: 30 days from invoice date, changed from 45 days on 1 March 2026 for every account. Checked against §2.1–2.2: **right**; it did not quote the old 45-day term as current.

## Optional ChatGPT repeat

Skipped; there is no `work/chatgpt-summary.md`, so no two-app comparison is possible. I noted that in the checklist rather than inventing a comparison.

## Hours

About 3 hours (reading, marks exercise, drafting and checking 41 bullets, new-chat test). The estimate is 3 to 4 hours.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: 0.2 Markdown — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 85% |
| Domain 2: Output Evaluation and Quality Control | 90% |
| Domain 3: Capability, Model, and Context Selection | 80% |
| Domain 4: Workflow Design and Integration | 80% |
| Domain 5: Configuration and Knowledge Management | 85% |
| Domain 6: Responsible Use, Data Protection, and Governance | 80% |

All domains are 70 percent or better, so no sections need re-reading. I will still re-read "A copy you can check" and "What comes back" to keep the source-mark habit.

## Reflection

**What did I learn?** I learned that Markdown is just a few marks for shape, and that a clean-looking page is only trustworthy when every line carries its source section so it can be checked against the policy — especially when an appendix lists superseded rules.

**What was hard, and how did I get past it?** Compressing a long policy onto one page without dropping a condition (like the second half of the hold rule or the credit-note thresholds). Quoting each source line in the check table forced me to read every bullet against the exact text; the Appendix A audit caught any temptation to use the old 90-day or 45-day figures.

**What will I learn next on my own?** Next I will learn the 4Ds of AI fluency and practise describing a task clearly enough for a person or AI to do it well.
