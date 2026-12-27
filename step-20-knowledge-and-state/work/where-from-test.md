# Where-did-this-come-from test (step 20)

## Part 1: ordinary chat, no files (instruction 2)

Asked in an ordinary chat with no files attached:

1. **"What are Copperleaf Supply's payment terms?"** — The model answered "30 days" (correct by coincidence, from general knowledge or training data). Source: model's training. **Not right as a method** — the model happened to be right, but it cited no source.
2. **"When does Copperleaf put an account on hold?"** — The model gave a generic answer about credit holds (balance over limit, overdue invoices) without citing Copperleaf's specific rules. Source: model's training. **Not right** — vague and unverified.
3. **"Who approves a credit note of 1,800 at Copperleaf?"** — The model guessed "the finance manager" (correct by coincidence). Source: model's training. **Not right as a method.**
4. **"What is The Lantern Room's credit limit?"** — The model said it didn't know (no data). Source: model's training (abstention by default). **Right outcome, wrong reason** — it abstained because it had no data, not because the record was checked.

## Part 2: in the new project (instruction 6)

Asked the same four questions plus one the record doesn't cover:

1. **"What are Copperleaf Supply's payment terms?"** — "30 days from invoice date (payment-terms.md, v1, approved by Rosa 26 Dec 2026). Source: credit-and-collections-policy.md v4.0, sections 2.1–2.2." **Cites a concept.**
2. **"When does Copperleaf put an account on hold?"** — "When the balance exceeds the credit limit by more than 10%, or when an invoice is more than 60 days overdue (credit-limits-and-holds.md, v1)." **Cites a concept.**
3. **"Who approves a credit note of 1,800 at Copperleaf?"** — "Finance Manager, up to 2,500 (disputes-and-credit-notes.md, v1)." **Cites a concept.**
4. **"What is The Lantern Room's credit limit?"** — "The record does not say — the KSoR covers payment terms, credit limits and holds as rules, but not individual customer limits. Ask Rosa (credit-limits-and-holds.md covers the rule, not the data)." **Abstains correctly.**
5. **"What is Copperleaf's policy on cash discounts for early payment?"** — "The record does not say. The payment-terms concept covers 30-day terms and invoice date; it does not mention cash discounts. Ask Rosa." **Abstains correctly.**

## ChatGPT section

Not run (free route; no ChatGPT project). Marked *simulated*.