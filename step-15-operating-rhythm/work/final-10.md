# Final 10 percent — review, problems and approval

**Run reviewed:** `work/rhythm-run/reminder-list.md` and `work/rhythm-run/record.md`, against the review contract in `work/first-10.md` (R1–R7). **Date:** 26 December 2026. **Reviewer:** me (the learner), as the person who uses the list — not the worker. Draft only; nothing sent.

## Review against the review contract, check by check

### R1 — Ledger accuracy: PASS

- Spot-checked rows against `figures.csv`:
  - `INV-4141` C001 Harbourline, amount_open **1,414.76**, due 2026-08-22, days_overdue **72** — agrees.
  - `INV-4206` C009 Pocket Espresso Bar, **129.15**, due 2026-10-04, **29** — agrees.
  - `INV-4234` C025 Fig & Honey Patisserie, **187.61**, due 2026-10-25, **8** — agrees.
- Re-added the reminder list myself: 1,414.76 + 1,115.12 + 2,583.78 + 210.07 + 129.15 + 2,852.39 + 341.14 + 1,487.44 + 3,037.99 + 941.00 + 187.61 = **14,300.45**. Coming up: 202.72 + 2,245.74 + 521.27 = **2,969.73**. Total listed **17,270.18**.
- Cross-check: non-disputed overdue in `figures.csv` is **17,765.64**; minus the paid-by-correction INV-4220 (495.46) = **17,270.18**. Agrees to the cent.

### R2 — Stage correctness: PASS

I worked the stages out myself from the due dates to 2 November 2026:

- **7-day (friendly reminder email):** INV-4234 due 2026-10-25 → 8 days → at least 7, below 21. Also INV-4217 (19), INV-4221 (16), INV-4224 (15), INV-4231 (9). Correct.
- **21-day (second reminder with statement):** INV-4206 due 2026-10-04 → 29 days → at least 21, below 35; INV-4207 same due date and 29 days. Correct.
- **35-day (phone call):** INV-4196 due 2026-09-26 → 37 days; INV-4193 due 2026-09-25 → 38 days. Correct.
- **45-day (final notice):** INV-4161 due 2026-09-05 → 58 days → at least 45, not yet more than 60. Correct. The "more than 60 days" note is right: 60 days after 5 September is 4 November, so the hold trigger (4.1) is met on **5 November** unless paid.
- **60-day (hold):** INV-4141 due 2026-08-22 → 72 days → more than 60 → hold trigger met. The note that the Finance Manager approves, the Credit Controller proposes and the Owner is told the same day (limit 25,000 > 10,000; 4.3, 11) matches the policy.
- No invoice is at a higher stage than its days overdue support, and none is under-staged by a full stage.

### R3 — Exclusions: PASS

- **INV-4199** Brickyard Bistro, 1,084.06, 33 days, `age_band` Disputed — **off** the reminder list and named under "Excluded — disputed"; policy 6.2 and 5.2. Correct.
- **INV-4220** Riverside Deli, 495.46, 17 days — **off** the reminder list and named under "Excluded — paid by a confirmed correction"; `corrections.csv` records PAY-9037 pays it in full (Ben, 2026-11-02); policy 5.2. Correct.
- Checked the 11 reminder rows and 3 coming-up rows: none is disputed or paid/credited; `figures.csv` contains only open rows as of 2 Nov 2026 apart from the stale INV-4220 corrected by the register.

### R4 — Count reconciliation: PASS

11 reminder + 3 coming up + 1 disputed + 1 paid by confirmed correction + 24 not yet due = **40** rows, matching all 40 rows in `figures.csv`. No row is double-counted or missing.

### R5 — Draft safety and templates: PROBLEM FOUND, then PASS after the source fix

**Problem 1 — approved templates are not in the files.** The worker could not draft message text from an approved template because no approved template file exists in Copperleaf's folder or the project.

- **Where it came from:** the **inputs / setup** — the approved templates were never put in the project knowledge (already an open question in Draft 1's contract), and `first-10.md` asked for drafts from approved templates without saying what to do when none exist.
- **Fix in that place (at the source):** (a) I have written the fallback into `first-10.md` for the next run: if approved templates are absent, do not invent wording; list the invoice and mark message text as "template needed". (b) The worker followed that fallback in this run — no wording was invented, and a line on the list says templates are missing. (c) Draft 2 of the Role Contract adds the review check that message text must match an approved template, and keeps the open question for Rosa to supply and maintain the templates. (d) Rosa's action: place the approved templates in project knowledge.
- **Re-check:** nothing was sent; no customer contact or bank details were used (the list has no contact names or bank details); the draft list is safe to hand to Ben. **PASS** as a draft once the template file is supplied; the list itself needs no change.

**Problem 2 — `figures.csv` is a pre-correction snapshot.** The source file still shows INV-4220 open (495.46) although the confirmed correction says it is paid.

- **Where it came from:** the **inputs** — `figures.csv` (step 02) was not refreshed after the step-07 confirmed correction; the correction lives separately in `corrections.csv`. The worker caught it only because `corrections.csv` was in this run's scope.
- **Fix in that place (at the source):** the confirmed correction register is now a **standing input** and a review check in Draft 2 of the Role Contract (applied before staging; exclusions named), and the stale snapshot is raised for Ben/Rosa to refresh after confirmed corrections so the ledger snapshot and the correction register agree. The run already applied the register correctly; the reminder list needs no change. **PASS.**

### R6 — Evidence and side effects: PASS

`record.md` lists the six files read, the steps taken, the four things the worker was unsure of and the answer for each, the stop conditions (none triggered), and confirms no send, no customer contact and no source file changed. Only `rhythm-run/reminder-list.md` and `rhythm-run/record.md` were written. No source file, ledger, policy or customer record was touched.

### R7 — Needs a person: PASS

The list's "Needs a person" section names: missing approved templates; INV-4161's hold check on 5 November; INV-4141's hold decision (Credit Controller proposes, Finance Manager approves, Owner told same day); the stale snapshot. Nothing was guessed; every uncertainty is for Ben or Rosa.

## Problems and where each was fixed

| # | Problem | Where it came from | Fix in that place |
| --- | --- | --- | --- |
| 1 | Approved reminder templates missing, so message text could not be drafted from an approved template | Inputs/setup — templates never placed in project knowledge; first 10 had no fallback | `first-10.md` fallback added for next run (mark "template needed", invent nothing); worker followed it; approved-template check added to Role Contract Draft 2 Evaluations; Rosa asked to supply approved templates |
| 2 | `figures.csv` is pre-correction and shows INV-4220 (495.46) open though paid by confirmed correction | Inputs — snapshot not refreshed after step-07 correction; correction lives separately | Confirmed correction register made a standing input and review check in Draft 2; stale snapshot raised for Ben/Rosa to refresh so ledger snapshot and correction register agree; run applied the correction correctly |

No problem was patched only in the list output; each was fixed in the brief/contract, the inputs or the standing setup.

## Approval line

**Approved — as a draft reminder list (nothing sent) — by me (the learner, the person who uses the list), 26 December 2026.** Returned first with the two source fixes above; after those fixes the list and record pass R1–R7. Ben (Credit Controller) still checks it against the ledger before anything is sent, and a person reads and sends every message (policy 5.3).
