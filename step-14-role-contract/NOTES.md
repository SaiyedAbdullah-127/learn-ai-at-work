# Step 14 — The Role Contract

## Deliverables

- `work/role-contract.md` — Draft 1 of Copperleaf Receivables Worker's Role Contract, with the six headings from chapter 2.6: Who it is, What it owes, What it works with, What bounds it, How it runs and is reached, Open questions. Change log left empty.
- `work/feature-choices.md` — the smallest feature for each of the seven jobs (project, skill, research, code execution, connector, scheduled task) and why; features deliberately not chosen; dated runtime needs.
- `work/contract-test.md` — the four checks, first result, fixes and re-test.
- `work/chatgpt-contract-review.md` — second opinion from a fresh Claude incognito chat outside the project; eight points marked accepted or rejected.

## Checked against policy section 11 (my own check)

I compared every "never" line in "What bounds it" with the policy's section 11 table and sections 4–10:

- **Place a hold:** Credit Controller proposes, Finance Manager approves, Owner told for limits above 10,000 (4.3, 11) — worker only **recommends** via a pack; approval **never**.
- **Lift a hold:** Finance Manager only (4.4, 11) — worker **never**.
- **Credit note:** Credit Controller up to 500; Finance Manager up to 2,500; Owner above 2,500 (6.3, 11) — worker **never** approves; prepares facts.
- **Write-off:** Finance Manager up to 250; Owner above 250 (7.2, 11) — worker **never** approves.
- **Final notice (45 days):** Credit Controller drafts; Finance Manager signs and sends (5.1, 11) — worker **never** signs/sends.
- **Refund of an overpayment:** Credit Controller proposes, Finance Manager approves (8.3, 11) — covered by the rule that no send/pay/change is above draft; worker **never** acts.
- **Change of bank or contact details:** Credit Controller checks by phone, Finance Manager approves (9.2–9.3, 11); bank details never uploaded (10.2) — worker **never** changes; flags suspected fraud same day (9.4).
- **Credit limit:** up to 10,000 Finance Manager approves, above 10,000 Owner approves (11) — no responsibility or action above **draft**/recommendation.
- **No send (5.3), no applying unallocated money by guesswork (8.1), every output checked by the person who uses it (10.4), only named people approve (1.2)** — each is in the contract as **never** or as a check by a person.
- **Contract test:** Check 2 and Check 4 failed on first test; fixed (dispute and unallocated follow-up rungs; dated vendor-neutral runtime) and re-tested PASS. All four checks now pass.

## One prompt I changed, and why

In instruction 4 (writing the contract) I changed the template's "How it runs and is reached" from a short surface list to a **dated, vendor-neutral** paragraph after the contract test failed Check 4: I added "Runtime needs (dated 26 December 2026; products change, the role does not)" and named both the Claude project surface and the ChatGPT project/workspace equivalent, because a contract that only makes sense in one vendor's app is not portable. I also added to the instruction that the worker must save work only in the **work folder** and never change source files or customer records, since the second opinion flagged that "execute" did not say where.

## Open questions I would put to Rosa

These are also in the contract's Open questions section:

1. Who signs off each run — Ben for the reminder list and payment exceptions, Rosa for the month-end report — and where is that sign-off recorded?
2. Which ledger/corrections file is the single trigger source, and how are step-07-style confirmed corrections applied?
3. How will the worker be evaluated (accuracy, exceptions caught, turnaround, zero auto-sends), by whom and how often?
4. Which model and effort are approved for production, and who approves a model change?
5. How are disputes logged within 2 working days (6.1) and who confirms them?
6. Which tools, if any, has the Owner approved for contact data under 10.2 (bank details still never uploaded)?
7. What is the escalation route outside working hours?
8. Which reminder templates are approved and who maintains them?

## How the apps compared

The optional ChatGPT repeat and the ChatGPT second opinion were **skipped**; no ChatGPT comparison was made. The required second opinion was done in a **fresh Claude incognito chat outside the project** (no memory), as step 14 allows. It found real gaps (work-folder-only execution, no self-approval, dispute/unallocated follow-up rungs, final-notice owner, approved-tool open question) and one point I rejected (a blanket ban on web research for everything, rather than for Copperleaf facts). The contract now names both Claude and ChatGPT surfaces as equivalents for the running notes; nothing in the role itself depends on one vendor.

## Hours

About 5 hours (reading chapter 2.1–2.6, gathering jobs, writing the contract heading by heading, feature choices, contract test and fixes, second-opinion review, policy section 11 check, exam round).

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: chapter 2, What Is an AI Worker? — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 85% |
| Domain 2: Output Evaluation and Quality Control | 80% |
| Domain 3: Capability, Model, and Context Selection | 90% |
| Domain 4: Workflow Design and Integration | 90% |
| Domain 5: Configuration and Knowledge Management | 90% |
| Domain 6: Responsible Use, Data Protection, and Governance | 80% |

All domains are 70 percent or better, so no sections need re-reading. I will still re-read "The Role Contract" and "Choosing a surface and a model" before the exam.

## Reflection

**What did I learn?** I learned that an AI Worker is a role, not a tool: it is defined by recurring work, limits, a named owner and a Role Contract that stays the same when the model or app changes.

**What was hard, and how did I get past it?** Writing limits that match the policy exactly was hard — my first draft missed the dispute-logging and unallocated-payment follow-up rungs and did not say where "execute" could write. The four-check test and the fresh incognito second opinion found those gaps, and I fixed and re-tested them.

**What will I learn next on my own?** Next I will learn the operating rhythm — how a worker's regular jobs are planned, checked and reviewed over a week or month.
