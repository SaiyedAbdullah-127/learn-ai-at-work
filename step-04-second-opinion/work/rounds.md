# Rounds — grading the bank summary against `goal.md`

Writer thread: `Step 04 writer`. Reviewer thread: `Step 04 reviewer` (graded only; did not edit the summary). Grades: 1 = not yet, 2 = meets, 3 = exceeds. Stop when every criterion is at least 2, or after three rounds. Three rounds were run; the summary reached 3 on every criterion in round 3 and the rounds stopped.

| Criterion | Round 1 | Round 2 | Round 3 |
| --- | ---: | ---: | ---: |
| 1. Headline figures and age bands | 2 | 3 | 3 |
| 2. Largest single exposure | 1 | 3 | 3 |
| 3. What the policy does about late accounts | 2 | 3 | 3 |
| 4. Bank-ready accuracy and traceability | 2 | 2 | 3 |
| 5. Fitness for the reader and the decision | 2 | 2 | 3 |
| **Failed criteria (any 1)** | **Criterion 2** | none | none |

## Round 1

Reviewer grades and evidence, quoting the draft:

- **Criterion 1 — 2.** "Customers owe 36,878.25 across 40 open invoices. 17,765.64 is overdue." Bands are listed, but the draft says only "Disputed: 1,084.06" without saying it is excluded from overdue. Meets, not yet exceeds.
- **Criterion 2 — 1 (fails).** The draft names "the largest single invoice, INV-4224 at 3,037.99" instead of the largest customer exposure, and does not compare any balance with its credit limit. Not yet.
- **Criterion 3 — 2.** Lists the 7/21/35/45/60-day schedule, but does not cite §4.1 for the hold trigger, §4.3–4.4 for who approves and lifts a hold, or §5.3 that no reminder is sent automatically.
- **Criterion 4 — 2.** Sources line names `figures.csv` but not the policy version or `customers.csv`.
- **Criterion 5 — 2.** One page and readable, but includes a sentence recommending "tightening collections next quarter" that no source supports.

**Three changes asked for (in order):**
1. Replace the largest-single-invoice sentence with the largest customer balance (Harbourline), compared with its credit limit from `customers.csv` (Criterion 2).
2. Say explicitly that disputed INV-4199 is on its own line and **not** counted in overdue, and that reminders stop while disputed (§6.2) (Criterion 1).
3. Add the hold trigger (§4.1), who approves and lifts a hold (§4.3–4.4), the automatic-send rule (§5.3), and the policy version and `customers.csv` in the Sources line (Criteria 3 and 4).

**What the writer changed:** only those three points. The unsupported "tightening collections next quarter" sentence was left for round 2.

## Round 2

Reviewer grades and evidence, quoting the draft:

- **Criterion 1 — 3.** The age table now shows the five bands, the overdue total, the disputed invoice on its own line and the grand total adding up; states the report date and that overdue is 1 to 90 days. Exceeds.
- **Criterion 2 — 3.** "Harbourline Hotels Group (C001): 10,211.79, or 27.7% of the total still open, across five open invoices… 14,788.21 within its 25,000 credit limit. Its oldest invoice, INV-4141 (1,414.76), is 72 days overdue." Correct and exceeds.
- **Criterion 3 — 3.** Reminder schedule with §5.1, hold rule §4.1, approvals §4.3–4.4, safeguards §5.2–5.3 all cited. Exceeds.
- **Criterion 4 — 2.** "We expect all overdue balances to be collected within 30 days" is not supported by any source. Sources line is complete. Meets but cannot exceed while an unsupported claim remains.
- **Criterion 5 — 2.** "We recommend the bank keeps the overdraft at its current level" is a recommendation the policy and figures do not support for a bank summary.

**Three changes asked for:**
1. Remove the unsupported collection-expectation sentence (Criterion 4).
2. Remove the overdraft recommendation; state only what the figures and policy support (Criterion 5).
3. Confirm across all open customers whether any balance is over its credit limit and, if none is, say so in the largest exposure section (Criteria 2 and 4).

**What the writer changed:** only those three. The writer calculated every open customer balance against `customers.csv`; none exceeds its limit, so the summary says "No customer's open balance is over its credit limit." The unsupported expectation and recommendation sentences were removed.

## Round 3

Reviewer grades and evidence:

- **Criterion 1 — 3.** "Total still open 36,878.25", "Overdue total (1 to 90 days) 17,765.64", disputed INV-4199 on its own line and "not counted in the overdue total." Correct and clear.
- **Criterion 2 — 3.** Harbourline 10,211.79 (27.7%), 14,788.21 within its 25,000 limit, INV-4141 72 days overdue, no customer over its limit. Correct.
- **Criterion 3 — 3.** All policy points cite the correct v4.0 sections; the current-position sentence ("eight customers have overdue invoices; Harbourline is the only customer with an invoice more than 60 days overdue") matches `figures.csv`.
- **Criterion 4 — 3.** Every figure traces to `figures.csv` or `customers.csv`; every policy claim cites its section; Sources line names both files and policy version 4.0. No unsupported claim remains.
- **Criterion 5 — 3.** One page, reads in under a minute, no recommendation beyond what the policy supports.

**Result:** every criterion is at least 2 (in fact 3). Rounds stopped after round 3. The second-opinion review and my fact-check (`work/chatgpt-review.md`, `work/fact-check.md`) were done after this, and only points accepted from them were applied before the final check.
