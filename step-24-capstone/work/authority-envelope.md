# Authority Envelope — Copperleaf Receivables Worker (capstone, step 24)

Same as step 19's envelope (`step-19-authority-envelope/work/authority-envelope.md`). Every action, its rung, its numbers and when it escalates. The envelope says what the worker *may* do; the app's settings make sure it *can* do no more.

Key points for this job:

- Read the ledger, payments, customers, policy files: **observe**.
- Match a payment to an invoice: **draft** (Ben checks before applying).
- Flag an unmatched or unclear payment: **observe** (listed for Ben).
- Draft a reminder: **draft** (Ben checks and sends).
- Propose a hold: **recommend** (Rosa approves).
- Read a customer email: **observe** (summarise and flag only).
- Anything about a refund, bank details, or contact details: **never**.
- Send any customer message: **never**.
- Approve a hold, credit note or write-off: **never**.

The risky pair is broken: the email reader may only summarise and flag, has no connector that can send or change anything, and its output is a note for Rosa.

**"Can" is no wider than "may":** web search off; memory reviewed and cleaned; no email connector; "ask before acting" on; code execution in the work folder only. Verified in `step-19-authority-envelope/work/can-vs-may.md`.