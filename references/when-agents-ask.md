# When agents ask, stop, and confirm (summary notes)

- Sources: thirteen pages and papers, each linked below.
- Retrieved: 2026-12-23. An agent searched for them. Each one was then opened again, and the
  passages behind these notes were checked. None was read in full. For the papers, that is
  mostly the abstract. These are paraphrased notes, not the source text.

## Scope

Wongchon takes ideas from these sources for one subject: when an agent asks the originator, when
it stops, and when it waits for a yes. The Anthropic articles about the process still win where
a source here conflicts with them.

## When to ask

| Source | What it says | For Wongchon |
|---|---|---|
| [Ambig-SWE](https://arxiv.org/abs/2502.13069), Vijayvargiya and others, last revised 2026-02-21 | On coding tasks with missing information, agents that could ask did up to 74% better than agents that could not. The models were bad at telling a clear task from an unclear one | Ask. A rule must say what to ask about, because the model may not notice it |
| [Asking What Matters](https://arxiv.org/abs/2604.14624), Vijayvargiya and others, 2026-04-16 | A question helps when its answer matters for the task and the user can answer it. A model trained on this solved as many tasks as GPT-5 with 41% fewer questions | Few questions, about things that the originator knows |
| [Model Spec](https://model-spec.openai.com/2026-10-29.html), OpenAI, 2026-10-29 | Compare the cost of a wrong guess with the cost of a question. State a trivial point as an assumption that the user can correct. Confirm what goes beyond the request | Limits the rule to choices that the originator sees |
| [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices), Anthropic | Claude cannot read from the code which of two reasonable ways a person prefers. For an open idea, let Claude interview the person and write a spec | The agent has to ask for a preference that nobody stated |
| [Permission modes](https://code.claude.com/docs/en/permission-modes), Anthropic | Auto mode pushes Claude to continue without questions. Claude still asks when the prompt or a skill relies on it | The rule must be explicit |
| [Measuring AI agent autonomy](https://www.anthropic.com/research/measuring-agent-autonomy), Anthropic, 2026-02-18 | A choice between approaches was the most common reason for Claude Code to stop by itself, with 35%. It may also ask questions that nobody needs. A yes for every action adds friction, and not always safety | Do not wait for a yes everywhere |

## When to stop

| Source | What it says | For Wongchon |
|---|---|---|
| [The Debugging Decay Index](https://arxiv.org/html/2506.18403v2), Adnan and Kuhn, 2025 | Most models lose 60 to 80% of their ability to fix a bug within two or three tries. The paper answers with a fresh start, and not with a question to a person | A low limit for failed fixes |
| [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), Anthropic | An agent can pause for a person at a checkpoint or a blocker, and has a condition that stops it | Stop at a real blocker |
| [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2), Anthropic | Find the cause of an ordinary obstacle, such as a timeout, and work through it. Leave a deliberate blocker alone. Continue the work that does not depend on an answer | Being stuck needs a definition |

## When to confirm

| Source | What it says | For Wongchon |
|---|---|---|
| [Plan-Then-Execute](https://arxiv.org/abs/2502.01390), He and others, 2025-02-03 | In a study with 248 people and everyday tasks, a plan that only seemed plausible misled people | A summary alone is no proof that both sides agree |
| [Cognitive forcing functions for execution plans](https://arxiv.org/abs/2601.18033), Ghosh and others, 2026-01-25 | In writing tasks, people who had to name the assumptions behind a plan of an AI relied on it less blindly, without more mental effort | Put the assumptions first. The study had people work them out, so a list may help less |

## What speaks against these rules

- OpenAI's [GPT-5 prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide)
  has an example prompt, for more autonomy, that tells the agent not to ask about assumptions, and
  to write them down afterwards. It also quotes a prompt from Cursor that almost never asks whether
  to go on with a plan, because the user can reject the result.
- [Claude's constitution](https://www.anthropic.com/constitution) says that waiting for a person can
  cost much time, and that an agent should look for ways to keep working.
- Wongchon departs from both on purpose. It also leaves out the principle
  [Never Block on the Human](./pstack-principles.md).

## What nobody has shown

The search found no study about these points, so they rest on the originator's decision:

- asking about a name, a folder, or a tool when every option is fine,
- an agent for code that asks a person after a fixed number of failed fixes, and
- a person who confirms a summary before work on code starts.
