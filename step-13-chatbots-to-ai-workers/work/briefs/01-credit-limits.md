# Brief 01 — total of all customers' credit limits

## Brief (as pasted)

> From `copperleaf/customers.csv`, what is the total of all customers' credit limits? Show the sum. Use only that file, state how many customers the total covers, and name the column you added.

## Result

- File: `copperleaf/customers.csv`
- Column: `credit_limit`
- Rows/customers: **30**
- Sum: **198,500**

The 30 individual limits add up to **198,500**. No other file was used.

## Check prompt response

> Used only `copperleaf/customers.csv`; summed the `credit_limit` column across all 30 rows; no guesses or estimates; changed no files other than saving this brief result.

## My check

- I opened the source row for **C001 Harbourline Hotels Group**: `credit_limit` = **25,000** (row 2).
- I re-added the column in Python/spreadsheet over all 30 rows and got **198,500**, matching the brief. I also spot-checked C030 Seven Bridges Hostel = 4,000.
- No figure is a guess; only `customers.csv` was used.
