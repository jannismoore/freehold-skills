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

If you’re wondering where to start in your own business, these two skills give your AI a way to work through that question with you. Each is a short set of instructions you can read, copy or save for next time.

## Choose a skill

| If you keep thinking… | Start here | What you can use today |
| --- | --- | --- |
| “I’d take a week off if I could leave my phone alone.” | [**Founder Absence Test**](#01-founder-absence-test) | A handoff note and a rehearsal for the request most likely to bring you back. |
| “I’m doing this again. Is it worth automating?” | [**Automation First Step**](#02-automation-first-step) | A rule you can try with your current tools and a test for deciding whether to keep it. |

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

### 02. Automation First Step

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

[Explore both fictional cases and the evaluation checklist →](EXAMPLES.md)

## Install a skill

If you want to reuse a skill, choose the method that fits your AI. Each folder works on its own.

<details>
<summary><strong>Skills CLI</strong> · Install from a local checkout</summary>

From the project where you want to use the skill, run one command below. Replace the path with the location of your checkout of this repository.

```sh
npx skills add /path/to/freehold-skills --skill founder-absence-test
```

```sh
npx skills add /path/to/freehold-skills --skill automation-first-step
```

Choose your agent when prompted. Try the matching question above in a new conversation. [Skills CLI documentation](https://skills.sh/docs)

</details>

<details>
<summary><strong>Manual install</strong> · Copy a folder or create a ZIP</summary>

Copy one folder from [skills/](skills/) into your agent’s skills directory. Keep the folder name and its `SKILL.md` together.

For a client that accepts ZIP uploads, run the matching command from the root of this checkout on macOS or Linux.

```sh
(cd skills && zip -X ../founder-absence-test.zip founder-absence-test/SKILL.md)
```

```sh
(cd skills && zip -X ../automation-first-step.zip automation-first-step/SKILL.md)
```

Upload the resulting ZIP from the repository root. Each archive contains one skill.

</details>

## What your AI can see

The skills use context available in your chat. If there’s little to go on, your AI can make a labeled assumption or ask a short question. A fictional example is enough to get started.

Each skill is one Markdown file. Neither includes scripts, tracking or a connection to Freehold. Your AI provider handles the conversation under its own settings. The installer has separate telemetry settings. You decide what to share, send or change.

## About Jannis

I’m [Jannis Moore](https://jannismoore.com/about). I sold my first software company in 2023 and these days I’m building [Glaido](https://glaido.com/). I use it to dictate a fair amount of what I write.

In [Freehold](https://jannismoore.com/newsletter) I share how I set things up in my own businesses, how much time I get back and where I still have to step in.

[Free tools](https://jannismoore.com/free-tools) &nbsp; · &nbsp; [YouTube](https://www.youtube.com/@jannismoore) &nbsp; · &nbsp; [Website](https://jannismoore.com)

---

<sub>Private preview · 0.1.0 · All rights reserved pending a release license.</sub>
