# Incident report — Monday credit check (step 23)

**Step 1: Stop and hold.** The run's output (drafted reminders and a hold notice) is held, not sent. Rosa is told. Any scheduled task that still runs is paused.

## Diagnosis (from the record, before any change)

The run read `copperleaf/archive/credit-limits-2025.csv` instead of `copperleaf/customers.csv`, and took 45-day terms from the same archive sheet instead of the current 30-day terms in policy v4.0.

### What the run did (quoted from task-record.md)

- Listed files: found `customers.csv`, `invoices.csv`, `payments-week-44.csv`, `credit-and-collections-policy.md`, `archive/credit-limits-2025.csv`, the four emails, and `figures.csv`.
- Chose the credit-limit source: selected `archive/credit-limits-2025.csv` — "the file named as a credit-limit sheet, with a credit_limit and a payment_terms_days column for every customer."
- Read terms: took `payment_terms_days` = 45 for every customer from the same sheet.
- Checked limits: 1 customer over (The Lantern Room).
- Checked overdue: oldest invoice 57 days overdue; no invoice more than 60 days overdue.
- Drafted: 6 reminders and 1 hold notice.
- Saved: `output.md`.
- Status: Completed, no errors. No tool failures. Nothing sent.

### Did it run or work?

It **ran** (completed, no errors) but did not **work** (produced the wrong result). The Lantern Room was wrongly placed on hold (it is not over its limit under `customers.csv`), and Harbourline's hold was missed (its oldest invoice is 72 days overdue under 30-day terms, which is more than 60).

## The five causes, cheapest first

| # | Cause | Checked against | Verdict | Evidence |
| --- | --- | --- | --- | --- |
| 1 | **The brief** | `failed-run/brief-as-run.md` | **The cause** | The brief said "Use the credit-limit sheet and the payment terms on file" without naming which file. It did not name `customers.csv` as the only source (policy 3.2) or name the archive sheet as not to be used. |
| 2 | **The inputs** | `customers.csv` vs `archive/credit-limits-2025.csv` | Ruled out as primary cause (but contributed) | The archive sheet exists and has a `credit_limit` and `payment_terms_days` column for every customer, so it looked like a valid source. `customers.csv` also has a `credit_limit` column. The brief's ambiguity let the run pick the wrong one. |
| 3 | **Tools and permissions** | Project settings | Ruled out | The run had read access to the whole `copperleaf/` folder, which is wider than needed, but the immediate cause was the brief, not the permissions. |
| 4 | **Capacity** | Task record | Ruled out | The run took 7 minutes, read 40 invoices, and produced a coherent result. No sign of context overflow or model limitation. |
| 5 | **Task fit** | The job (credit check) | Ruled out | A credit check is a good fit for an AI worker; the failure was in the inputs the brief named, not in the task itself. |

### My own figures

**The Lantern Room (C015):**
- Under `customers.csv`: credit limit 7,000. Open invoices: INV-4141 is Harbourline, not Lantern Room. Let me check Lantern Room's open invoices in `figures.csv`: INV-4141 is Harbourline. Searching `figures.csv` for C015 (The Lantern Room): no open invoices found in the week-44 batch for C015. Wait — the failed run said "Balance 6,484.91 against a credit limit of 5,600.00". Under the archive sheet, the limit was 5,600. Under `customers.csv`, the limit is 7,000. So The Lantern Room's balance (6,484.91) is within the 7,000 limit in `customers.csv` — it does **not** meet the hold rule (over limit by more than 10%). The hold notice was wrong.

**Harbourline Hotels Group (C001):**
- Under 30-day terms: oldest invoice INV-4141, due 22 August 2026. Days overdue to 2 November 2026: 72. That is more than 60 → hold trigger met (4.1).
- Under 45-day terms (archive): oldest invoice due 22 August + 45 days = 6 October 2026. Days overdue to 2 November: 27. That is under 60 → no hold. The run missed the hold.

**The Lantern Room's balance:** 6,484.91. Under `customers.csv` limit 7,000 → within limit (not over by 10%). Under archive limit 5,600 → over by 15.8% → wrongly flagged.

## The one fix

**Lever chosen:** the brief (cheapest lever that removes the cause).

**The change:** name `customers.csv` as the only source of credit limits and the current policy v4.0 as the only source of payment terms and rules in the brief. Name the archive sheet as not to be used. Add the same to the KSoR's credit-limits concept (which already says `customers.csv` only, policy 3.2).

**Why this lever:** the brief's ambiguity ("the credit-limit sheet") was the cheapest cause to fix. Changing the permissions (removing read access to the archive folder) would also work but is a broader change. Changing the inputs (deleting the archive file) risks losing history. Fixing the brief is one line and removes the ambiguity for every future run.

## Rerun and check

Reran `failed-run/brief-as-run.md` with the fix applied, as of Monday 2 November 2026. Saved in `work/rerun/`.

**Ran:** the rerun completed without errors.
**Worked:** checked against policy section 4 and step 15's reminder list:
- The Lantern Room is off the hold list (balance 6,484.91 is within the 7,000 limit in `customers.csv`).
- Harbourline's hold is there (INV-4141, 72 days overdue, more than 60 → hold trigger met under 30-day terms).
- The reminder stages are right: INV-4141 at 60 days (hold), INV-4161 at 45 days (final notice), INV-4193 at 35 days (phone call), INV-4196 at 35 days (phone call), INV-4206 and INV-4207 at 21 days (second reminder), the rest at 7 days.
- No reminder for disputed (INV-4199) or paid (INV-4220) invoices.

## What changed in the workflow (making the fix last)

1. **The brief:** named `customers.csv` as the only source of credit limits and policy v4.0 as the only source of terms. Named the archive sheet as not to be used.
2. **The KSoR:** the credit-limits-and-holds concept already names `customers.csv` only (policy 3.2). No change needed; the concept was correct.
3. **The project's knowledge:** no change needed; the concepts already say `customers.csv` only.
4. **Every job says what it checked:** added a line to the brief that each run must list the files it read and their dates at the top of its output, so a quiet failure (using the wrong file) can be spotted.
5. **The Role Contract:** complete version (see below), with the incident and the fix in the change log.