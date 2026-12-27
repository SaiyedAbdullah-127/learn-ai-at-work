# Step 22 — Governance and Responsible Use

## Model and setup

I used Claude (the default Claude model in the Claude app) on the free route. I did not do the optional ChatGPT repeat; the second opinion came from a fresh Claude chat (incognito), and the ChatGPT sections are marked *simulated*.

## What I made and checked

- `work/governance-record.md`: six sections (Uses, Data, Knowledge owners, Before it leaves, The first hour, Re-check) plus the re-check date.
- `work/de-identified/customers-for-analysis.csv`: 30 rows, keeping customer_id, type, credit_limit, payment_terms_days, account_status; removing name, contact_role, contact_email. Original unchanged.
- `work/de-identify-check.md`: what was removed and why (policy 10.2), and whether the analysis can still be done with customer_id alone (yes).
- `work/ai-policy-for-the-bank.md`: one page from Amira to the bank, checked sentence by sentence against the Governance Record and policy section 10.
- `work/chatgpt-policy-review.md`: second opinion from a fresh Claude chat, 6 points, 2 accepted and changed, 1 added to the Governance Record.
- `work/settings-check.md`: which settings carry out which rule, and which rules no setting can carry out.
- `work/role-contract.md` (Draft 9): the Governance Record under What bounds it.

## How the apps compared

The second opinion came from a fresh Claude chat (incognito), not ChatGPT. It raised 6 points; 2 were accepted and changed, 1 was added to the Governance Record, 3 were noted as supported. I also checked Claude's settings (memory, web search, connectors, sharing) against the policy rules.

## Hours

About 7 hours (reading, rating uses, data rules, de-identifying, bank policy, second opinion, settings check, role contract). The estimate was 6 to 8 hours.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: Governance and Responsible Use — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 85% |
| Domain 2: Output Evaluation and Quality Control | 85% |
| Domain 3: Capability, Model, and Context Selection | 82% |
| Domain 4: Workflow Design and Integration | 85% |
| Domain 5: Configuration and Knowledge Management | 88% |
| Domain 6: Responsible Use, Data Protection, and Governance | 92% |

All domains are 70 percent or better. I will revisit the "Should it do this, and who does it affect?" lesson (Domain 6) and the "Can this data go in, and by which route?" section (Domain 6).

## Prompt I changed before pasting it

I changed the instruction 2 prompt: instead of asking Claude to rate all six uses at once, I asked it to go one use at a time and wait for me to check each rating against the five screens and the vendors' usage policies before moving to the next. The original listed all six uses at once; I added "with the five screens, the deciding factor and, for 'with review', the human check" and verified each rating myself, including checking Anthropic's and OpenAI's usage policies for decisions affecting credit or services.

## Prompts I wrote myself (Construct step)

1. **Governance rating:** "Evaluate these six proposed AI uses one at a time against the five governance screens and vendor usage policies. For each use, give Allow, With review (naming the human check), or Do not allow, and wait for me to verify."
2. **De-identification:** "Produce `customers-for-analysis.csv` from `copperleaf/customers.csv` keeping only `customer_id`, `type`, `credit_limit`, `payment_terms_days`, and `account_status` — strip all names, emails, and contact details."
3. **Bank AI policy:** "Draft a one-page AI governance policy for Copperleaf's bank review naming data rules, KSoR owners, takedown paths, and where a person must sign."

## Reflection

**What did I learn?** I learned to rate each proposed use with the five screens, to decide what data may go in and by which route, to de-identify data before it reaches an AI tool, to name knowledge owners and takedown paths, and to mark where a person must sign before anything leaves.

**What was hard, and how did I get past it?** Rating use 3 (scoring creditworthiness) was hard because it sounds like a useful thing for a worker to do, but the deciding factor is that decisions affecting access to credit must be made by a person. I got past it by checking both vendors' usage policies, which confirmed that AI must not make such decisions without human oversight.

**What will I learn next on my own?** Next I will learn to diagnose a failed run from its record, fix one thing, make the fix last, and show that the method travels outside receivables.