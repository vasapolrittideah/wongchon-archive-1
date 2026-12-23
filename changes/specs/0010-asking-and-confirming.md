# Spec: Asking and confirming

- Intent: None. A medium change starts with its spec
- Author: vasapolrittideah (originator)
- Drafted by: Claude, from the originator's request and decisions
- Parent: [`0001-wongchon-foundation.md`](../intents/0001-wongchon-foundation.md)

## Context and scope

The originator wants an agent to ask before it chooses, to stop when it is stuck, and to say what
it understood before it works. The rules of today do this only in part, or say the opposite:

- **The agent chooses what the originator has to live with.** The
  [shared steps](../../.claude/skills/shared/steps.md) say: when several answers work, and the
  originator would accept any of them, choose. A name or a folder is such a choice, and the
  originator sees it every day. The page about [levels](../../conventions/levels.md) says "make the
  design choices yourself".
- **Nothing says when an agent is stuck.** The rule not to guess is only in the shared steps. An agent
  reads them when it writes an artifact, and not when it makes a small change or builds a spec.
- **The agent starts without showing what it understood.** It says only the level and the reason,
  and continues without waiting. A wrong understanding then shows up in the finished PR.

The sources in [`when-agents-ask.md`](../../references/when-agents-ask.md) support questions about
what only the originator knows, a stop at a real blocker, and few questions. **They do not prove
these rules.** No study was found about a question on a name or a folder, about an agent for code
that asks a person after a number of failed fixes, or about a yes to a summary before such work. Some
sources advise the opposite. Those parts are the originator's decision.

## Goals and non-goals

- **G1:** one page, `conventions/asking.md`, has the rules for asking, being stuck, and the summary.
  `CLAUDE.md` tells an agent to read it before all work that has a level. A search finds no
  text in use that says the opposite.
- **G2:** an agent asks about a choice that the originator will see, also when every option is fine.
  It gives its recommendation, and waits for the answer. An eval case shows it.
- **G3:** an agent does not ask about an internal detail. It chooses, and says so. An eval case
  shows it.
- **G4:** an agent that is stuck stops, and says what it tried, what is missing, and what it
  recommends. An eval case shows it.
- **G5:** before the first artifact of a medium or a full change, an agent gives a summary, and waits
  for a yes when the originator can answer. For a clear small change, it gives a short summary and
  continues. Eval cases show both.
- **G6:** no eval case of the batch for this change fails two of its three runs.

Non-goals:

- **Other levels or rounds.** A change gets the same level as today, and every approval stays. The yes
  to a summary is no round, because it has no PR.
- **A check by CI.** CI cannot see a conversation.
- `backlog` **Make agents check outside knowledge in real sources and record it in `references/`.**
  The originator wants it as the next change, because each part is useful alone.

## Design

The originator decided which choices the agent asks about, that medium and full changes wait for a
yes, and the names of the page and of this change. Claude proposed the points marked with
"proposed", and the originator confirmed them in the summary before this spec. The rest is
Claude's choice.

### What the agent asks about

One test decides: **will the originator see the choice, or have to live with it, after the merge?**

| The choice | Examples | What the agent does |
|---|---|---|
| The repository or a document answers it | The form of a branch name, the number of a change | Look it up, and never ask |
| It changes what the work does, what it costs, or what someone has to do | A step in the process, a tool, a cost | Ask it as its own question |
| It changes only what something is called or where it is, and the originator will open it or use its name | The name of a change, a page, a folder, or a command | Propose it, together with the others of this kind |
| Only someone who reads the inside of the work notices it | A variable, a test file, how a function is split, the order of the work | Choose, and list the choices that matter in the PR |

- **One question at a time,** with the options, the recommendation, and the reason. The question that
  most others depend on comes first. This is the rule of today, now for all work.
- **Proposals come last, in one list,** so that one yes answers all of them. They are in the summary
  below. In a later round, they are in one message before the draft. A name that a question depends on
  comes earlier.
- **The wording of a text is no such choice.** The originator reads it in the PR.
- **Names and places do not count for the level,** however many there are. The page about levels gets
  a sentence that says so. Today the agent chooses them alone, and they do not count either.
- **An intent still leaves the design open.** The agent asks about it when it writes the spec.
- **When the originator said that the agent decides,** it takes its recommendation, and lists the
  choice in the PR. This has the limits of today: it does not cover the reason for the change, and it is
  no approval, such as a yes to spend money.
- **When nobody can answer, and nobody said that,** a question or a proposal stops the work, as today.

### When the agent is stuck

