# agent-skills (summary notes)

- Source: agent-skills 0.6.20 by Addy Osmani,
  <https://github.com/addyosmani/agent-skills>, commit
  `6d9652ef3c1d10676d2bd61284e66c86cd3c6b41` (2026-12-19). MIT license.
- Files: `docs/skill-anatomy.md`, `evals/README.md`, and the skills `interview-me`,
  `spec-driven-development`, `planning-and-task-breakdown`, and
  `doubt-driven-development`.
- Retrieved: 2026-12-22. These are paraphrased notes, not the source text.

## Scope

agent-skills covers the whole development lifecycle with more than twenty skills.
Wongchon takes ideas from it for three skills only: the ones that write an
[intent, a spec, and a plan](../conventions/artifacts.md). The Anthropic articles
define the process, and they win where the two conflict.

## What Wongchon takes

| Idea | Source | In Wongchon |
|---|---|---|
| Ask one question per turn and offer your own guess | `interview-me` | The same. The question also says what the agent found. |
| Do not accept a fine-sounding word as a goal | `interview-me` | Ask what the person would see if it were true. |
| Do not interview when nobody is there | `interview-me` | The skill stops and lists its questions. |
| Show assumptions before writing | `spec-driven-development` | Sort them into facts, design choices, and a person's decisions. |
| Turn a vague wish into criteria that can be tested | `spec-driven-development` | The "Done when" list of an intent, and the proof of a plan. |
| Notice a request that holds several products | `spec-driven-development` | Propose the parts, and ask which one comes first. |
| Do the risky work early, in small steps that can each be verified | `planning-and-task-breakdown` | The order of work in a plan. |
| Let a reviewer without the author's reasoning test the work | `doubt-driven-development` | The fresh reader. |
| A skill holds steps and ends with evidence | `docs/skill-anatomy.md` | The check, the reader's findings, and the PR body. |
| Test a skill's trigger, and test it under pressure | `evals/README.md` | The eval cases for starting, staying silent, and keeping steps. |

## What Wongchon changes

- **No confidence number.** The interview there ends at a percentage. Here it ends
  when no answer could change the artifact.
- **The reviewer uses the draft instead of attacking it.** The reader tries to do the
  next stage's work and reports what is missing. One round is the default, not up to
  three.
- **Answers to excuses come from evidence.** The skills there have a table of excuses
  and replies. Wongchon adds one only for an excuse that appeared in an eval or in
  real use.
- **The eval tool.** That project has its own runner. Wongchon uses the one in Claude
  Code, which also compares the result with an agent that has no skill.

## What Wongchon leaves out

- **Approval in the conversation.** Merging the artifact is the approval.
- **One specification that is updated forever.** Each change has its own record, and
  the conventions hold the rules in force.
- **Its file names and document templates.** Wongchon has its own
  [templates](../conventions/templates/).
- **Support for other coding agents.** The
  [foundation intent](../changes/intents/0001-wongchon-foundation.md) limits Wongchon to Claude
  Code.
- **The skills for building, testing, and shipping.** Wongchon has no skills for those
  stages yet.
