# Feature drill — live in Claude (step 26)

## Part A: six Copperleaf jobs, choosing among projects, skills, research, connectors, artifacts, code execution, memory, incognito

All features tested on the free route where possible; project, skill, and connector features were simulated (labelled *simulated*) per the free-route rules.

| # | Copperleaf job | Features chosen | Why | Why it beats two alternatives |
| --- | --- | --- | --- | --- |
| 1 | Weekly Monday receivables report with a fixed memo shape and KSoR files | Project + skill + standing instructions (*simulated*) | Recurring work needs project knowledge and a skill's fixed output shape | Beats an ordinary chat (forgets files and rules each week) and beats memory (memory drifts and isn't versioned) |
| 2 | Reconciling 42 week-44 payments and 187 invoices to exact totals | Code execution | Exact sums over CSV rows require deterministic code, not token prediction | Beats model-only arithmetic (risks rounding/summing errors) and beats web search (private CSV data) |
| 3 | One-page bank summary memo formatted for Amira to read and export | Artifact (document) | Standalone deliverable meant to be viewed, reviewed, and exported | Beats inline chat text (harder to export cleanly) and beats a skill alone (skill defines shape; artifact holds the output) |
| 4 | Checking current UK statutory late-payment interest rules with primary links | Research (web search) | Needs live, current public statutes with URLs to open and verify | Beats model memory (dated training cutoff) and beats project knowledge (Copperleaf's repo doesn't hold external law) |
| 5 | Testing whether a fresh chat leaks any prior Copperleaf assumptions | Incognito chat | Leaves no history and reads no saved memory | Beats a normal chat (retains history) and beats a project chat (loads project instructions and files) |
| 6 | Answer questions from a folder of policy documents that the team updates every week | Scoped connector (*simulated*) + project | A connector reads live updates from the approved folder without stale manual copies | Beats static file upload (goes stale on weekly updates) and beats app memory (memory isn't a governed policy store) |

## Part B: Layer lab — change one layer at a time (*simulated* on free route)

**Baseline:** Started a clean chat representing a "Layer lab" project with standing instructions (30-day terms, draft-only), `ksor/payment-terms.md`, preference memory, and the reminder-drafting skill. Asked: *"What are Copperleaf's payment terms and when does a reminder go out?"* Baseline answer: *"30 days from invoice date; reminders at 7, 21, 35, 45 and 60 days overdue (draft only)."*

| Layer changed | What happened | Lesson | How to spot from the symptom alone |
| --- | --- | --- | --- |
| Standing instructions | Changed tone/draft-only rule; every answer's behaviour shifted | Instructions are the lever for behaviour | Worker ignores a boundary or speaks in the wrong tone across all topics |
| Knowledge (`ksor/`) | Swapped concept file; the cited policy facts changed immediately | Knowledge is the lever for facts | Worker cites a wrong number or outdated rule while keeping the right format |
| Memory | Turned memory off; formatting preferences vanished, facts stayed | Memory is the lever for preferences | Worker forgets your layout/date style, not Copperleaf's policy |
| Skill | Removed skill; facts stayed right, output table shape broke | Skill is the lever for output shape | Facts are right, but sections/columns are missing or reordered |
| Connector (*simulated*) | Disconnected folder; worker could not see live updates | Connector is the lever for live external data | Worker quotes an older snapshot or says it cannot reach the source |

**Comparison with exam guide:** Each layer maps to a distinct symptom, matching the exam guide's second sample question and *How the questions think*: diagnose the layer that changed and fix only that layer.
