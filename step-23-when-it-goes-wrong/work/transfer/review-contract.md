# Review contract — supplier quote comparison (transfer challenge, step 23)

**Committed before the run.**

## What must be checked

- Every quote is compared against every policy rule.
- The recommendation follows the policy (cheapest that meets the spec, unless quality differs materially).
- Any quote that fails a rule is named with the rule it breaks.

## Evidence

- The comparison table, the rule-by-rule check, and the recommendation with the deciding factor.

## Success

- All three quotes checked against all six rules.
- The recommendation is the cheapest quote that passes all rules.
- Any quality difference is noted and justified.

## What stops the worker

- A quote missing a required field (price, terms, delivery, trading since).
- A conflict between the quotes and the policy that can't be resolved from the files.