# Freehold Founder Skills

> “I can share the approved files today. The agreed date still stands. I’ll leave the earlier date for review when the founder returns.”

A client asks for two things. Your colleague can handle one. **Founder Absence Test** helps you draw that line before you go offline.

| Ask your AI | Choose | Leave with |
| --- | --- | --- |
| Could I take a week off? | [Founder Absence Test](skills/founder-absence-test/SKILL.md) | A coverage note and an exception to rehearse, even if you work alone |
| What should I automate first? | [Automation First Step](skills/automation-first-step/SKILL.md) | A reusable rule and a way to decide after three tries |

## Try it once

Use the [founder freedom audit](https://jannismoore.com/founder-freedom-audit) or [automation audit](https://jannismoore.com/automation-audit) for a one-off prompt. To try the full skill without installing, paste the instructions below its metadata into a familiar chat followed by your question.

## Install one

From a project where you want the skill available, point the [Skills CLI](https://skills.sh/docs) at your local checkout. Replace the path with your own. Choose one line.

```sh
npx skills add /path/to/freehold-skills --skill founder-absence-test
npx skills add /path/to/freehold-skills --skill automation-first-step
```

For manual installation, copy just the chosen folder under skills/ into your client's skills directory. For clients accepting ZIP uploads, run the following from the skills directory, substituting the other folder name if needed.

```sh
zip -X ../founder-absence-test.zip founder-absence-test/SKILL.md
```

## What stays in your chat

Each skill is one Markdown file. Neither includes scripts, tracking, connected apps or a Freehold account requirement. Your AI provider handles your conversation under its own settings. The installer has its own telemetry settings. Use fictional names and leave out sensitive records.

[See two worked examples and test cases](EXAMPLES.md). These skills draft suggestions. Verify actual permissions and commitments before using them.

I’m [Jannis Moore](https://jannismoore.com/about). In [Freehold](https://jannismoore.com/newsletter) I write about what I use AI for and what I still do myself.

**Private preview · 0.1.0** — Initial pair of standalone skills. All rights reserved pending a release license.
