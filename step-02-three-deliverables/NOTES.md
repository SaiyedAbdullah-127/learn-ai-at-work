# Step 02 — One Job, Three Deliverables

## Where the work is saved

All four files were saved in this step's folder, `step-02-three-deliverables/work/claude/`:

- `figures.csv` — the one set of checked figures: 40 open invoices as of Monday 2 November 2026, with customer, invoice date, due date, amount open, days overdue and age band.
- `aged-receivables.xlsx` — two sheets: **Invoices** (40 rows, filter on the header, sorted oldest first by days overdue, with all columns) and **Summary** (band totals and counts by formula, total still open in **B12**, overdue total in **B13**, check cells **B14–B15**, and a formula-driven customer table with oldest days overdue).
- `overdue-memo.docx` — one-page memo to Amira (copy for Rosa) dated 2 November 2026, with the headline figures, the accounts with an invoice more than 30 days overdue, the disputed invoice on its own line, and the decisions marked for Rosa and the Credit Controller.
- `monday-slides.pptx` — five slides: title and report date; total owed and overdue; age-band bar chart; five largest balances; decisions for this week. Slides 2–5 carry the source file and date footer.

Claude saved these files into the project folder at the paths I asked for. I opened each one (Excel/Word/PowerPoint formats) and read it back to confirm it opens and contains the figures. Optional ChatGPT repeat was not done, so there is no `work/chatgpt/` comparison; optional paid-plan connector/dashboard was not done (free route).

## What I made and checked

- Settled the figures first, applying matched week-44 payments and the three resolved exceptions: PAY-9035 part payment 50.49 to INV-4247; PAY-9036 281.05 to INV-4242 (120.00 held unallocated); PAY-9038 2,838.61 split to INV-4197 1,395.69 and INV-4256 1,442.92 as verified against the Westgate remittance. Riverside's 495.46 (PAY-9037) and the other unresolved/unallocated amounts (total **2,413.22**) stay unapplied. This is the "Riverside held" basis in the step's answer key.
- Totals as of 2 November 2026: not yet due 18,028.55; 1–30 days 12,441.91; 31–60 days 3,908.97; 61–90 days 1,414.76; over 90 days 0.00; disputed (INV-4199, own line) 1,084.06; **total still open 36,878.25**; **overdue 1–90 days 17,765.64**.
- Hand checks (see `work/my-checks.md`): added the 40 amounts, worked out three ages from due dates, confirmed matched payments removed, confirmed disputed invoice excluded, confirmed the sheet uses formulas (SUMIF, SUM, COUNTIF, MAXIFS), confirmed all three deliverables agree, and checked every memo policy citation against v4.0 (§4.1, §4.3, §4.4, §5.1–5.3, §6.1–6.2, §7.1, §11). The memo passed 3 review rounds (8 → 9 → 9.5/10) plus an independent second-AI review (9/10) — see `work/memo-rounds.md`.

## Hours

About 7 hours (reading, building the three deliverables, review rounds, hand checks). The estimate was 6 to 8 hours.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: Build Something — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 90% |
| Domain 2: Output Evaluation and Quality Control | 85% |
| Domain 3: Capability, Model, and Context Selection | 85% |
| Domain 4: Workflow Design and Integration | 80% |
| Domain 5: Configuration and Knowledge Management | 85% |
| Domain 6: Responsible Use, Data Protection, and Governance | 90% |

All domains are 70 percent or better, so no sections need re-reading. Sections I found hardest and will review anyway: Where your work is saved (Domain 5), Data and connectors (Domains 3 and 5), and One job, three deliverables (Domains 1 and 2).

## Reflection

**What did I learn?** I learned that one set of figures must drive the sheet, memo and slides, and that a spreadsheet total should be a formula I can click and check, not a typed number.

**What was hard, and how did I get past it?** It was hard to keep the week-44 exceptions straight; I wrote each applied and held amount into `my-checks.md`, and the review rounds caught Westgate staying in the over-30-days list after its invoice was settled.

**What will I learn next on my own?** I will learn how to put a safe desk around this work — the instructions and limits that keep an AI helper from acting on its own — in the next step.
