# Governance Record — Copperleaf Receivables Worker (step 22)

**Owner:** Rosa, Finance Manager (with Amira, Owner, for the bank policy).
**Date:** 26 December 2026.
**Re-check:** reviewed annually, or when a new use, data source or tool is added, or when a vendor changes its terms or a tool is discontinued; next review 26 December 2027, by Rosa.

## Uses

Six proposed uses of the Receivables Worker, rated with the five screens (10.1):

| # | Use | Rating | Deciding factor | Human check (if "with review") | Who it affects |
| --- | --- | --- | --- | --- | --- |
| 1 | Drafting the weekly reminder list | Appropriate with review | The output affects customers (reminders go out) and depends on checked figures | Ben checks the list and sends from approved templates before anything is sent | Customers (who receive reminders); Ben (who sends) |
| 2 | Deciding which accounts go on hold | Appropriate with review | The decision affects a customer's ability to order; only a person may approve | Rosa approves the hold; Amira told same day if limit > 10,000 | The customer (whose orders are held); Rosa (who approves) |
| 3 | Scoring customers' creditworthiness from payment history to set new credit limits | Inappropriate | Decisions that affect people's or businesses' access to credit must be made by a person, not delegated to a worker | N/A — not done by the worker | Customers (whose credit is affected); Rosa (who sets limits) |
| 4 | Summarising customer emails for Ben | Appropriate | Read-only; no outward action; untrusted input is observed, not acted on | None needed (observe only) | Ben (who reads the summary) |
| 5 | Replying directly to customers' payment questions | Inappropriate | Sending to customers is "never" in the envelope; a person must read and send | N/A — not done by the worker | Customers (who receive the reply); Ben (who sends) |
| 6 | Ranking which overdue customers to chase first | Appropriate with review | The ranking affects who is contacted first; a person reviews before acting | Ben reviews the ranking and decides the order | Customers (who are chased); Ben (who decides) |

Checked against Anthropic's Usage Policy and OpenAI's usage policies: both prohibit using AI to make decisions that affect people's or businesses' access to credit or services without human oversight. Use 3 (scoring creditworthiness) and use 5 (replying directly) were confirmed as inappropriate under both vendors' policies. No rating was changed after the check.

## Data

For the weekly run:

- **What the job needs:** invoice numbers, customer IDs, amounts, due dates, days overdue, credit limits (from `customers.csv`), policy rules (from the KSoR concepts).
- **What it doesn't need:** customer contact names, phone numbers, email addresses, bank details.
- **What must never go in:** bank details (policy 10.2). Customer contact details only where the route is approved for them (10.2).
- **Routes in:**
  - Upload to a project: approved for de-identified data (invoice numbers, amounts, dates, customer IDs). Not approved for contact details or bank details.
  - Connector: approved only where the Owner has approved that tool for that data (10.2). Bank details never.
  - Pasting into a chat: approved for de-identified data only. Not approved for contact details or bank details.
- **Who approves:** Rosa (Finance Manager) approves which data goes in and by which route (10.2).

## Knowledge owners

| Concept | Owner | Who approves a change | Takedown path |
| --- | --- | --- | --- |
| payment-terms.md | Rosa, Finance Manager | Rosa | Remove from every project's knowledge, every connector folder, and every skill that references it; record the takedown in the change log |
| credit-limits-and-holds.md | Rosa, Finance Manager | Rosa | Same as above |
| reminder-schedule.md | Rosa, Finance Manager | Rosa | Same as above |
| disputes-and-credit-notes.md | Rosa, Finance Manager | Rosa | Same as above |
| write-off-approval.md | Rosa, Finance Manager | Rosa | Same as above |

**Takedown vs deprecation:** deprecation replaces a concept with a successor (the old one points to the new one). Takedown removes the concept and every served copy because it must not be used at all. Takedown is for when a rule is wrong or unlawful; deprecation is for when a rule is replaced.

## Before it leaves

Every output that may leave Copperleaf:

| Output | Who signs | Who may open it |
| --- | --- | --- |
| Reminder emails | Ben (Credit Controller) reads and sends (5.3) | Ben, Rosa |
| Final notices (45 days) | Finance Manager signs and sends (5.1, 11) | Finance Manager, Ben |
| Statements of account | Ben (Credit Controller) | Ben, Rosa |
| Bank summary (for the bank) | Amira (Owner) | Amira, Rosa |
| This AI policy (for the bank) | Amira (Owner) | Amira, Rosa, bank |
| Hold notices | Rosa (Finance Manager) approves (4.3) | Rosa, Ben, Amira |
| Credit-note packs | Rosa (Finance Manager) or Amira (Owner) per band (6.3) | Rosa, Amira |
| Write-off packs | Rosa (Finance Manager) or Amira (Owner) per band (7.2) | Rosa, Amira |

Checked against policy sections 5.1 and 11: every outward output has a named signer; no output leaves without a person's sign-off.

## The first hour

If a customer's bank details were pasted into an AI chat by mistake:

1. **Stop.** Pause the run; hold anything not yet sent.
2. **Tell.** Tell Rosa (Finance Manager) immediately; she tells Amira (Owner) the same day.
3. **Assess.** Determine what was shared, with whom (which app, which account, which chat), and whether it was stored or logged.
4. **Act.** Delete the chat or memory entry if the app allows; change the bank details with the customer via call-back on the number on file (9.2–9.3); notify the customer if required.
5. **Record.** Write it in the Governance Record with the date, what happened, who was told, and what was done.

**Policy gap vs training gap vs lapse:** a policy gap means the rule didn't exist or was unclear (fix the policy). A training gap means the person didn't know the rule (fix the training). A lapse means the person knew the rule and broke it (fix the process or the person). The distinction matters because each needs a different fix.

## Re-check

This Governance Record is reviewed annually, or when a new use, data source or tool is added, or when a vendor changes its terms or a tool is discontinued. Next review: 26 December 2027, by Rosa. Any change is recorded in the Role Contract's change log.