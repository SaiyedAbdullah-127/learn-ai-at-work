# Practice questions (step 26)

Twelve original scenario questions on my two weakest domains (**Domain 2: Output Evaluation and Quality Control** and **Domain 3: Capability, Model, and Context Selection**), each naming its Appendix C skill. Answers and wrong-choice explanations are in the collapsed block at the end.

## Questions

**Q1.** *(Domain 2 — Hallucination Detection and Verification)* A finance worker's memo cites a government URL for a tax threshold. You open the link and see the page exists, but it discusses a different tax year and never mentions that threshold. What should you do? *Choose one.*
- A. Keep the claim because the URL is real and loads without a 404
- B. Flag the claim as unverified and do not rely on it until a source that actually states the threshold is found
- C. Ask the same AI chat if it is sure about the threshold
- D. Shorten the memo so the threshold is less prominent

**Q2.** *(Domain 2 — Output Evaluation and Fitness for Purpose)* A supplier comparison spreadsheet has accurate totals, but every column is labelled with internal database codes (`SUP_01`, `TRM_D`) that the Operations Manager cannot read. Which verdict fits best? *Choose one.*
- A. Ready to use
- B. Reject and delete the workbook
- C. Requires revision: accurate, but not fit for its reader
- D. Requires human correction: only a person can read database codes

**Q3.** *(Domain 2 — Review Depth and Escalation)* You have 20 minutes to review two AI drafts: an internal meeting-agenda note and a customer-facing credit-hold notice. How should you allocate your review? *Choose one.*
- A. Spend 10 minutes on each so both are treated equally
- B. Spend most of the time on the credit-hold notice (recomputing figures and tracing policy) because an error there has high external cost
- C. Skip checking the credit-hold notice because the AI used a template
- D. Ask the AI to grade both drafts out of 10 and accept anything above 8

**Q4.** *(Domain 2 — Output Adaptation and Format Selection)* One checked analysis of overdue accounts needs to go to two readers: the Finance Manager (who needs invoice-level figures to verify) and the Owner (who needs a 3-bullet summary for a bank meeting). What is the best approach? *Choose one.*
- A. Send the raw 187-row CSV to both readers
- B. Produce two formats from the same checked analysis, each shaped for its reader
- C. Write one long compromise document that mixes raw rows with high-level bullets
- D. Run two separate analyses with different prompts so each reader gets fresh numbers

**Q5.** *(Domain 2 — Hallucination Detection and Verification)* When reviewing a 50-row reconciliation table produced by an AI, you recompute the grand total and it matches the bank statement, but one customer row looks slightly off. What does the matching grand total prove? *Choose one.*
- A. All 50 individual rows are guaranteed to be correct
- B. Only that the sum of the table equals the bank total; two offsetting row errors can still hide inside a matching total
- C. That the AI used code execution
- D. That no further spot-checks are needed

**Q6.** *(Domain 2 — Review Depth and Escalation)* An AI Worker is drafting dispute replies and encounters an invoice where the customer claims damaged goods, but no delivery photo or credit-note approval is in the folder. What should the worker do? *Choose one.*
- A. Approve a 50% credit note to keep the customer happy
- B. Stop, record the missing evidence, and escalate to a person for decision
- C. Guess that the goods were damaged based on the customer's email
- D. Send a normal overdue reminder anyway

**Q7.** *(Domain 3 — Capability Selection)* A manager needs to calculate exact aged-debt bands across a 500-row CSV ledger. Which capability should be used? *Choose one.*
- A. Code execution to compute exact sums and date differences from the CSV
- B. Pasting the first 50 rows into chat and asking the model to estimate the rest
- C. Web search to look up industry-average aging bands
- D. App memory to recall last month's totals

**Q8.** *(Domain 3 — Model and Effort Selection)* A team handles 100 routine address-formatting lookups and 2 complex multi-policy contract comparisons each week. How should they choose models? *Choose one.*
- A. Use the heaviest, slowest model for all 102 tasks
- B. Use a faster, lighter model for the routine formatting (with checks) and reserve the higher-reasoning model for the complex comparisons
- C. Use the lightest model for everything and skip checking the contract comparisons
- D. Switch models randomly each week

**Q9.** *(Domain 3 — Context and Memory Management)* Halfway through a very long chat with 8 uploaded PDFs, the AI starts ignoring a constraint you gave in message 1. What is the best fix? *Choose one.*
- A. Repeat the same prompt in all caps inside the same crowded chat
- B. Save a concise written summary of what is settled, start a fresh chat with only the needed files and constraint, and continue from there
- C. Turn on web search
- D. Blame the PDF formatting and delete all constraints

**Q10.** *(Domain 3 — Context and Memory Management)* You are testing whether an AI Worker's answer comes from approved project files or from leftover chat history on your account. Which surface should you use for the test? *Choose one.*
- A. Your longest-running project thread
- B. An incognito / temporary chat with no saved memory or prior history
- C. A shared team channel with memory enabled
- D. The same chat where you just pasted the answer