An agent is stuck when one of these is true (proposed):

1. it lacks an access or a fact that only a person can give,
2. two instructions or rules contradict each other, and nothing says which one wins, or
3. two fixes for the same problem have failed. The problem is the same when the same test, check, or
   behavior is still wrong, also when the message is another one.

It then stops the work that depends on the answer. It says what it tried, what is in the way, which
options it sees, and which one it recommends. It does not guess, and it does not work around the
problem. When nobody can answer, it ends its work with this report.

An ordinary obstacle, such as a timeout or a wrong path, is not being stuck: the agent finds the cause
and continues. Trying a command again after a timeout is not a failed fix.

While it waits, it can do work that does not depend on the answer. It does not draft an
artifact that the answer could change (proposed).

### The summary before the work

The agent says the level first and does not wait, as today. It asks its questions. Then, before the
first artifact or the first edit, it gives the summary: short, and in the originator's language. The
assumptions and the proposals come first, because they are what the originator can correct. Then come
the level, the goal, what the agent will do, and what it will not do.

| Work | After the summary |
|---|---|
| A small change without a proposal | Continue |
| A small change with a proposal | Wait for a yes |
| A medium or a full change | Wait for a yes |
| A medium or a full change, and the originator said that the agent decides | Do not wait (proposed). The summary goes into the PR |
| A medium or a full change, and nobody can answer | Stop, and write no artifact |

The fifth row is stricter than today, when a scheduled session continues if it has no question. A
later round has no new summary (proposed), because the originator has merged the artifact and
says when to go on.

The last question and the summary can be in one message. The agent then says that the answer also
confirms the summary, so the originator stops only once. When the understanding changes after the yes,
the agent says so and asks again.

The yes is an approval, because the work waits for it. The page about levels says what follows:
`conventions/asking.md` becomes a guarded file, and a change that removes the yes is always full.

### Where the rules are

`conventions/asking.md` holds the rules, and the skills point to it. These texts say something else
today and change with it:

- the shared steps: the step that sorts the unknowns, what to do when nobody can answer, and "only a
  merge is an approval", which stays true for an artifact,
- the page about levels and the start of a change: "make the design choices yourself" and "continue
  without waiting", and
- the skills for the three artifacts, where they say which choices belong to the agent.

The example project of the evals gets the link to the page in its own project instructions. The
skills still say explicitly that the agent asks and waits, because Claude Code's auto mode pushes an
agent to continue unless the prompt or a skill relies on a question.

The rubrics of today stay. They expect one question in the first message, and this design puts names
last. If a correct answer still fails a rubric, the originator decides.

## Alternatives considered

| Alternative | Why it lost |
|---|---|
| Ask about every choice, also internal ones | The originator chose against it. Important questions would get lost among trivial ones |
| Wait for a yes for every change | The originator chose against it. Correcting one word would need two messages |
| Never wait, and correct the work in the PR, as some prompts of OpenAI and Cursor do | The work of a whole artifact is lost when the understanding was wrong |
| Put the rules only in the shared steps | An agent does not read them for a small change, or when it builds |
| Put the rules in `CLAUDE.md` | It is loaded in every session, also for a question, so it holds only the rules that every session needs |
| Three failed fixes | The one [study](../../references/when-agents-ask.md) about failed fixes fits both numbers, and answers with a fresh start. Two costs less time before the originator hears of the problem |
| The agent `change-reviewer` looks for choices that nobody asked about | It gets the request and the diff, and not the whole conversation, so it cannot know what was asked |
| Ask about each name in its own message | Several names would stop the originator several times, for choices where every option is fine |

## Cross-cutting concerns

- **Too many questions.** The test, the summary, and "look it up" limit them. The examples in the
  table are the place to correct what is still too much.
- **A yes without reading.** A plausible summary can mislead. The assumptions come first for this
  reason, and the originator still reviews every PR.
- **The rule may not hold.** Only the evals and the originator can notice that an agent did not ask.
  This is accepted.
- **Nobody has tried three things yet:** whether a page that `CLAUDE.md` names is enough to make an
  agent ask in auto mode when no skill runs, how to make an agent stuck in an eval case, and whether
  the cases that draft an artifact still draft it at once. In those, the originator is away and lets
  the agent decide. The work tries these first. If one fails, the agent asks the originator before it
  changes a goal or moves a rule.
- **The evals cost money.** Merging this spec approves no amount. The agent asks first, with the cases
  and an estimate.
- **Guarded files change** in the work, such as `CLAUDE.md`, the skills, and the page about levels. No
  approval goes away, and no agent gets more access.
