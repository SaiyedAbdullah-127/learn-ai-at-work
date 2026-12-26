# Checkpoint — first draft on Harbourline's deliveries

First draft (half a page, written before checking): it recommended placing Harbourline Hotels Group on hold now, with a route to lift the hold once a written payment plan is agreed, citing policy 4.1, 4.2, 4.3, 4.4 and the customer email.

## What exactly is claimed

**What the draft says:** "Copperleaf should place Harbourline Hotels Group's account on hold now" and "If Harbourline sends a written payment plan and the Finance Manager agrees it, the hold can be lifted."

**Added by me:** the draft turns a policy rule into a recommendation. "On hold" means no new orders delivered on credit (policy 4.2), not that every delivery of any kind or the customer relationship ends. The recommendation is a judgment, not a fact; the facts it rests on are listed below and are checkable.

## What is it based on

**What the draft says:** it cites five open invoices totalling **10,211.79**, oldest invoice **INV-4141, 72 days overdue**, a credit limit of **25,000**, status **Active - under review**, the customer email of 29 October 2026, and policy sections 4.1, 4.2, 4.3, 4.4 and 11.

**Added by me:** each figure is traced to a file: `figures.csv` (five C001 rows), `customers.csv` (C001 row) and `copperleaf/policies/credit-and-collections-policy.md` (4.1–4.4, 11). The email is only what Harbourline says; it is not a payment, a signed plan or proof of its cash position. Everything in `claims.md` has been checked by me against those files.

## What is assumed

**What the draft says:** it treats Harbourline's offer of a two-part plan (half in November, half in December) as a possible route to lift the hold, and assumes the customer will send a written plan and keep to it.

**Added by me:** I labelled these as assumptions:
- No written payment plan exists yet; the email only says Harbourline "would like to agree" one.
- Harbourline's statement that a new finance system caused the delay, that it expects to pay by the end of November, and that its three hotels are fully booked through December are unverified claims by the customer, not checked facts.
- The current five invoices remain open and undisputed as of 2 November 2026; I found no credit note or dispute for C001 in the files.
- The 30-day payment terms apply (policy 2.1); the old 45-day term in Appendix A does not.
- Harbourline can afford a plan and would resume paying; the files do not prove this.

## What would change it

**What the draft says:** "If Harbourline sends a written payment plan and the Finance Manager agrees it, the hold can be lifted."

**Added by me:**
- A signed written payment plan agreed by the Finance Manager (policy 4.4) — this is the route the draft recommends.
- Full payment of the overdue invoices, clearing the 4.1 cause.
- Evidence that an invoice is disputed, credited or paid (policy 5.2 and 6.2) — then that invoice should not count in the hold test; I found none for Harbourline as of 2 November 2026.
- A documented decision by the Owner to accept the commercial risk of departing from the policy; the note would then have to say plainly that it departs from policy 4.1 and 4.2.
- If no written plan is agreed, or a payment under it is missed, the hold stays and the policy steps continue, including the 60-day stage under 5.1.

## Who decides

**What the draft says:** "Amira should decide", and it cites 4.3.

**Added by me:** Under policy **4.3** (and the table in **11**), the **Credit Controller proposes** a hold and the **Finance Manager (Rosa) approves** it. Because Harbourline's limit is **25,000**, above 10,000, the **Owner (Amira) is told the same day**. Only the **Finance Manager may lift** a hold, and only when the cause in 4.1 is cleared or a written payment plan has been agreed (**4.4**). The draft did not spell out this split between formal approval (Rosa), same-day notice and the Owner's decision on any departure from policy (Amira), so I added it.
