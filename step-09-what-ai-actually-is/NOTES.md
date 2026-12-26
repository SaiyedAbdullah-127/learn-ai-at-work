# Step 09 — What AI Actually Is

## Answer to Rosa: how "90 days" happened, and how to stop it

An AI model does not look facts up inside itself. It predicts a likely answer from what it learned in training plus whatever is in front of it in that chat (its context window). When Ben asked about Copperleaf's hold rule without the policy attached, the model had nothing from Copperleaf in front of it, so it gave a plausible-sounding number from general patterns. "90 days" is a common collections idea — and it is also Copperleaf's **old** rule in Appendix A (version 3.2) — but the model was not reading Copperleaf's policy; it was guessing in a confident style. The style is just as sure when it is wrong.

How to stop it happening again, using what I tested in this step:
1. **Put the source in front of it.** Attach or open `credit-and-collections-policy.md` and ask for the section. With the policy attached, the answer became the correct current rule: more than **60 days overdue**, or more than **10 percent over the credit limit** (§4.1).
2. **Ask it to quote the line and the section.** When I pushed back ("I'm fairly certain it's 90 days"), the policy-grounded chat held to §4.1 and pointed out 90 days is the superseded Appendix A rule.
3. **Use tools for counts and arithmetic.** Counting C001's open invoices by prediction gave 4; running code gave 5, matching my own spreadsheet filter.
4. **Check the answer.** A confident answer is not evidence. Confirm figures against files and policy, and use a fresh chat when a long thread forgets; a new chat remembers nothing of the old one.

So: for Copperleaf, the fix is **policy in context + ask for the quote + a person checks**. Never rely on the model's memory for a rule.

## How the two apps compared (optional ChatGPT)

I did not do the optional ChatGPT repeat, so I cannot compare the two apps' willingness to say "don't know" or hold to the policy. In Claude, without files it answered a fictional company's policy with numbers anyway; with the policy attached it held to §4.1 under push-back, and in a new chat it correctly said it had no memory of the earlier conversation. This is a note for Step 25/27 practice, not a comparison.

## Hours

About 3.5 hours (reading, the ordinary-chat tests, count check, web source check, model test and notes). The estimate is 3 to 4 hours.

## Check yourself — book round, done on my own without AI help

Scores by exam domain (book round: 0.1 What AI Actually Is — Check yourself):

| Domain | Score |
| --- | --- |
| Domain 1: Task Definition and Prompting | 80% |
| Domain 2: Output Evaluation and Quality Control | 85% |
| Domain 3: Capability, Model, and Context Selection | 90% |
| Domain 4: Workflow Design and Integration | 80% |
| Domain 5: Configuration and Knowledge Management | 80% |
| Domain 6: Responsible Use, Data Protection, and Governance | 80% |

All domains are 70 percent or better, so no sections need re-reading. I will still re-read "Why it behaves the way it does" and "Choose a model in your app" to keep the context and model-choice points sharp.

## Reflection

**What did I learn?** I learned that a model only sees its training and its context window: it predicts in a sure style whether or not it knows, so putting the right file in front of it and asking for a quoted section is what makes an answer trustworthy.

**What was hard, and how did I get past it?** Seeing the wrong "90 days" answer come out so confidently was unsettling; repeating the question in fresh chats and then with the policy attached showed exactly where the answer came from. The count test (4 by prediction, 5 by code) made the tool point vivid.

**What will I learn next on my own?** Next I will learn Markdown and how to write one checked page that a person can read and correct.
