# Freehold Founder Skills

**What still needs you every week, and what could run without you?**

[Choose a skill](#choose-a-skill) · [Try it in a chat](#try-it-in-a-chat) · [Optional provider checks](#optional-provider-checks) · [About Jannis](#about-jannis)

I used to spend about eight hours a month on bookkeeping across two companies, even though I already had a bookkeeper. I’ve since automated most of that work with AI.

If you’re wondering where to start in your own business, pick the question that feels most familiar. Each skill gives your AI a method to follow, a situation to rehearse and a report you can bring back next time.

## Choose a skill

| If you keep thinking… | Start here | What you can use today |
| --- | --- | --- |
| “I’d take a week off if I could leave my phone alone.” | [Founder Absence Test](#01-founder-absence-test) | A handoff note and a rehearsal for the request most likely to bring you back. |
| “I’m doing this again. Is it worth automating?” | [Automation Opportunity Finder](#02-automation-opportunity-finder) | A rule you can try with your current tools and a test for deciding whether to keep it. |
| “Do I really need both subscriptions?” | [AI Stack Optimizer](#03-ai-stack-optimizer) | A cost comparison and a trial before you switch. |
| “What if our backup fails too?” | [Business Dependency Audit](#04-business-dependency-audit) | A map of shared dependencies and a recovery rehearsal. |

## Try it in a chat

Start with one of the questions below. A rough description of your situation is enough. Each example shows the kind of decision you can expect.

### 01. Founder Absence Test

[Read the skill instructions](skills/founder-absence-test/SKILL.md) · [Try the browser audit](https://jannismoore.com/founder-freedom-audit)

```text
If I took next week off, what would pull me back in?
Draft a handoff and show me where it might break.
```

**Example** · A client asks for approved artwork and an earlier date for the next order. Your colleague can send the files. Only you can change a deadline.

| Can go ahead | Needs your decision |
| --- | --- |
| Send the approved version today. | Keep the agreed date. If the client needs an answer before you return, settle it before you leave. |

**A reply your colleague can use**

> Here are the approved files. The current delivery date still stands. I’ll flag your request for an earlier date for review when Jannis is back.

Working solo? The skill drafts a message to send before you leave and a short list of what to pick up when you return.

### 02. Automation Opportunity Finder

[Read the skill instructions](skills/automation-first-step/SKILL.md) · [Try the browser audit](https://jannismoore.com/automation-audit)

```text
What keeps interrupting me that I could simplify first?
Give me something I can try the next time it happens.
```

**Example** · Every Friday you chase project updates before writing to customers. The email takes five minutes. Finding out which dates are confirmed takes three conversations.

**A reusable note for the moment work changes**

```text
What changed?
What happens next?
Confirmed date, or “unknown”
Where was it confirmed?
```

If someone says “probably Thursday,” the date stays unknown. Leave it out of the customer draft.

**Keep it or drop it?** Over the next three Fridays, keep the note if it saves a follow-up at least twice without adding review or introducing mistakes. If it creates extra work, go back to the old process and change the question that failed.

### 03. AI Stack Optimizer

[Read the skill instructions](skills/ai-stack-optimizer/SKILL.md) · [Try the browser audit](https://jannismoore.com/ai-stack-review)

```text
Where am I paying twice for the same job?
Show me what I would lose by switching and how to test it first.
```

**Example** · A $360 annual transcription plan looks redundant. The replacement needs an $8 monthly add-on and $40 to migrate. That leaves **$224 in potential first-year savings** after switching. If the replacement mixes up who made each decision, keep the current tool. [See the trial](examples/ai-stack-optimizer.md).

### 04. Business Dependency Audit

[Read the skill instructions](skills/business-dependency-audit/SKILL.md) · [Try the browser audit](https://jannismoore.com/dependency-audit)

```text
Take one thing my business promises customers.
If the usual way of delivering it failed, would the backup hold up?
```

**Example** · Your backup spreadsheet pulls from the same feed as the dashboard. Even with an independent copy, switching takes 30 minutes. At six orders per hour you could handle **nine of twelve orders** before the deadline. [See the recovery rehearsal](examples/business-dependency-audit.md).

## Take the next step

| Ask for | What changes |
| --- | --- |
| A quick check | One decision, one usable draft and a test. |
| A deeper assessment | The AI compares evidence, flags assumptions and fills in a Markdown report. |
| Implementation | Ask for a desk note, workflow brief, switching trial or recovery card you can use today. |
| A review | Bring the old report and what happened. Ask which findings changed and what to reverse. |

I look at **Return** and **Independence** separately. If a change saves you three hours a week but leaves your whole business dependent on one provider, it’s worth seeing both sides before deciding. [How I score changes](https://jannismoore.com/scoring) · [All four worked reports and evaluation cases](EXAMPLES.md)

[Explore all four skills and their examples](https://jannismoore.com/skills)

## Optional provider checks

**“Before I switch, check whether a provider change would affect this plan.”**

If you ask for a check and have Freehold Intelligence connected, your AI can compare selected public software notices with the audit in your conversation. The skills work without the connector. If the service is unavailable, you still get your plan and a clear indication of what remains unverified.

| Skill | What to look for |
| --- | --- |
| AI Stack Optimizer | A change that affects the cost or timing of a switch |
| Automation Opportunity Finder | A limit that could interrupt a workflow trial |
| Business Dependency Audit | A change that could disrupt both the main path and its backup |
| Founder Absence Test | A retirement date that overlaps a planned handoff |

[Freehold Intelligence](https://jannismoore.com/intelligence) is a public, read-only connector. Your client may contact the service during tool discovery. You can decline the connection and use all four skills offline.

The check calls `get_provider_directory` and, for relevant coverage, `get_public_changes` with empty arguments. The server receives standard connection information and tool requests. Matching happens in your chat. A missing notice is inconclusive. [Privacy](https://jannismoore.com/privacy)

## What your AI can see

The skills use context available in your chat. If there’s little to go on, your AI can make a labeled assumption or ask a short question. A fictional example is enough to get started.

Each skill includes a guide and a report template. Your answers stay in your conversation with your AI provider. Freehold receives only the public lookup request when you use the optional check.

## About Jannis

I’m [Jannis Moore](https://jannismoore.com/about). I sold my first software company in 2023 and these days I’m building [Glaido](https://glaido.com/). I use it to dictate a fair amount of what I write.

In [Freehold](https://jannismoore.com/newsletter) I share how I set things up in my own businesses, how much time I get back and where I still have to step in.

[Free tools](https://jannismoore.com/free-tools) · [Website](https://jannismoore.com)

---

[Release notes](CHANGELOG.md) · [MIT License](LICENSE) · © 2026 Jannis Moore
