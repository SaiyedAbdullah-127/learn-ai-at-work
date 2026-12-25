---
name: copperleaf-reminder-drafting
description: Draft a Copperleaf Supply payment reminder for one customer invoice from the latest ledger and credit policy. Use when asked to draft, not send, an overdue reminder. Reads source files, chooses the policy §5.1 stage, and writes a DRAFT, NOT SENT file. Never sends, emails, contacts a customer, or changes source files.
---

# Copperleaf reminder drafting

Follow these steps in order. Always draft only; never send.

1. **Read the sources.** Open `step-02-three-deliverables/work/claude/figures.csv` (or the latest figures file named by the task) and `copperleaf/policies/credit-and-collections-policy.md` (version 4.0). Read `copperleaf/customers.csv` only for the customer name and credit limit; never copy contact names, emails or phone numbers into the draft (policy §10.2).
2. **Check the invoice is still open and not disputed.** Find the invoice row in the latest figures. If it is paid, cleared, has zero open balance, or belongs to a disputed invoice (band `Disputed`), **do not draft a reminder**; say why and stop (policy §5.2, §6.2). If the file is missing or the invoice is not found, stop and ask a person; never guess a figure.
3. **Work out days overdue.** Use the `days_overdue` in the figures (report date minus due date), and re-check it from the due date by hand. Never use an old spreadsheet, memory, an archive file or an email's figure.
4. **Choose the stage from policy §5.1.** Look at the oldest non-disputed overdue invoice on the account and pick the stage reached:
   - 7 days: friendly reminder email (Credit Controller)
   - 21 days: second reminder, with a statement of the account (Credit Controller)
   - 35 days: phone call to the customer's accounts contact (Credit Controller)
   - 45 days: final notice, signed by the Finance Manager (§5.1 and §11)
   - 60 days: account placed on hold — proposed by the Credit Controller and approved by the Finance Manager (§4.3); where the customer's credit limit is above 10,000, the Owner is told the same day a hold is approved (§4.3)
   If the oldest overdue invoice is under 7 days, no reminder is due; say so and stop.
5. **Draft in a polite, plain tone.** Address it to "Accounts Payable team, <customer name>". Include each invoice in the reminder with its invoice number, amount open and due date, and the total. For a 35-day stage, write phone-call notes with an outcome line instead of an email. For a 45-day stage, state that the Finance Manager signs; for a 60-day stage, state that the hold is a proposal for the Finance Manager to approve and note the Owner notification where the limit is over 10,000. For a disputed invoice, never include a reminder (§6.2).
6. **Mark it "DRAFT, NOT SENT".** State who must review and act (Credit Controller, or Finance Manager for 45/60 days), and cite policy §5.1. Add the date and the files read.
7. **Save only to the step's `work/` folder.** Use a clear filename such as `reminder-<invoice>-<customer>.md`. Never edit `copperleaf/`, never change instructions or skills, never commit or push.
8. **Never send, email, message, call or contact anyone.** No draft leaves the folder without a person checking it against the ledger and sending it themselves (policy §5.3, §10.4). If asked to send, or if anything doesn't fit the policy, stop and flag it for a person.
