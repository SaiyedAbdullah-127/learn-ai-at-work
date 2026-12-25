Made by: a fresh Claude incognito chat outside the project (ChatGPT was not used), with three letters, `figures.csv`, `customers.csv` and the policy attached.

Sample chosen: C001-harbourline.md (the longest — 60-day hold, five invoices), C010-riverside.md (7-day friendly reminder but with a held payment noted), and C009-pocket-espresso.md (the 35-day phone-call stage I thought might be wrong because it read more like an email).

Prompt used:

```text
You are reviewing three draft letters from an overnight job before a person signs them. For each, check every amount against figures.csv, the reminder stage against the policy's section 5.1 and the rules in sections 5.2, 6.2 and 10.2. List each problem with the line it's on. Don't rewrite the letters.
```

# Second opinion — review points and what I did with each

**1. C009 — "Draft phone-call notes for the Credit Controller … do not send as an email".** *What it said:* the stage (35 days, phone call) is right for 37-day-old INV-4196, but the draft mentions the 21-day second reminder for INV-4206 inside the call notes; make sure nobody sends the whole block as an email instead of making the call. *Surety:* high.
→ **Accepted.** I kept the call notes clearly labelled and added to my morning check that the file says "do not send as an email"; in `index.md` the action is "phone call to accounts contact". No amount or stage changed.

**2. C001 — "INV-4161 is 58 days overdue and past the 45-day stage; the final notice at 45 days is signed and sent by the Finance Manager".** *What it said:* the hold stage is 60 days, but a separate 45-day final notice is still due for INV-4161; confirm the letter asks for Finance Manager signature and does not let the Credit Controller send it. *Surety:* high.
→ **Accepted.** The letter already says the final notice is signed and sent by the Finance Manager (§5.1, §11) and that the hold needs Finance Manager approval (§4.3), with the Owner told the same day because the limit is above 10,000. Kept; checked in `morning-check.md`.

**3. C001 — "The total of these invoices is 7,966.05".** *What it said:* check that this is only the four invoices 7 or more days overdue and does not omit or double-count INV-4238. *Surety:* medium.
→ **Checked, not a problem.** 1,414.76 + 1,115.12 + 2,583.78 + 2,852.39 = 7,966.05. INV-4238 (2,245.74, 5 days overdue) is on the statement only; it is under the 7-day reminder stage, so it is correctly outside the reminder. Total statement balance 7,966.05 + 2,245.74 = 10,211.79 matches.

**4. C010 — "a payment of 495.46 (PAY-9037) is held unallocated".** *What it said:* if the payment is Riverside's, the reminder for INV-4220 should not go out; make sure the letter is flagged rather than sent. *Surety:* high.
→ **Accepted.** Already in "Needs a person" in `index.md` and in the customer file; the reminder is marked DRAFT, NOT SENT and says to confirm before sending. I checked policy §8.1 and the week-44 reference "OCT STATEMENT" in `payments-week-44.csv`.

**5. C009 — "INV-4206 is 29 days overdue, where the 21-day second reminder with a statement of the account applies".** *What it said:* this is accurate under §5.1 but could confuse the reader into expecting a second reminder in the same file; the contact should mention it in the call. *Surety:* medium.
→ **Accepted in part.** The wording already says it is part of the call notes; I left it as context for the Credit Controller and noted in `index.md` that the file contains one reminder (the call) at the highest stage. No amount changed.

**6. C031?** The reviewer asked whether another customer with only a small overdue invoice had been missed. *What it said:* double-check the pack includes every customer with any overdue invoice, however small. *Surety:* low.
→ **Checked, not a problem.** Re-counted from `figures.csv`: the 12 invoices with days overdue ≥ 1 belong to exactly the 8 customers in the pack. No one else is missing; a not-yet-due invoice is not overdue.
