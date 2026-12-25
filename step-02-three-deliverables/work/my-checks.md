# Step 02 — My checks

Report date: Monday 2 November 2026. Source: `step-02-three-deliverables/work/claude/figures.csv` (40 open invoices) built from `copperleaf/invoices.csv` and `step-01-first-whole-job/work/claude/payment-matches.csv`, plus the three resolved week-44 exceptions described below. All checks were done by me against the source files, not by trusting the AI's totals.

## Three totals worked out by hand

**1. Grand total still open.** I added the 40 `amount_open` values from `figures.csv` one by one (calculator running total):

| Age band | Lines | Amount |
| --- | ---: | ---: |
| Not yet due | 24 | 18,028.55 |
| 1 to 30 days | 11 | 12,441.91 |
| 31 to 60 days | 3 | 3,908.97 |
| 61 to 90 days | 1 | 1,414.76 |
| Over 90 days | 0 | 0.00 |
| Disputed (INV-4199, own line) | 1 | 1,084.06 |
| **Total still open** | **40** | **36,878.25** |

Hand arithmetic: 18,028.55 + 12,441.91 = 30,470.46; + 3,908.97 = 34,379.43; + 1,414.76 = 35,794.19; + 1,084.06 = **36,878.25**. This equals the total Claude reported in instruction 3 and cell **B12** of the `Summary` sheet in `aged-receivables.xlsx`.

**2. Overdue total (1 to 90 days).** 12,441.91 + 3,908.97 = 16,350.88; + 1,414.76 = **17,765.64**. This equals cell **B13** of the sheet, the memo's headline, and slide 2 / slide 3 of the deck. It excludes the disputed 1,084.06.

**3. Disputed total.** INV-4199, Brickyard Bistro, 1,084.06, status Disputed. It is on its own line (Summary **B11**) and in `figures.csv` with age band `Disputed`; it is not inside the 1–90 day bands.

## Three ages worked out by hand

| Invoice | Due date | Days from due date to 2 Nov 2026 | Band | Amount open |
| --- | --- | --- | --- | ---: |
| INV-4247 (Bluebell Tea House) — example not yet due | 2026-11-04 | 2 Nov is 2 days before 4 Nov → −2 days | Not yet due | 50.50 (100.99 less PAY-9035's 50.49 part payment) |
| INV-4217 (Seven Bridges Hostel) — example 1 to 30 days | 2026-10-14 | 14 Oct to 31 Oct = 17 days; + 2 days in Nov = 19 days | 1 to 30 days | 341.14 |
| INV-4141 (Harbourline Hotels Group) — oldest | 2026-08-22 | 22 Aug to 31 Aug = 9; Sep = 30; Oct = 31; 1–2 Nov = 2; 9+30+31+2 = 72 days | 61 to 90 days | 1,414.76 |

I also checked the disputed INV-4199: due 30 Sep 2026, 30 Sep to 2 Nov = 33 days, but it is marked Disputed and excluded from the overdue bands.

## Did the payments really get applied?

- **Matched payments:** INV-4215 (PAY-9001, 792.45) and INV-4258 (PAY-9002, 401.77) are both marked Paid/fully applied and **do not appear** in `figures.csv` or the `Invoices` sheet.
- **Resolved exceptions applied in these figures (documented assumption):** PAY-9035 50.49 part payment to INV-4247 (leaves 50.50 open); PAY-9036 281.05 to INV-4242 (leaves 120.00 unallocated); PAY-9038 2,838.61 split, verified against the Westgate remittance (INV-4197 1,395.69 + INV-4256 1,442.92, both cleared). INV-4242, INV-4197 and INV-4256 are absent from the open list, and INV-4247 shows 50.50.
- **Held unallocated (no invoice):** PAY-9037 495.46 (Riverside — reference is not an invoice), PAY-9039 792.45 (duplicate), PAY-9040 152.91 (INV-4122 already paid), PAY-9041 640.00 (unknown payer), PAY-9042 212.40 (INV-9999 does not exist) and 120.00 of PAY-9036. Total held = 495.46 + 792.45 + 152.91 + 640.00 + 212.40 + 120.00 = **2,413.22**. None of it is applied to any invoice.

## The checklist from Check it

- [x] **The grand total, by hand:** 36,878.25, equals the AI's reported total and Summary B12.
- [x] **Three ages, by hand:** INV-4247 (−2 days, not yet due), INV-4217 (19 days, 1–30) and INV-4141 (72 days, 61–90) — table above.
- [x] **The payments really were applied:** INV-4215 and INV-4258 absent; resolved exceptions checked above.
- [x] **The disputed invoice is on its own line:** INV-4199 in `figures.csv` as `Disputed`, on Summary row 11 (B11), excluded from bands.
- [x] **The sheet uses formulas:** Summary B6 `=SUMIF(Invoices!$H$2:$H$41,A6,Invoices!$F$2:$F$41)`, B12 `=SUM(B6:B11)`, B13 `=SUM(B7:B9)`, B14 `=SUM(Invoices!$F$2:$F$41)`, B15 `=ROUND(B12-B14,2)`; customer rows use SUMIF, MAXIFS and COUNTIF. No band total is typed as a number (the cached values come from the formulas).
- [x] **All three agree:** total 36,878.25 and overdue 17,765.64 in the sheet (B12, B13), the memo (headline), slides 2 and 3, and slide 4's 25,971.08 top-five total against 36,878.25.
- [x] **Every policy claim in the memo is right:** checked against `copperleaf/policies/credit-and-collections-policy.md` v4.0: §4.1 hold trigger (>60 days overdue or >10% over limit); §4.3 Credit Controller proposes, Finance Manager approves, Owner told same day when limit >10,000; §4.4 only Finance Manager lifts; §5.1 schedule 7/21/35/45/60 days; §5.2 no reminder for paid, credited or disputed invoices; §5.3 no automatic send, a person sends; §6.1 dispute logged within 2 working days; §6.2 reminders stop for disputed invoice; §7.1 write-off needs at least two documented attempts; §11 approval table (final notice signed and sent by Finance Manager). No claim taken from the superseded version 3.2 rules (45 days, 90-day hold, old credit limits, 1,000 credit-note limit).
- [x] **Files open:** the workbook, Word memo and PowerPoint deck were opened and read back; all contain the figures above.
