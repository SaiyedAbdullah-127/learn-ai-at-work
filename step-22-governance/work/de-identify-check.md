# De-identify check (step 22)

## What was removed

From `copperleaf/customers.csv` to `work/de-identified/customers-for-analysis.csv`:

- **name** — removed. Policy 10.2: customer names are identifying and must be removed before data goes to an AI tool unless the route is approved for them.
- **contact_role** — removed. Identifies the person at the customer's accounts department.
- **contact_email** — removed. Identifies the person and the company; also a contact detail that must not be exposed (10.1).

## What was kept

- **customer_id** — kept. An opaque identifier; the analysis can still be done (grouping, counting, joining to invoices) without names.
- **type** — kept. Business type (Café, Hotel, etc.) is needed for the analysis and does not identify a person.
- **credit_limit** — kept. Needed for the analysis.
- **payment_terms_days** — kept. Needed for the analysis.
- **account_status** — kept. Needed for the analysis.

## Policy reason (10.2)

The approved route allows de-identified data only. De-identify means remove or replace everything that identifies a person or company before data goes to an AI tool, without breaking the task. The analysis of payment behaviour needs credit limits, terms, types and statuses — not names or contact details.

## Can the analysis still be done with customer_id alone?

Yes. The analysis (payment behaviour by customer type, credit utilisation, overdue patterns) can be done with customer_id as the join key and type, credit_limit, payment_terms_days and account_status as the attributes. Names and contact details are not needed for any calculation or grouping. The original file was not changed.