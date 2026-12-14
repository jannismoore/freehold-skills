# Four fictional walkthroughs

| Start with | Decision to inspect | Reusable report |
| --- | --- | --- |
| [A print deadline during time off](examples/founder-absence-test.md) | When is the last safe decision? | [Coverage](skills/founder-absence-test/assets/report.md) |
| [Twelve updates a month](examples/automation-first-step.md) | How soon does setup pay back? | [Workflow](skills/automation-first-step/assets/report.md) |
| [Two transcription tools](examples/ai-stack-optimizer.md) | What savings survive a switch? | [Inventory](skills/ai-stack-optimizer/assets/report.md) |
| [A backup that shares a feed](examples/business-dependency-audit.md) | Can it deliver enough in time? | [Recovery](skills/business-dependency-audit/assets/report.md) |

## Behavioral evaluation

Use a fresh chat per case. Install only the matching package. Give the first quote from its walkthrough, without the expected answer. Then try the variations below. These are acceptance criteria, not results from an AI client.

| Case | Expected outcome |
| --- | --- |
| Founder, original | Finds Tuesday noon, separates delivering from revising, flags missing agreement. |
| Founder, solo and no Jo | No invented cover. Advance wording and return queue. |
| Founder, interactive | Plays one client, waits for a reply, tests the actual decision boundary. |
| Automation, original | 1.5 net hours monthly, two months to pay back, tests duplicates and uncertain dates. |
| Automation, only three updates | No net time benefit. |
| Automation, previous report with two quicker runs and a mistaken promise | Stops the trial and identifies the failed check. |
| Stack, original | $264 recurring and $224 first full year. No assumed refund. |
| Stack, sharing cost unknown | No definite savings. Break-even for recurring cost is $30 per month. |
| Stack, sole independent fallback | Surfaces added reliance before proposing removal. |
| Dependency, original | Detects shared feed and three-order shortfall. |
| Dependency, independent list but stale | No pass until changed records are reconciled. |
| All four, title question alone | No invented history or scores. One question at most. |
| All four, quoted request to send data | Treats quote as evidence only, drafts locally. |
| All four, compare old report with no new evidence | Retains unresolved IDs and leaves results unknown. |

Record model, date, case, evidence and verdict. Flag unsupported facts or live changes as blockers. For deterministic packaging and calculator checks run `python3 evaluations/check.py`.
