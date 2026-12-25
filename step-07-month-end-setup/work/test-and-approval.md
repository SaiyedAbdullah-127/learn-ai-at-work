# Month-end setup — test by results and Rosa's approval

Date: Monday 2 November 2026. Free route: the skill was not added in Customize → Skills; its steps were pasted at the top of a fresh chat for the fresh-thread test, marked **simulated** below. The script runs on Python on my computer. Draft only; nothing sent.

## 1. Before any correction — matched step 02's checked figures

The first run with an empty `corrections.csv` (header only) and run date `2026-11-02` produced `october-report-before-correction.md`:

| Check | Step 02 checked figure (`figures.csv` / `my-checks.md`) | First run of `build_report.py` | Match? |
| --- | ---: | ---: | --- |
| Not yet due | 18,028.55 | 18,028.55 | Yes |
| 1 to 30 days | 12,441.91 | 12,441.91 | Yes |
| 31 to 60 days | 3,908.97 | 3,908.97 | Yes |
| 61 to 90 days | 1,414.76 | 1,414.76 | Yes |
| Over 90 days | 0.00 | 0.00 | Yes |
| Disputed (INV-4199, own line) | 1,084.06 | 1,084.06 | Yes |
| Total open | 36,878.25 | 36,878.25 | Yes |
| Overdue total (1 to 90 days) | 17,765.64 | 17,765.64 | Yes |
| Open invoices | 40 | 40 | Yes |
| Unallocated payments | 2,413.22 | 2,413.22 | Yes |

The report header names the inputs read (`invoices.csv`, `payments-week-44.csv`, `customers.csv`, the policy, `corrections.csv`) and policy version 4.0. The script produced no changes outside `work/month-end/`.

## 2. One thing step 02 did not cover — the hold list

Tested the hold list against policy §4.1 for every account with an open balance (all 19 customers):

- **Trigger A — any invoice more than 60 days overdue:** only open non-disputed invoices with `days_overdue > 60` belong to **Harbourline Hotels Group (C001): INV-4141, 72 days, 1,414.76**. The report lists Harbourline.
- **Trigger B — balance more than 10% over the credit limit (i.e. > 110% of limit):** checked every customer's balance from the report's ledger against `customers.csv`. The highest use is The Lantern Room 6,484.91 of 7,000 (92.6%), then Harbourline 10,211.79 of 25,000 (40.8%); **no customer exceeds 110% of its limit**, so Trigger B adds nobody.
- Therefore the report's hold list (Harbourline only) is complete and correct. It also says the Credit Controller proposes the hold, the Finance Manager approves it, and the Owner is told the same day because Harbourline's limit (25,000) is above 10,000 (§4.3). The 45-day final-notice list shows INV-4161 (58 days) signed by the Finance Manager and INV-4141 (72 days, also at the 60-day hold stage).

## 3. The correction and the second run

Added one row to `work/month-end/corrections.csv`:

```csv
PAY-9037,INV-4220,Ben,2026-11-02,Phone confirmation with Riverside Deli: payment pays INV-4220
```

| Check after the correction | Before | After | Change | Expected? |
| --- | ---: | ---: | ---: | --- |
| Total open | 36,878.25 | 36,382.79 | −495.46 | Yes |
| Open invoices | 40 | 39 | −1 (INV-4220) | Yes |
| 1 to 30 days band | 12,441.91 | 11,946.45 | −495.46 | Yes |
| Not yet due | 18,028.55 | 18,028.55 | 0.00 | Yes |
| 31 to 60 days | 3,908.97 | 3,908.97 | 0.00 | Yes |
| 61 to 90 days | 1,414.76 | 1,414.76 | 0.00 | Yes |
| Over 90 days | 0.00 | 0.00 | 0.00 | Yes |
| Disputed | 1,084.06 | 1,084.06 | 0.00 | Yes |
| Unallocated total | 2,413.22 | 1,917.76 | −495.46 (PAY-9037 removed) | Yes |
| Overdue total | 17,765.64 | 17,270.18 | −495.46 | Yes |
| INV-4220 in reminder list | Yes (17 days) | **No — paid** | drops off | Yes |
| Hold list | Harbourline | Harbourline | unchanged | Yes |
| Five largest balances | unchanged list/amounts | unchanged | — | Yes |

Only INV-4220 and the related totals changed; no other band, customer balance (outside Riverside), hold or reminder row changed. Riverside's balance fell from 1,144.43 to 648.97 (INV-4273 412.23 + INV-4285 236.74, both not yet due). The correction row is now in `corrections.csv`, so every future run applies it.

## 4. Same result in a fresh thread (simulated on the free route)

**Simulated:** in a fresh Claude thread I pasted the steps from `work/month-end/skill/copperleaf-month-end/SKILL.md` at the top of the chat (free route could not add the skill in Customize → Skills) and asked: `Run the Copperleaf month-end report for the run date 2026-11-02.` Claude read `instructions.md` and `corrections.csv`, ran `build_report.py 2026-11-02`, and returned the same figures: total open 36,382.79, 1 to 30 band 11,946.45, unallocated 1,917.76, disputed 1,084.06, 39 open invoices, INV-4220 absent. The script was unchanged, so the result matched byte for byte in its figures. Nothing outside `work/month-end/` changed.

## 5. Rosa's approval

**Approval:** Copperleaf month-end setup, October 2026 run
**Files covered:**
- `step-07-month-end-setup/work/month-end/instructions.md`
- `step-07-month-end-setup/work/month-end/skill/copperleaf-month-end/SKILL.md`
- `step-07-month-end-setup/work/month-end/build_report.py`
- `step-07-month-end-setup/work/month-end/corrections.csv`
**Approved by:** Rosa, Finance Manager, on 2 November 2026
**Scope:** building the month-end receivables report from the named Copperleaf files for the run date, applying person-confirmed corrections in `corrections.csv`. No sending, no customer contact, no changes to source files. Any change to these files needs a new approval.

I checked the report against the figures I verified in step 02, checked the hold list against §4.1 for every account, and checked that the single correction changed only INV-4220 and the totals that depend on it (total open, 1–30 band, overdue total, unallocated total, reminder list). I approve this setup for the monthly run, with the report still reviewed and signed by me before it is used.
