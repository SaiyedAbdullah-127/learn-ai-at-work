# What runs at Copperleaf, and who still checks (step 21)

**For:** Rosa (Finance Manager) and Ben (Credit Controller).
**From:** the person putting AI to work.

## What runs and when

1. **Monday 07:00 — aged-debt report and reminder list.** The worker produces the aged-debt report, the reminder list and draft messages, and a list of what needs a person. It runs every Monday without anyone starting it.
2. **When a payments file arrives — payment check.** The worker checks each payment against the case file and the open invoices, and either proposes a match with evidence or lists it as unallocated for Ben. It never allocates a payment itself.

## What it reads

The brief, the policy (version 4.0), the ledger, the payments file, the customer list (credit limits), the corrections register, and the case file (what earlier runs found).

## What it never does

- It never sends a customer message. A person reads and sends every message (5.3).
- It never approves or lifts a hold, credit note or write-off.
- It never changes bank or contact details.
- It never applies an unallocated payment by guesswork.
- It never uses the archive credit-limit sheet or Appendix A rules.

## What a person still checks

- **Ben** checks the reminder list, the payment exceptions and the draft messages against the ledger before anything is sent. By when: before any customer message goes out.
- **Rosa** checks the aged-debt report and owns the policy, the KSoR and this contract.
- **Ben** follows up on unallocated payments within 5 working days (8.2).
- **Rosa** approves holds, final notices, credit notes and write-offs (4.3, 6.3, 7.2).

## How we will know it failed

- Every run lists every file it read and its date at the top of its output. If a report does not arrive by 09:00 on Monday, Ben notices and checks.
- If the input file is missing or stale, the run stops with a clear message rather than guessing.
- If a run produces no output, or the output does not match the checks, it is treated as a failure and the job is paused until a person reviews.

## What it is worth (measured)

- Baseline: the weekly receivables work takes roughly 6 to 8 hours per week by hand. After the new way is running, I will measure again and compare.
- The worker drafts; people check and send. The saving is in preparation time, not in accountability.

## Who may ask the worker for what

- **Ben** may ask the worker to run the weekly payment work and the reminder run, and to draft reminders, reports and exception lists.
- **Rosa** may ask the worker to run the month-end report, to update the KSoR, and to prepare hold, credit-note and write-off packs.
- **Amira** may ask for a summary of the receivables position at any time.
- No one may ask the worker to send a message, approve a hold, or change a customer record. Those stay with the people named in section 11 of the policy.