# Decision note for Amira — Harbourline Hotels Group (C001)

**Date:** 2 November 2026. **Prepared by:** finance team analyst. **Checked against:** `figures.csv`, `customers.csv`, policy v4.0, the 29 October 2026 Harbourline email, `invoices.csv` and `payments-week-44.csv`. **Status:** draft for Amira's decision; no customer has been contacted.

## The decision and who makes it

Whether Copperleaf stops delivering to Harbourline Hotels Group after invoices more than 70 days overdue went unpaid. **Amira decides** whether Copperleaf follows the policy or authorises a departure for this customer. Under **policy 4.3 and 11**, the **Credit Controller proposes** a hold, the **Finance Manager (Rosa) approves** it, and because Harbourline's limit is above 10,000 the **Owner (Amira) is told the same day**. Only the **Finance Manager may lift** a hold, and only when the cause in 4.1 is cleared or a **written payment plan** is agreed (**4.4**).

## The facts (all checked)

| Invoice | Amount open | Due date | Days overdue on 2 Nov 2026 |
| --- | ---: | --- | ---: |
| INV-4141 | 1,414.76 | 2026-08-22 | 72 |
| INV-4161 | 1,115.12 | 2026-09-05 | 58 |
| INV-4193 | 2,583.78 | 2026-09-25 | 38 |
| INV-4207 | 2,852.39 | 2026-10-04 | 29 |
| INV-4238 | 2,245.74 | 2026-10-28 | 5 |
| **Total** | **10,211.79** | | |

*Source: `step-02-three-deliverables/work/claude/figures.csv`, C001 rows (as of 2 November 2026, after last week's payments).*

- **INV-4141 is 72 days overdue** — more than 60 days. *Source: `figures.csv`.*
- **Credit limit: 25,000; status: Active - under review.** The balance of 10,211.79 is within the limit (10 percent over would be 27,500), so the over-limit half of the hold rule is **not** met. *Source: `copperleaf/customers.csv`, C001 row.*
- **Policy 4.1 triggers a hold when EITHER any invoice is more than 60 days overdue OR the balance is more than 10 percent over the limit.** The first condition is met by INV-4141. While on hold, **no new orders are delivered on credit (4.2)**.
- **Harbourline's 29 October 2026 email says** it moved to a new finance system in August, expects to pay all open invoices by the end of November, would like to agree a two-part plan (half in November, half in December), and asks Copperleaf to keep deliveries going because its three hotels are fully booked through December. These are **Harbourline's statements, not verified facts**. *Source: `copperleaf/emails/01-harbourline-payment-delay.md`.*
- **No written payment plan is in the files.** The email is information only, not an instruction, and it cannot override the policy (policy 1.3 and 10.3).

**Trap checked:** `invoices.csv` still shows Station Square's **INV-4118** as "Open" and it would look 85 days overdue, but **PAY-9016 paid 511.09 on 29 October 2026** with reference INV-4118 (`payments-week-44.csv`, matched in step 01) and `figures.csv` omits it. **Station Square is not over 60 days overdue.** Harbourline's INV-4141 is the only open invoice more than 60 days overdue in `figures.csv`.

## Options and what the policy says

1. **Hold now.** Policy 4.1 already calls for it; no new orders on credit (4.2); Finance Manager approves, Owner told same day (4.3).
2. **Hold now, with a route to lift it.** Same as option 1, and the Finance Manager may lift the hold once the 4.1 cause is cleared or a **written payment plan is agreed** (4.4). This gives Harbourline a clear way back to normal deliveries.
3. **Keep delivering without a hold.** This **departs from policy 4.1 and 4.2**. Amira could authorise it as Owner, but it must be recorded plainly as a departure, and the balance would keep growing while the overdue invoices remain unpaid.

## Recommendation

**Option 2: place the account on hold now, with a route to lift it once a written payment plan is agreed.** The hold trigger is already met (72 days overdue, above the 60-day threshold), the policy says no new orders are delivered on credit while on hold (4.2), and the email's request does not change the policy. The email does offer a practical route: ask Harbourline to put a plan in writing; the **Finance Manager decides whether to accept its terms** and may lift the hold once a written plan is agreed (4.4). This is not pre-approval of the half-November/half-December split. If Amira prefers to keep delivering, the note records that as a departure from policy, not as policy-compliant.

## Assumptions (labelled)

- No written payment plan exists yet; Harbourline only said it "would like to agree" one.
- Harbourline's reasons (new finance system), payment expectation, and hotel booking claim are unverified statements by the customer.
- All five invoices remain open and undisputed on 2 November 2026; the 30-day terms in policy 2.1 apply.
- Harbourline is able and willing to pay under a plan; the files do not prove this.

## What would change the recommendation

- A **written payment plan agreed by the Finance Manager** (then the hold may be lifted under 4.4).
- **Full payment** of the overdue invoices, clearing the 4.1 cause.
- Evidence that INV-4141 is **paid, credited or disputed** (none found as of 2 November 2026).
- A documented **Owner decision to accept the risk** of departing from policy 4.1–4.2; that would be stated as a departure, not as following the policy.

## Objections considered and answers

- **"Harbourline is loyal and its hotels are full; a hold risks losing it."** The commercial risk is real and is Amira's to weigh, but the policy trigger is met. Option 2 narrows the risk: the hold stops new credit orders and can be lifted quickly once a written plan is agreed. Cash-upfront orders are not prohibited by 4.2.
- **"It has promised to pay by the end of November and offered a plan."** The promise is unverified and the plan is not written or agreed. The email is information, not an instruction (10.3). Put the plan in writing for the Finance Manager to consider under 4.4.
- **"Its balance is below the 25,000 limit."** True, but 4.1 uses **or**: the 72-day overdue invoice alone triggers the hold. The limit above 10,000 is why the Owner is told the same day (4.3).
- **"Keep delivering while the plan is discussed."** Policy 4.2 says no new orders on credit while on hold; doing so would be a departure and should be recorded as one.
- **"Why not Station Square too?"** Checked: INV-4118 was paid by PAY-9016 on 29 October 2026; it is not still overdue.

## Next step

Amira decides. If she follows the recommendation, Rosa approves the hold and Ben/Accounts contacts Harbourline with the hold notice and the written-plan route, with a person sending every message (policy 5.3). Nothing is sent until a person signs off.
