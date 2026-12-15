# Compare like with like

For each candidate list evidence, owner, frequency, minutes spent, avoidable portion, new review and maintenance. Mark missing values unknown. If speed is the wrong measure use interruptions or corrections. A required approval is a constraint.

Monthly net hours = runs × (old minutes − new minutes including checks) / 60 − monthly maintenance hours. Annualize only stable recurrence. Separate setup. Time payback in months = setup hours / positive monthly net hours. No time payback if the denominator is nonpositive. Calculate cash payback separately. For ranges pair conservative gains with highest costs and show assumptions. If ranking depends on a guess, give the break-even condition instead.

## Build brief

Specify input and output fields, branching logic, a stable event identifier, behavior on repeats, a way to see failures, approval before external effects, and a rollback to the original process. Map steps to the user's chosen stack only when known. No automatic retries of uncertain external effects.

For an AI step supply a ready-to-copy instruction that separates source material from instructions, requires supporting evidence for each field and returns unknown when ambiguous. Try a conflicting date, a repeated record and a missing source. Give expected results before the user runs anything.

## Optional Freehold move scores

Assess a proposed change separately from an observed result. Use the user's supplied annual figures only. Unknown is different from zero. Never request financial details just to fill a score.

- Return = 100 × (annual net recurring USD benefit / positive annual profit in USD + net annual hours recovered / positive annual working hours). Clamp to 0–10 and round half up to one decimal. Report underlying losses even when clamped. Keep one-time setup separate.
- Independence = stakes × (after − before), clamped to 0–10. Stakes are 1 for convenience, 2 for slowed workflow, 3 for stopped function, 4 for stopped revenue, 5 for personal lockout. Use established Exposed = 0, Fragile = 1, Solid = 2 ratings only. If the move adds a dependency, score zero and explain. If ratings are missing describe the effect without scoring.
- Never combine the two or infer a five-pillar rating. Show calculations and source assumptions. Compare the same unit, period and scope on review.

## Check the arithmetic in chat

For a fictional process that used to take 15 minutes and now takes 5, each run saves 10 minutes. Assume 30 minutes of monthly upkeep and three hours of setup.

| Monthly runs | Gross time back | Net after upkeep | Time to recover setup |
| --- | --- | --- | --- |
| 12 | 120 minutes | 90 minutes | 2 months |
| 3 | 30 minutes | 0 minutes | No payback |
| 2 | 20 minutes | Loss of 10 minutes | No payback |

Show the calculation with the user’s actual units. If inputs are missing, identify the break-even condition. If a duration is negative or not finite, ask for a correction. Round only the final result.