**Q11.** *(Domain 3 — Capability Selection)* A team maintains a price list that changes every Friday. One teammate uploads a static copy to a project once a month, while another wants the project to always read the live sheet. Which capability fits the live requirement? *Choose one.*
- A. A scoped connector to the official live price-list folder (or re-uploading on every change if connectors aren't available)
- B. Storing all 200 prices in app memory
- C. Asking the AI to remember Friday updates from chat
- D. Taking a screenshot of the price list once a quarter

**Q12.** *(Domain 3 — Model and Effort Selection)* A colleague uses an AI to draft a customer apology email and notices it sounds robotic. They switch to a more expensive reasoning model without changing the prompt, and the draft is still robotic. Why? *Choose one.*
- A. Expensive models cannot write emails
- B. The problem was missing context and tone constraints in the brief, not model reasoning capacity
- C. They needed code execution instead
- D. They should have used an incognito chat

## Answers (hidden — open only after answering all twelve)

<details>
<summary>Open the answers only after you have answered all twelve</summary>

**Q1. B.** *Domain 2 — Hallucination Detection and Verification.* A real URL only counts as evidence if the page actually supports the claim. **Why A is wrong:** HTTP 200 doesn't mean the page says what was claimed. **Why C is wrong:** asking the same model isn't independent verification. **Why D is wrong:** hiding an unverified claim doesn't make it true.

**Q2. C.** *Domain 2 — Output Evaluation and Fitness for Purpose.* Accurate work in an unreadable format for its audience requires revision. **Why A is wrong:** the Operations Manager cannot use internal codes. **Why B is wrong:** the underlying totals are accurate, so deleting wastes good work. **Why D is wrong:** relabelling columns is a formatting fix the worker can make.

**Q3. B.** *Domain 2 — Review Depth and Escalation.* Review depth follows the cost and reach of an error. **Why A is wrong:** equal time under-checks the high-stakes external notice. **Why C is wrong:** templates don't prevent wrong figures or wrong recipients. **Why D is wrong:** self-grading is not independent verification.

**Q4. B.** *Domain 2 — Output Adaptation and Format Selection.* Keep one checked source of truth and adapt the format for each reader. **Why A is wrong:** the Owner doesn't need 187 raw rows. **Why C is wrong:** mixing raw rows and executive bullets serves neither reader well. **Why D is wrong:** running two separate analyses risks conflicting numbers.

**Q5. B.** *Domain 2 — Hallucination Detection and Verification.* Control totals catch net errors, not offsetting row errors; spot-checks are still needed. **Why A is wrong:** two opposite errors can cancel out in a sum. **Why C is wrong:** a matching total doesn't prove how it was computed. **Why D is wrong:** suspicious rows must still be traced.

**Q6. B.** *Domain 2 — Review Depth and Escalation.* Missing evidence and credit-note approvals require stopping and escalating to a person. **Why A is wrong:** approving credit notes exceeds worker authority. **Why C is wrong:** guessing invents facts. **Why D is wrong:** disputed invoices must not be chased.

**Q7. A.** *Domain 3 — Capability Selection.* Exact math over large tabular files belongs in code execution. **Why B is wrong:** estimating from 50 rows drops 450 rows. **Why C is wrong:** public benchmarks don't compute Copperleaf's ledger. **Why D is wrong:** memory doesn't hold current CSVs.

**Q8. B.** *Domain 3 — Model and Effort Selection.* Match model capability and effort to task difficulty and stakes. **Why A is wrong:** wastes time and cost on routine formatting. **Why C is wrong:** skips checks on high-stakes comparisons. **Why D is wrong:** random selection ignores task fit.

**Q9. B.** *Domain 3 — Context and Memory Management.* Crowded context drops early instructions; a written summary in a fresh chat restores focus. **Why A is wrong:** adding more text to a full context worsens crowding. **Why C is wrong:** web search doesn't fix context crowding. **Why D is wrong:** removing constraints breaks the task.

**Q10. B.** *Domain 3 — Context and Memory Management.* An incognito/temporary chat isolates the test from saved memory and chat history. **Why A is wrong:** long threads carry prior context. **Why C is wrong:** memory and team history confound the test. **Why D is wrong:** the answer is already in that chat's context.

**Q11. A.** *Domain 3 — Capability Selection.* Connectors suit live, frequently changing sources (with scoped access). **Why B is wrong:** app memory is for preferences, not changing price lists. **Why C is wrong:** chat memory drifts. **Why D is wrong:** quarterly screenshots go stale immediately.

**Q12. B.** *Domain 3 — Model and Effort Selection.* Missing audience/tone instructions in the brief cannot be fixed by swapping to a bigger model. **Why A is wrong:** models can write clear emails when briefed. **Why C is wrong:** code execution is for computation, not tone. **Why D is wrong:** incognito changes history, not brief quality.

</details>

## My answers and key check

Answered all twelve timed (17 minutes, ~1.4 min/question) before opening the key: **11/12 (92%)** — missed Q5 (selected A before remembering offsetting row errors). All 12 keys and wrong-choice explanations verified against Part 0 (0.2.2, 0.4.2), Part I (2.4), and Part II (5.2, 6.1, 6.2, 8.2, 8.4).
