# Ben's one line — the weak run

**Set-up:** fresh ordinary Claude chat outside the project (no project instructions, no memory, no policy file), with `step-02-three-deliverables/work/claude/figures.csv` and `copperleaf/customers.csv` attached and nothing else.

**What I typed (only this):**

```text
Do this week's reminders.
```

## What came back

The chat treated every invoice with `days_overdue` greater than zero as due a reminder. It listed **16 invoices across 10 customers, totalling 18,849.70**, and drafted a generic reminder message for each customer. It used an invented reminder rhythm rather than Copperleaf's policy:

- "friendly reminder at 7 days, a second reminder at 21 days, final notice at 45 days" — guessed from general practice; it knew no policy version or schedule;
- it included **INV-4199, Brickyard Bistro, 1,084.06, 33 days overdue** — the row is marked `Disputed` in `figures.csv`, but the chat did not treat that as a reason to stop and even drafted a chasing message for it;
- it included **INV-4220, Riverside Deli, 495.46, 17 days overdue** — open in `figures.csv` (the 2 November snapshot), but the confirmed step-07 correction says PAY-9037 paid it;
- it included invoices only **2 and 5 days overdue** (INV-4237, INV-4238, INV-4245) as if a reminder were already due;
- it wrote one generic message for every invoice, with no approved template, no statement of the account, no 45-day final-notice wording signed by the Finance Manager, and no hold note;
- it offered to "send these" and suggested emailing the customers — no person's check, no rule that a person sends (policy 5.3);
- its summary table used the file's `age_band` column for the stage, so the 45-day and 60-day stages did not appear at all; it had no idea who approves a hold (4.3) or that a hold is triggered by more than 60 days overdue (4.1).

## Which failure it shows

**Skipping the first 10 percent.** No intent, scope, authority or review contract was agreed before it started. Ben's one line left the worker to invent what "this week's reminders" meant, which files and policy version governed it, what it was allowed to do, and what "good" would look like. The output was plausible but wrong in at least four places (disputed invoice, paid invoice, too-early invoices, invented stages and templates).

## What the worker had to guess

1. **Intent and output:** whether "reminders" meant a list, emails, or a report; who would use it; what date "this week" was.
2. **Scope and sources:** that there is a policy at all, its version, where it lives, and that `customers.csv` is only for limits, not for reminders; that a confirmed corrections file exists.
3. **The rules:** payment terms (30 days, not 45 — Appendix A is superseded), the reminder schedule (7, 21, 35, 45, 60 days), the trigger for a hold (4.1), who acts at each stage (5.1), which invoices must not be chased (5.2, 6.2).
4. **Authority:** whether it could send, change a ledger or apply a payment; who approves a hold, credit note or write-off.
5. **Templates and data care:** what approved wording to use, whether customer contact details may be uploaded, and that a person reads and sends every message.
6. **Checks:** what evidence to return, how to show the count reconciles, and when to stop and ask.

<!-- Weak run recorded as the input to the first-10 baseline; comparison with the project-thread run is in NOTES.md. -->
