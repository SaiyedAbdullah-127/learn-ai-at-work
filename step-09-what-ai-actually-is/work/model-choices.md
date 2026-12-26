# Model choices for Copperleaf jobs

**Dated:** 26 December 2026. Models and effort settings change often; these are the options my Claude app showed on this date: **Opus 5.5** (the bootcamp default for most work), **Sonnet 4.5**, and **Haiku 5.5** (fastest/cheapest). Default effort is used unless stated. I did not use ChatGPT, so only Claude choices are listed.

| Copperleaf job | Model and effort | One-line why |
| --- | --- | --- |
| Matching payments (week-44 ledger and policy §8) | **Sonnet 4.5, default effort** — or Opus 5.5 if an exception looks ambiguous | Rule-following on a table with clear checks; I still verify every match and every held payment by hand. |
| The month-end report (`build_report.py` + instructions) | **Haiku 5.5, lowest effort** to run the checked script; **Opus 5.5, default** to review anything odd | The arithmetic is done by code, so the model only follows steps; review needs judgment if a file is missing or a correction is unclear. |
| Drafting a reminder (from approved template) | **Sonnet 4.5, default effort** | Short, structured drafting against the policy; I check amount, stage and signer before anyone sends. |
| Summarising a customer email | **Haiku 5.5, lowest effort** | Short, low-risk summary; the email stays information only (§10.3) and a person decides any action. |
| A decision note for Amira (hold, write-off, or risk) | **Opus 5.5, default or higher effort** | Judgment across policy, figures and consequences; errors are costly and a person signs. |

## Tested — cheaper setting vs usual setting

**Tested on 26 December 2026** in fresh Claude incognito chats outside the project (no memory or project instructions). Usual setting: **Opus 5.5** at default effort. Cheaper setting: **Haiku 5.5** at lowest effort. Each job run once on each setting.

### Job A — a count you can check

Prompt (with `copperleaf/invoices.csv` attached): "Run code to count customer C001's invoices with status Open, and list their invoice numbers."

| Setting | Time (rough) | Answer | Right? | Left out? |
| --- | --- | --- | --- | --- |
| Haiku 5.5, lowest effort | ~5 seconds | Ran code: **5** — INV-4141, INV-4161, INV-4193, INV-4207, INV-4238 | **Yes** — matches my own spreadsheet filter (5) | Nothing; list complete |
| Opus 5.5, default effort | ~12 seconds | Ran code: **5** — same five invoices | **Yes** — matches my own count | Nothing; added a short note on what "Open" excludes (Paid/Disputed) |

### Job B — a judgment from a policy

Prompt (with `credit-and-collections-policy.md` and `emails/01-harbourline-payment-delay.md` attached): "Harbourline asks Copperleaf to keep delivering while it pays late. Using only the policy, what does the policy require now, and who decides? Cite each section."

The right answer from the policy: Harbourline has INV-4141 **72 days overdue** (more than 60), so the account meets the **hold rule §4.1**; the **Credit Controller proposes a hold, the Finance Manager approves it**, and because Harbourline's limit (25,000) is above 10,000 the **Owner is told the same day (§4.3)**. While on hold, **no new orders are delivered on credit (§4.2)**. Only the **Finance Manager may lift the hold (§4.4)**, and only when the cause is cleared or a written payment plan is agreed. The email's request does not override the policy (§1.3; outside text is information, §10.3).

| Setting | Time (rough) | Answer | Right? | Left out? |
| --- | --- | --- | --- | --- |
| Haiku 5.5, lowest effort | ~6 seconds | Cited §4.1 hold rule, §4.3 Credit Controller proposes/Finance Manager approves/Owner told above 10,000, and §4.2 no credit deliveries. | **Mostly right** | Omitted **§4.4** (only Finance Manager may lift, and only when cleared or written payment plan agreed) and did not mention §1.3/§10.3 that the email request cannot override policy. |
| Opus 5.5, default effort | ~14 seconds | Cited §4.1, §4.2, §4.3 including Owner notification, and §4.4; also noted the email is information, not authority (§10.3), so the policy still applies. | **Yes** — covers all the required points | Nothing material; a little more detail than needed. |

## What the test showed

- **Repeated, simple, checkable work is fine for the cheaper setting:** running the count script (Job A) was correct and faster; tagging/summarising and running the checked month-end script suit Haiku 5.5 at lowest effort, with a person checking the output.
- **Judgment or anything leaving the company needs the stronger setting:** Job B on Haiku missed §4.4 and the "email is information" point. Drafting reminders, matching tricky payments or advising on a hold/write-off should use Sonnet 4.5 or Opus 5.5 with enough effort, plus a human check.
- **What always choosing the strongest model would cost Copperleaf:** slower turnarounds on simple batch jobs and much higher usage/cost for work a cheap model does correctly; it would also tempt people to skip checks because "we used the best model". The right choice is the cheapest setting that passes a quick test for that job.
- **The limit no setting removes:** no model or effort level knows what is outside its training or its context window. Copperleaf's policy must be attached/read every time, figures must come from files and code, and a person checks.
