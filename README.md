# ![Freehold Founder Skills by Jannis Moore](docs/freehold.svg)

<p align="center">
  <strong>What still needs you every week, and what could run without you?</strong>
</p>

<p align="center">
  <a href="#choose-a-skill">Choose a skill</a> &nbsp; · &nbsp;
  <a href="#try-it-in-a-chat">Try it in a chat</a> &nbsp; · &nbsp;
  <a href="#install-a-skill">Install</a> &nbsp; · &nbsp;
  <a href="#about-jannis">About Jannis</a>
</p>

I used to spend about eight hours a month on bookkeeping across two companies, even though I already had a bookkeeper. I’ve since built an AI agent to do most of that work.

If you’re wondering where to start in your own business, pick the question that feels most familiar. Each skill gives your AI a method to follow, a situation to rehearse and a report you can bring back next time.

## Choose a skill

| If you keep thinking… | Start here | What you can use today |
| --- | --- | --- |
| “I’d take a week off if I could leave my phone alone.” | [**Founder Absence Test**](#01-founder-absence-test) | A handoff note and a rehearsal for the request most likely to bring you back. |
| “I’m doing this again. Is it worth automating?” | [**Automation Opportunity Finder**](#02-automation-opportunity-finder) | A rule you can try with your current tools and a test for deciding whether to keep it. |
| “Do I really need both subscriptions?” | [**AI Stack Optimizer**](#03-ai-stack-optimizer) | A cost comparison and a trial before you switch. |
| “What if our backup fails too?” | [**Business Dependency Audit**](#04-business-dependency-audit) | A map of shared dependencies and a recovery rehearsal. |

## Try it in a chat

Open the **skill instructions** below. Copy everything after the second `---` into a chat where your AI already has useful context. Add the question in the code block and send both together. You can also use the shorter browser audit linked under each example.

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
| A deeper assessment | The AI compares evidence, flags assumptions and fills in a Markdown report. Include the guide and report from the skill folder if you’re copying by hand. |
| Implementation | Ask for a desk note, workflow brief, switching trial or recovery card you can use today. |
| A review | Bring the old report and what happened. Ask which findings changed and what to reverse. |

I look at **Return** and **Independence** separately. If a change saves you three hours a week but leaves your whole business dependent on one provider, it’s worth seeing both sides before deciding. [How I score changes](https://jannismoore.com/scoring) · [All four worked reports and evaluation cases](EXAMPLES.md)

## Install a skill

### Claude Code

Install all four skills as one plugin from the Freehold marketplace. Run this inside Claude Code.

```text
/plugin install freehold --marketplace jannismoore/freehold-skills
```

If your version uses two steps, run `/plugin marketplace add jannismoore/freehold-skills` and then `/plugin install freehold@jannismoore-freehold`. Start a new session and try one of these prompts.

| Command | Try it with |
| --- | --- |
| `/freehold:founder-absence-test` | I run a studio alone. Rehearse a week away with a client deadline on Thursday. |
| `/freehold:automation-first-step` | I chase missing dates every Friday. Help me test a better routine. |
| `/freehold:ai-stack-optimizer` | Compare two transcription tools without losing speaker labels. |
| `/freehold:business-dependency-audit` | My backup dashboard uses the same feed. Test a fallback on paper. |

[Browse examples and download individual skills](https://jannismoore.com/skills). No API key, connector or Freehold account is required. The optional time calculator needs Python 3. The same calculation works in chat.

### Other agents and individual skills

Run this in your project to choose the skills you want and the agent you use.

```sh
npx skills add jannismoore/freehold-skills
```

Prefer to try a question first? [Explore the free browser tools](https://jannismoore.com/free-tools).

<details>
<summary><strong>Skills CLI</strong> · Install one skill directly from GitHub</summary>

Run the command for the skill you want.

```sh
npx skills add jannismoore/freehold-skills --skill founder-absence-test
```

```sh
npx skills add jannismoore/freehold-skills --skill automation-first-step
```

```sh
npx skills add jannismoore/freehold-skills --skill ai-stack-optimizer
```

```sh
npx skills add jannismoore/freehold-skills --skill business-dependency-audit
```

Automation Opportunity Finder keeps its original installation name, `automation-first-step`. Choose your agent when prompted. Try the matching question above in a new conversation. [Skills CLI documentation](https://skills.sh/docs)

</details>

<details>
<summary><strong>Manual install</strong> · Copy a folder or create a ZIP</summary>

Copy one folder from [skills/](skills/) into your agent’s skills directory. Keep the folder name and its `SKILL.md` together.

For a client that accepts ZIP uploads, create an archive from a committed skill folder with Git. Substitute your chosen folder name in both places.

```sh
git archive --format=zip --output=founder-absence-test.zip HEAD:skills founder-absence-test
```

Upload the resulting ZIP from the repository root. Each archive contains one skill.

</details>

## What your AI can see

The skills use context available in your chat. If there’s little to go on, your AI can make a labeled assumption or ask a short question. A fictional example is enough to get started.

Each folder contains the skill, a guide and a report template. The automation folder also includes an optional offline Python calculator. No skill requires a Freehold login or sends your answers to us. Your AI provider handles the conversation under its own settings. The installer has separate telemetry settings. You decide what to share, send or change.

## About Jannis

I’m [Jannis Moore](https://jannismoore.com/about). I sold my first software company in 2023 and these days I’m building [Glaido](https://glaido.com/). I use it to dictate a fair amount of what I write.

In [Freehold](https://jannismoore.com/newsletter) I share how I set things up in my own businesses, how much time I get back and where I still have to step in.

[Free tools](https://jannismoore.com/free-tools) &nbsp; · &nbsp; [YouTube](https://www.youtube.com/@jannismoore) &nbsp; · &nbsp; [Website](https://jannismoore.com)

---

<sub><a href="CHANGELOG.md">0.3.0</a> · <a href="LICENSE">MIT License</a> · © 2026 Jannis Moore</sub>
