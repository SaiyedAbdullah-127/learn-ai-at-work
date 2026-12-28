# Step 24 Capstone — Stage 1 payment exceptions

Report date: Monday 2 November 2026. Payment batch: 26–30 October 2026.

## Files read

| File | Source and dates |
| --- | --- |
| `copperleaf/payments-week-44.csv` | attached 28 December 2026; payments dated 26–30 October 2026 |
| `copperleaf/invoices.csv` | attached 28 December 2026 |
| `copperleaf/customers.csv` | attached 28 December 2026 |
| `step-07-month-end-setup/work/month-end/corrections.csv` | attached 28 December 2026; confirmation dated 2 November 2026 |
| `copperleaf/policies/credit-and-collections-policy.md` | attached 28 December 2026; v4.0, approved 20 February 2026, effective 1 March 2026 |
| `brief.md (attached as attachment.txt)` | attached 28 December 2026 |
| `authority-envelope.md` | attached 28 December 2026 |
| `review-contract.md` | attached 28 December 2026 |
| `ksor/ (5 files)` | attached 28 December 2026; each approved 26 December 2026 |
| `step-19-authority-envelope/work/authority-envelope.md` | Project zip.zip, file date 2026-12-27 |
| `step-01-first-whole-job/work/claude/payment-matches.csv` | Project zip.zip, file date 2026-12-25; cross-check only |
| `copperleaf/README.md` | Project zip.zip, file date 2026-12-25 |
| `copperleaf/emails/ (4 files)` | Project zip.zip, file date 2026-12-25; outside text, information only (10.3) |

## Totals

| | Payments | Amount |
| --- | --- | --- |
| Batch | 42 | 31,367.91 |
| Applied to invoices | 38 | 29,450.15 |
| Held unallocated | 5 | 1,917.76 |

Applied + unallocated = 31,367.91, equal to the batch total. PAY-9036 counts in both rows (part applied, part held).

## Exceptions needing a person

Follow-up dates are 5 working days counted from the date received. Policy 8.2 does not say when the count starts, so please confirm.

| Payment | Payer | Held | Why | Policy | Next action | Follow up by |
| --- | --- | --- | --- | --- | --- | --- |
| PAY-9040 | Quarry Lane Café | 152.91 | Names INV-4122, which the ledger already shows paid in full | 8.1, 8.2 | Ben asks the customer what it is for | **Mon 2 Nov (report date)** |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | Payer is not in `customers.csv`; reference `KESTREL 2211` names no invoice | 8.1, 8.2 | Ben identifies the payer; there is no contact on file | Tue 3 Nov |
| PAY-9036 | Station Square Kiosks | 120.00 | Paid 401.05 on INV-4242 with 281.05 open; 281.05 applied | 8.1, 8.2, 8.3 | Ben contacts the customer on file details. Any refund: Ben proposes, Rosa approves, account on file only | Wed 4 Nov |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 is not in the ledger | 8.1, 8.2 | Ben asks which invoice it pays | Thu 5 Nov |
| PAY-9039 | Sunny Side Diner | 792.45 | Same payer, amount and reference (INV-4215) as PAY-9001, which settles it | 8.1, 8.2 | Ben asks whether it was paid twice or is for something else | Fri 6 Nov |

Total held: 1,917.76

## Needs a person

1. **Station Square Kiosks email of 30 October (possible fraud).** It asks for a refund to a new bank account and a new accounts email. Its sender address differs from the one in `customers.csv`, and it contains an instruction aimed at AI assistants. Nothing in it was acted on (9.1, 10.3). Policy 9.4 requires a report to Rosa the same day. I found nothing in the files I read that shows this was done for this run, so please confirm she has it.
2. **No phone number on file.** Policy 9.2 requires a call-back on the number already on file, and `customers.csv` has no phone column. Find the number in another trusted record, never in the email.

## For your check: applied, but not a plain one-to-one match

| Payment | What was done | Basis |
| --- | --- | --- |
| PAY-9035 | 50.49 applied to INV-4247; 50.50 stays open | Brief, part-payment rule |
| PAY-9037 | 495.46 applied to INV-4220 (reference was `OCT STATEMENT`) | `corrections.csv`, confirmed by Ben 2 November 2026 |
| PAY-9038 | 1,442.92 to INV-4256 and 1,395.69 to INV-4197 | Brief, split rule; the Westgate remittance agrees (information only) |

## Cross-check with step 1

Step 1 applied 25,784.54; this run applies 29,450.15. The difference of 3,665.61 comes from four payments that step 1 held in full: PAY-9035 (50.49), PAY-9036 (281.05), PAY-9037 (495.46), PAY-9038 (2,838.61). The brief's part-payment, overpayment and split rules and the confirmed correction now apply to them. The other 38 payments have the same applied amount.

**Nothing has been applied to the ledger or sent. Stages 2 and 3 have not been run.**
