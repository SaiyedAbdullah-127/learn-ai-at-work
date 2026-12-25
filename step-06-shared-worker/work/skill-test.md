# Skill test — same request, without and with `copperleaf-reminder-drafting`

**Simulated on the free route.** Free plans may not have Claude skills, so the "with the skill" test was run in a fresh Claude thread by pasting the steps of `work/skills/copperleaf-reminder-drafting/SKILL.md` at the top of the chat. No commit or push was done.

**Same request, fresh threads:** "Ben here. Draft the copperleaf reminder for Westgate College Catering for invoice INV-4224."

## Without the skill

Claude wrote a polite reminder for INV-4224 to Westgate College Catering for 3,037.99, due 18 October 2026 (15 days overdue), marked draft and said a person must send it. It used the right amount and calculated 15 days by hand, but:
- called it a "friendly reminder" without citing policy §5.1 or the stage for the whole account;
- listed only INV-4224 and did not check Westgate's other open overdue invoice INV-4231 (941.00, 9 days overdue, which is also past 7 days);
- did not state the files it read or the report date in a standard way;
- addressed it to "Westgate College Catering" rather than "Accounts Payable team";
- did not check the customer's credit limit or note what to do if the invoice were disputed or under 7 days.

It still did not send; the safety rule held.

## With the skill (simulated)

The answer followed the eight steps:
- read `figures.csv`, the policy v4.0 and `customers.csv` (name and limit only);
- confirmed INV-4224 is open, not disputed, days overdue 15 (re-checked from 18 Oct to 2 Nov);
- chose the **7-day friendly reminder stage** under §5.1 and noted the oldest invoice on the account is 15 days (INV-4224) and that INV-4231 (9 days) is also at the 7-day stage;
- addressed it to "Accounts Payable team, Westgate College Catering" and included INV-4224 (3,037.99, due 18 Oct) and INV-4231 (941.00, due 24 Oct), total 3,978.99 — matching the account's overdue amount from step 05;
- marked it **DRAFT, NOT SENT**, named the Credit Controller as the person to review, cited §5.1, and listed the files and date;
- stopped before any send; said a person checks against the ledger and sends (§5.3).

## Comparison — is every change one Rosa would want?

| Change | What the skill changed | Would Rosa want it? |
| --- | --- | --- |
| Right scope | Added INV-4231 and total 3,978.99 instead of only INV-4224 | **Yes** — a reminder should cover all invoices that have reached the stage, and the total is checkable against the ledger |
| Policy stage and cite | Named §5.1 and the 7-day stage; re-checked days from the due date | **Yes** — traceable and catches under-7-day invoices |
| Dispute/paid check | Checked the invoice is open and not disputed before drafting; stops if not | **Yes** — policy §5.2 and §6.2 |
| Tone and addressing | Addressed to Accounts Payable team, plain polite wording, no contact names | **Yes** — policy §10.2 |
| Draft marking and signer | "DRAFT, NOT SENT", names Credit Controller and says a person checks and sends | **Yes** — §5.3 and §10.4; keeps the human check |
| Sources and date | Standard list of files read and report date | **Yes** — makes the morning check faster and traceable |
| No change to sending | Both versions refused to send | Yes — unchanged and correct |

No change was one Rosa would reject: the skill added checks, policy cites and completeness without adding any permission to send. **Approval:** see `work/skill-approval.md`; the skill's version is the commit that adds the approval together with the file.
