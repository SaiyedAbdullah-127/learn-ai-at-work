Made by: a fresh Claude chat outside the project (ChatGPT was not used), with `goal.md`, `bank-summary.md`, `figures.csv` and the policy attached.

Prompt used:

```text
You are a second reviewer, independent of the AI that wrote and graded this. Read goal.md and bank-summary.md. List anything that is wrong, unclear, missing or not supported by figures.csv or the policy. For each point, quote the line, say what is wrong and how sure you are. Don't rewrite the summary.
```

# Second opinion — review points and what I did with each

**1. "Customers owe 36,878.25 across 40 open invoices. Of this, 17,765.64 is overdue."**
*What it says:* It is not immediately clear whether the 1,084.06 disputed invoice is inside the 36,878.25 total while being outside the 17,765.64 overdue figure; a reader could add the overdue and disputed numbers and get a different total. *Surety:* high.
→ **Accepted.** The final summary keeps the disputed invoice on its own line and says explicitly: "is shown on its own line and is **not** counted in the overdue total", while the total still open (36,878.25) includes it. Checked: 17,765.64 + 18,028.55 + 1,084.06 = 36,878.25.

**2. "The largest customer balance is Harbourline Hotels Group (C001): 10,211.79, or 27.7% of the total still open."**
*What it says:* The percentage is correct if 10,211.79 is divided by 36,878.25, and the five open invoices and limit check are consistent with `figures.csv` and `customers.csv`. *Surety:* confirmed, no problem.
→ **Checked, not a problem.** 10,211.79 / 36,878.25 = 27.69%, rounds to 27.7%. Harbourline has 5 open invoices (INV-4141, 4161, 4193, 4207, 4238); limit 25,000, headroom 14,788.21.

**3. "No customer's open balance is over its credit limit."**
*What it says:* This is a strong claim about all customers; make sure it was tested against every open customer, not just the top five. *Surety:* medium — needs checking.
→ **Accepted.** Checked all 19 customers with open invoices against `customers.csv`: none exceeds its credit limit (closest is The Lantern Room, 6,484.91 against 7,000, still under). Kept in the final summary; added `customers.csv` to the Sources line.

**4. "INV-4141 (1,414.76), is 72 days overdue."**
*What it says:* Verify the days count from the due date (22 August 2026) to 2 November 2026, and that it is more than the 60-day hold threshold. *Surety:* confirmed by the reviewer.
→ **Checked, not a problem.** 22 Aug→31 Aug 9 days + Sep 30 + Oct 31 + 2 Nov = 72 days; §4.1 threshold is more than 60 days.

**5. "Payment terms: 30 days from the invoice date (§2.1); the standard changed from 45 to 30 days on 1 March 2026 (§2.2)."**
*What it says:* The 1 March 2026 change is in §2.2, but the old 45-day rule also appears in Appendix A; citing §2.2 is right, and the effective date in the header is supported. *Surety:* high.
→ **Checked, not a problem.** §2.1, §2.2 and the header (Approved 20 Feb 2026, Effective 1 March 2026, Version 4.0) confirm it.

**6. "It might help the bank if the summary also recommended a maximum overdraft size."**
*What it says:* A recommendation could make the summary more useful. *Surety:* low (the goal asks for a factual summary, not advice).
→ **Rejected.** The goal and Copperleaf's ask are for a one-page summary of what customers owe and what policy does; the figures do not support an overdraft recommendation. Adding one would fail Criterion 5 (no unsupported recommendation).

**7. "The summary does not name the largest single invoice; consider adding it."**
*What it says:* A bank might ask for the single largest invoice as well as the largest customer balance. *Surety:* low (not required by the goal).
→ **Accepted in part / removed for focus.** The reviewer noted it was optional. I checked the largest single invoice is Westgate's INV-4224 at 3,037.99 (15 days overdue), but kept the summary focused on the largest single exposure as the goal asks. No change to the summary.

**Final step:** I gave the accepted points to the writer thread and applied only those changes (clarified that total still open includes the disputed invoice while overdue does not; added the all-customer limit confirmation and `customers.csv` in Sources). I re-ran the fact-check after the change; all figures and claims still trace.
