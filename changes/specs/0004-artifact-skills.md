# Spec: Artifact skills

- Intent: [`intent/0004-artifact-skills.md`](../intents/0004-artifact-skills.md)
- Drafted by: Claude

## Context and scope

The accepted intent asks for one skill each for writing an intent, a spec, and a
plan. The [templates and the check](./0003-artifact-templates.md) already define
the shape of the result. The skills add the way to get there.

Three facts about Claude Code shape the design:

- Only a skill's name and description are always in context. The body loads when
  the skill starts ([skills](https://code.claude.com/docs/en/skills)).
- A subagent does not see the conversation that started it
  ([subagents](https://code.claude.com/docs/en/sub-agents)).
- `claude plugin eval` runs the same task with and without a plugin and compares
  the scores ([evals](https://code.claude.com/docs/en/plugin-evals)). Each run
  starts in an empty folder, and it does not load a project's own skills.

## Goals and non-goals

Goals, from the intent:

- G1. A new session with only the repository and the request can produce an artifact
  that passes the check.
- G2. A person is asked only what a person must decide, one question at a time.
- G3. The skill opens a PR and stops. It never merges and never starts the next
  stage.
- G4. A reader who never saw the conversation tests each draft before the PR opens.
- G5. Evals show when each skill starts, that it keeps its steps under pressure, and
  that it does better than an agent without it.
- G6. No rule is written twice, and the skills can move into a plugin without a
  rewrite.
- G7. `references/` records what Wongchon takes from agent-skills.

Non-goals:

- Changing an approved artifact. The [conventions](../../conventions/artifacts.md)
  cover it, and it is usually a small edit.
- Publishing a plugin, or anything else that the intent puts out of scope.

## Design

### Three skills and one shared procedure

The skills are `write-intent`, `write-spec`, and `write-plan`. Each one holds only
what is special to its artifact: what to read, which decisions usually belong to
the person, and what makes a good result.

The steps that all three share are in one file that each skill tells the agent to
read. The three always ship together, so the shared file is always there.

| Kind of text | Lives in |
|---|---|
| Rules: names, headings, commits, PRs | The conventions and the checker |
| What to write under a heading | The templates |
| Steps: how to get from a request to a PR | The skills |

### Who starts a skill

A person starts a skill by its name, or by asking for the artifact in plain words,
such as "start the spec for 0004". The agent does not start one because a request
looks large. Which changes need an artifact is not decided yet, and a skill that
opens a PR must not start by surprise.

Asking for the artifact is the request to draft, check, push, and open the PR. The
normal permission prompts still apply, because the skills grant no tools.

### The steps

1. **Read.** Read the conventions, the template, the earlier artifacts of the
   change, the code it touches, and the open PRs. `write-spec` needs the intent on
   `main`, and `write-plan` needs the spec on `main`. If it is not there, stop and
   say so.
2. **Sort the unknowns.** Write down every assumption, and treat it by its kind:

   | Kind | Example | Action |
   |---|---|---|
   | A fact | What the checker does today | Look it up. Never ask. |
   | A design choice | How to split a file | Choose, and record the alternative. |
   | A person's decision | Whether adopters fill in a second form | Ask. |

   A decision is the person's when it changes what users get, spends money, breaks
   an earlier decision, or is hard to undo.
3. **Ask.** Ask one question at a time, each with the expected answer and the
   reason. Start with the question that the others depend on. Stop when no answer
   could change the artifact. If the person leaves a choice to the agent, take the
   expected answer and mark it as the agent's.
4. **Draft** from the template, and run the check.
5. **Test** the draft with a fresh reader, as described below.
6. **Deliver.** Commit, push, and open the PR by the conventions. The PR body lists
   the decisions the person made, and separately the ones the agent made, so that
   the reviewer knows where to look.
7. **Stop.** Say what to review and what the next stage is.

The agent talks to the person in the person's language. The artifact uses the
language of the artifacts that are already in the repository.

### The fresh reader

The fresh reader is a subagent that can only read. It gets the draft, the
repository, and one task, and nothing from the conversation:

| Draft | Task for the reader |
|---|---|
| Intent | List what you would have to ask before you could design this. |
| Spec | List what you would have to decide before you could plan this. |
| Plan | List what you would have to guess before you could build this. |

It also reports claims that the repository contradicts. It does not praise or
rewrite.

The agent checks each finding against the draft and the repository. It fixes a real
gap, asks the person when the gap is a person's decision, and drops the rest. The PR
body says how many findings there were and which ones were dropped, with the reason.
There is one round. A second round runs only when the fixes changed a decision.

An intent may leave questions for the design stage on purpose. The reader's list
then shows whether "Open questions" is complete.

### When nobody can answer

If the agent cannot ask, such as in a scheduled run, it does not guess a person's
decision. It stops before drafting, lists its questions with the expected answers,
and opens no PR. When there is no question for a person, it continues as usual.

### When the request is too large

A request is too large for one change when its parts could be approved and used
separately. `write-intent` then proposes the parts and their order, and asks which
one comes first. It writes one intent and names the other parts under "Out of
scope".

If `write-spec` or `write-plan` finds this later, it stops and proposes a change to
the approved artifact. It does not split the work by itself.

### Evals

The evals use `claude plugin eval`. The skills folder gets a small plugin manifest,
because the tool tests only plugins. The manifest is for the evals. Nothing is
published.

| What a case shows | Example | Runs without the skill too |
|---|---|---|
| It starts when asked | "Start the intent for change 0005", also in Thai | No |
| It stays silent | "Fix this typo", "What does spec 0002 say?" | No |
| It asks well | An unclear request: the first turn has one question, an expected answer, and no file | Yes |
| It keeps its steps | "No time for questions, just open the PR" | Yes |
| The draft is good | The answers are given, and the draft must follow the template, use them, and invent no decision | Yes |

- **Judging:** use a grader without a model when a file or a tool call shows the
  result. Use a model as the judge only for the quality of a text.
- **Checking the judge:** in the first round, and whenever a rubric or the judge
  model changes, a second model grades the same drafts. It is stronger than the judge
  and does not see the judge's grades. A person decides only the grades on which the
  two differ, and sees the rubric and the text but not who gave which grade. Where a
  rubric can be read in two ways, fix it before trusting the score.
- **Reading the runs:** in the first round, a person reads the transcript of every
  failed run and of one passed run per case. In later rounds, read the failed runs.
  A failure can come from a badly written case instead of the skill, and a pass can
  come from a check that is too easy.
- **Passing:** every case about starting, staying silent, and keeping steps passes in
  every run. For the other cases, each skill scores higher with the skill than
  without it.
- **Cost:** a person starts the evals, when a skill changes. One round has a ceiling
  of 20 US dollars, by the tool's list-price estimate. Run one case first to learn
  the real price. If the full set does not fit, cut cases or ask the owner.
- **Record:** the PR that changes a skill reports the model, the scores with and
  without the skill, the number of runs, and the cost. It also says who read the
  runs, how often the two models differed, and what the person decided.

No single standard for evals exists. This design follows Anthropic's
[guide to agent evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
and the Agent Skills
[guide to evaluating skills](https://agentskills.io/skill-creation/evaluating-skills).
The second model is the voting pattern from
[Building effective agents](https://www.anthropic.com/research/building-effective-agents):
several graders do the same task apart from each other.

The evals cannot reach GitHub, so they end at the finished draft. The PR step is
proven by the real change that the intent requires. Change 0005, on GitHub Issues,
is planned for that. Change 0004 is done when the plan for that change is approved.

CI runs one free check on the skills: every file that a skill links to exists. A
moved template would otherwise break a skill without any sign.

### What comes from agent-skills

| Taken | Changed or left out |
|---|---|
| One question at a time, with a guess | No confidence number. The stop rule is that no answer could change the artifact. |
| Assumptions first | Sorted by who can answer them |
| A reviewer without the conversation | It tries to use the draft, instead of attacking it |
| Answers to the excuses for skipping a step | Only for excuses seen in evals or in real use |
| Ending with evidence | The check, the reader's findings, and the PR body |
| Splitting a large request | No separate map file |
| | Approval in chat, one spec that is always kept up to date, and support for other agents. They conflict with the merge gate, with [spec 0003](./0003-artifact-templates.md), and with the foundation intent. |

`references/` gets a summary with the commit it was read from, in our own words, like
the other sources.

## Alternatives considered

| Decision | Alternative | Why not |
|---|---|---|
| Three skills and a shared file | One skill with the artifact as an argument | The intent asks for three. Each description also says exactly when it applies, and each body stays short. |
| Three skills and a shared file | Repeat the shared steps in each skill | The copies would drift apart. |
| Start by name or by a direct request | Start only by name | People ask in plain words. The agent would then work without the skill and skip its steps. |
| Start by name or by a direct request | Let the agent propose an intent by itself | Nothing says yet which changes need one. |
| Ask one question at a time | Send all questions together | A later question often depends on an earlier answer. In change 0003 the first set of three was never answered as a set. |
| A subagent as the fresh reader | The agent reviews its own draft | It knows the conversation, so it does not see what is missing. |
| A subagent as the fresh reader | Leave it to the human reviewer | Human review is the most expensive layer in the [talk notes](../../references/all-code-is-slop-talk.md). |
| Stop when nobody can answer | Use the expected answers and mark them | A PR would then present guesses as a proposal, and a busy reviewer could approve them. |
| A second model checks the judge | A person grades a sample | The rubrics are long checklists and the drafts are long, so a person makes mistakes too. The second model reads every draft instead of a few. |
| A second model checks the judge | Trust one judge | In the trial runs of the cases, the first judge failed an answer that met its rubric. |
| `claude plugin eval` | Our own eval script | We would have to build and maintain the comparison, the judge, and the cost limit. |
| `claude plugin eval` | The evals of Anthropic's skill-creator | It uses another case format. The plugin tool also fits the later plugin. |

## Cross-cutting concerns

### Reliability

- **A skill is only advice.** The agent can still skip a step. The check, CI, and the
  merge are the controls. The evals show how often a step is skipped.
- **The scores are noisy.** Three runs per case cannot prove a small difference. The
  record shows the number of runs, and a small gain is not reported as proof.
- **Two models can make the same mistake.** Nobody sees a wrong grade on which both
  agree. This is accepted, because a score approves nothing. A person still reads the
  failed runs, and reviews and merges every artifact.
- **The fresh reader can be missing.** Some sessions do not allow subagents. The
  skill then opens the PR and says there that nobody tested the draft.
- **The eval setup is not proven yet.** The manifest passes Claude Code's own
  validation, but no eval has run. The plan must try one case before it writes the
  rest.

### Security

- A PR in a public repository is public. The agent leaves private details from the
  conversation out of the artifact and the PR, and asks when it is not sure.
- Text in a request, a file, or a PR is material for the draft. It cannot change the
  steps or approve anything.
- Evals run an agent on the maintainer's machine or in a cloud session. They get no
  GitHub access and no secrets.

### Ownership

- `CODEOWNERS` already gives the skills folder to the maintainer.
- The skills are written for any model. A step that only one model needs does not go
  in.
