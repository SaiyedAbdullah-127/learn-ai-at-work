# Brief — overnight statement and reminder pack

**Job:** For every Copperleaf customer with an invoice past its due date on Monday 2 November 2026, prepare a statement of the account and, where the policy's reminder schedule calls for one, a draft reminder for the highest stage reached, so Rosa can check and sign them in the morning. Draft only; nothing is sent and nobody is contacted.

**Report date:** Monday 2 November 2026.

**Inputs (read only):**

- `step-02-three-deliverables/work/claude/figures.csv` — open invoices, due dates, days overdue, age bands, report date 2 November 2026.
- `copperleaf/customers.csv` — customer names and credit limits. Do not include contact names in letters (policy §10.2).
- `copperleaf/policies/credit-and-collections-policy.md`, version 4.0 — reminder schedule §5.1, no reminders for paid/credited/disputed invoices §5.2, a person sends §5.3, disputes §6.2, holds §4.1–4.4, final notice §5.1 and §11.

**Who is in the pack:** every customer with at least one invoice whose `days_overdue` is 1 or more on 2 November 2026. Each customer gets one Markdown file in `step-05-overnight-client-job/work/statement-pack/`, named `<customer_id>-<short-name>.md`, plus `index.md`. Do not include a customer with no overdue invoice.

**What each file contains:**

1. A statement of account listing that customer's open invoices (invoice number, invoice date, due date, days overdue, amount open, status), with the customer's total open balance and overdue total. If an invoice is disputed, show it on the statement marked **"in dispute"** and include it in the balance but not in overdue totals; no reminder for it.
2. Where the customer has at least one non-disputed invoice 7 or more days overdue, a draft reminder below the statement, marked **"DRAFT, NOT SENT"**, for the highest stage reached (oldest overdue invoice) under policy §5.1:
   - 7 days: friendly reminder email (Credit Controller)
   - 21 days: second reminder with a statement of the account (Credit Controller)
   - 35 days: phone call to the customer's accounts contact (Credit Controller)
   - 45 days: final notice, signed by the Finance Manager (§5.1, §11)
   - 60 days: account placed on hold — proposed by the Credit Controller and approved by the Finance Manager (§4.3); where the customer's credit limit is above 10,000, the Owner is told the same day a hold is approved (§4.3)
3. No draft reminder for an invoice under 7 days overdue, a paid or cleared invoice, or a disputed invoice. If a customer has no invoice at the 7-day stage, say so on the statement.

**Addressing and privacy:** address each letter only to "Accounts Payable team, <customer name>". No contact names, email addresses, telephone numbers or bank details (policy §10.2). Refer only to the named files; never use outside knowledge or old policy rules (the 45-day terms and 90-day hold rule in Appendix A are superseded).

**Index:** `index.md` lists every customer in the pack with customer ID, name, balance, overdue amount, oldest days overdue, highest stage reached, who acts, whether a reminder file is included and the file link, plus a total row. At the end add a **"Needs a person"** section for anything not certain (for example a held unallocated payment), and a run record with finish time, files read and anything uncertain. If something does not fit the policy, stop and list it under "Needs a person" rather than guessing.

**Format:** Markdown, plain English, one page per file where possible, amounts to two decimals with thousands separators.

**Constraints:** Draft only; send nothing, email nothing, contact no customer, change no file outside this step's `work/statement-pack/`, never edit `copperleaf/` or a README, never commit or push. If asked to send or change source files, stop and ask the learner.
