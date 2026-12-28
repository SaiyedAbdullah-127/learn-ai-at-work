# Defence script — step 23 (when it goes wrong)

## What I built
An incident report tracing a failed run to its cause (an ambiguous brief that said "the credit-limit sheet" without naming `customers.csv`), a corrected rerun, and a transfer challenge applying the same brief, review contract and envelope to a purchasing job.

## What I checked
The failed run's output contradicted the policy on 3 rules. The rerun produced correct output. The transfer job's output was checked against its own review contract.

## What I would do differently
I would name the exact file (`copperleaf/customers.csv`, current) in the brief from the start.

## Defence video
`https://drive.google.com/file/d/19MyVxrlO8sPMcOeaixGh2XGmt5neg4ss/view?usp=drive_link`