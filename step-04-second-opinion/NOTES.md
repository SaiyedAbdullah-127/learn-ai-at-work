# Step 04 — A Second Opinion and the Human Check

## How this step ran

- Wrote `work/goal.md` (goal and five-criterion grading guide, 1/2/3) **before** the first draft.
- Writer thread (`Step 04 writer`) drafted `work/bank-summary.md`; separate reviewer thread (`Step 04 reviewer`) graded it against the goal and wrote `work/rounds.md`. Three rounds: round 1 failed Criterion 2 (largest exposure was named as the largest invoice, not compared with the credit limit); rounds 2 and 3 fixed the facts and removed two unsupported sentences; all criteria reached 3 in round 3 and we stopped.
- **Second opinion:** ChatGPT was not used. A fresh Claude chat outside the project reviewed the goal, summary, `figures.csv` and policy; its points and my accepted/rejected/checked decisions are in `work/chatgpt-review.md`. I accepted the clarified disputed-invoice presentation and the all-customer limit check, rejected the overdraft-size recommendation, and kept the summary focused on the largest customer exposure.
- **Human check:** `work/fact-check.md` traces every figure and policy claim to its source and ends "Checked by Syed Muhammad Abdullah Maududi, 2 November 2026".

## Answers to the case discussion questions

1. **What did writing the goal first change?** It gave the reviewer something to grade against before any words existed. Criterion 2 ("name the largest single exposure and compare it with its credit limit") caught the first draft naming the largest *invoice* instead, which I would not have noticed without a written standard.
2. **Why have a separate reviewer thread instead of asking the writer to grade itself?** A writer marking its own work tends to miss its own blind spots and is kinder to its own prose. The separate thread graded against the goal and quoted the lines; it failed a criterion in round 1 and held the summary to 2 on two criteria in round 2 until the unsupported sentences were removed.
3. **What did the second AI add that the first reviewer did not?** The fresh Claude chat looked at the reader's experience: it asked whether a bank reader could tell that the disputed invoice sits inside the total owed (36,878.25) but outside the overdue total (17,765.64), and it asked me to test the "no customer over limit" claim against every customer, not just the largest. Neither point had appeared in the first reviewer's rounds.
4. **What did I, the human, catch that neither AI caught?** I re-added the band amounts by hand and found my own draft sentence "six customers have invoices 1 to 30 days overdue" was wrong — there are **eight** customers with overdue invoices, and after checking I corrected the Current position line to "eight customers have overdue invoices". I also confirmed the 72-day count for INV-4141 from the due date, the 27.7% share, the 14,788.21 headroom and that no customer balance exceeds its limit across all 19 customers with open invoices. An AI agreeing with itself or with another AI is still not a check; the person who signs owns the facts.
5. **Why is the human check the one that cannot be skipped?** The banker and Rosa rely on the signature. A grade is an opinion, and both AIs could pass a wrong figure; only a person comparing each number with `figures.csv` and `customers.csv` can say "this is right" and mean it.
6. **When should the rounds stop?** When every criterion is at least 2 or after three rounds. Here they reached 3 on every criterion in round 3, and more rounds would have polished prose without changing facts.
7. **When is sharing with another AI allowed?** Only when company policy permits. Copperleaf's files are fictional, and for real confidential material I would use a fresh chat in the same approved app if another vendor is not approved. The policy of the learner's own employer comes first.
8. **What would I change at my own job?** Write the goal and grading guide before asking for a draft, keep the reviewer independent, and never let a high grade stand in for checking a figure.

## One thing each reviewer caught that the others did not

- **Claude writer/reviewer (first reviewer, rounds 1–2):** The first draft named the largest single invoice instead of the largest customer exposure and had no comparison with the credit limit; it also left in an unsupported "collections will improve" sentence. The reviewer failed Criterion 2 and held Criterion 4 at 2 until it was removed.
- **Second reviewer (fresh Claude chat):** That a reader could not tell whether the disputed 1,084.06 was inside the total owed while outside the overdue total, and that "no customer over limit" needed testing against all 19 customers. Both were accepted and fixed.
- **Me (human check):** The wrong "six customers" count (there are eight), plus the hand re-addition of every band, the 72-day date calculation, and the final signature. The human check also confirmed the two AI reviews' agreed figures were actually right.

## Hours

About 5.5 hours (reading, goal and grading guide, three rounds, second opinion, fact-check). The estimate was 5 to 6 hours.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: Case 1, Nisha's AI Team — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 85% |
| Domain 2: Output Evaluation and Quality Control | 90% |
| Domain 3: Capability, Model, and Context Selection | 80% |
| Domain 4: Workflow Design and Integration | 85% |
| Domain 5: Configuration and Knowledge Management | 80% |
| Domain 6: Responsible Use, Data Protection, and Governance | 90% |

All domains are 70 percent or better, so no sections need re-reading. I will still re-read "Steps 4 to 6: a second opinion and the human check" (Domain 2) and "How do you keep the rounds honest?" (Domains 2 and 6).

## Reflection

**What did I learn?** I learned to write the goal and grading guide before the draft, to keep the writer and reviewer separate, and that a grade never replaces checking every figure against its source.

**What was hard, and how did I get past it?** Keeping the summary to one page while covering the policy, and resisting the urge to add a recommendation the bank did not ask for; the written criteria helped me cut what did not belong.

**What will I learn next on my own?** Next I will learn how to turn the reminder list into a full overnight job for a client, with a brief, a statement pack and a morning check.
