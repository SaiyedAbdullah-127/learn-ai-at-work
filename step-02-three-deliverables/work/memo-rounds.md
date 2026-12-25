# Memo review rounds — Dr. Gilsdorf method

Work reviewed: `step-02-three-deliverables/work/claude/overdue-memo.docx` (and its figures against `work/claude/figures.csv`). A grade is an opinion, not a check: every figure and policy citation was still checked by me against the source files (see `work/my-checks.md`).

| Round | Reviewer | Grade | Failed checks found | Main changes made |
| --- | --- | --- | --- | --- |
| 1 | Claude (as Amira) | 8 / 10 | No failed figure check yet; two policy points unclear | Put total owed and overdue in the opening sentence; separated Rosa's hold decision from her final-notice signature |
| 2 | Claude (as Amira) | 9 / 10 | **One factual scope error caught:** Westgate was listed as having an invoice over 30 days overdue, but INV-4197 was settled by PAY-9038 and does not appear in `figures.csv`; also missing two 21-day reminders | Removed Westgate from the over-30-days accounts; added 21-day statement reminders for INV-4207 and INV-4206; added the "owner told same day because limit above 10,000" rule and "only Rosa lifts a hold" |
| 3 | Claude (as Amira) | 9.5 / 10 | No failed checks | Tightened wording, added the "no automatic send; a person sends" line and the sources line; kept to one page |
| Second AI | Independent review (fresh chat, same memo and `figures.csv`, no grades from round 1–3 shown) | 9 / 10 | No figure mismatches found | Suggestions below reviewed point by point |

## Round 1 (grade 8/10)

As Amira reading this on a Monday morning, the memo has the right facts and good policy citations, but the headline buries the number and the decision list mixes two different people's actions. The three changes that would raise the grade most, in order:

1. Lead with the total owed (36,878.25) and the overdue amount (17,765.64) in the first sentence, with the date.
2. Separate clearly what needs Rosa's **approval** (the hold) from what needs her **signature** (the 45-day final notice).
3. State plainly that the disputed INV-4199 is on its own line, excluded from the overdue bands, and must not be chased.

I agreed with all three and asked for changes 1 and 2 first, keeping every figure as it is in `figures.csv`.

## Round 2 (grade 9/10)

The opening is now clear and the decisions are separated. Three things still hold it back:

1. **Check the "more than 30 days overdue" list against `figures.csv`:** Westgate College Catering appears in the memo but its 1,395.69 invoice (INV-4197) was settled by the split of PAY-9038; its oldest remaining past-due invoice is 15 days, so Westgate does not belong in this list.
2. Add the two 21-day statement reminders that are now due for the accounts in scope (INV-4207 Harbourline and INV-4206 Pocket Espresso Bar).
3. Add the rule that the Owner is told the same day when a hold is for a customer whose limit is above 10,000 (§4.3), and that only the Finance Manager may lift a hold (§4.4).

I checked point 1 against `figures.csv` and the step-01 payment reasoning: it was right, and leaving Westgate in would have been a false statement about a customer. I approved all three changes.

## Round 3 (grade 9.5/10)

All checks pass: every figure matches `figures.csv`, every policy citation matches the current v4.0 policy, the decisions are named to the right role, and the memo fits on one page. No failed checks. I asked only for a tighter close: a line that no reminder is sent automatically (§5.3) and a short sources line. That was the last round; the grade had stopped rising.

## Second AI review (independent, fresh chat)

**Grade: 9/10. No figure in the memo disagrees with `figures.csv`.** The review listed what would most improve it:

- "Say explicitly that the disputed invoice is excluded from the overdue total rather than just 'shown on its own line'." — **Accepted:** the memo already says it is "not counted in the overdue total"; kept.
- "For each account over 30 days, give the full balance and the amount over 30 days so Amira can see materiality." — **Accepted:** both are in the memo headings (Harbourline 10,211.79 / 5,113.66; Pocket Espresso Bar 339.22 / 210.07).
- "Mention that no write-off is recommended yet because §7.1 requires at least two documented collection attempts." — **Accepted:** added to the decisions list.
- "Consider moving the policy section references to footnotes." — **Rejected:** Amira and Rosa need the section next to each action; footnotes would make the one-page memo harder to check.
- "Add a chart of the age bands." — **Rejected:** that belongs in the Monday slides (`monday-slides.pptx`), not in a one-page memo.

I pasted the review back and made only the approved changes; the checks were run again and all still pass.
