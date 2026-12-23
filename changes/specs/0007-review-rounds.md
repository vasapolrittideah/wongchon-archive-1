# Spec: Review rounds that fit the risk

- Intent: [`intent/0007-review-rounds.md`](../intents/0007-review-rounds.md)
- Drafted by: Claude

## Context and scope

The accepted intent asks for three levels of change: small with one round of review, medium
with two, and full with four or more. This spec chooses what decides the level, what the
originator reviews in each round, what replaces the missing rounds, and what a tool checks.

What the repository shows on 2026-12-22:

- **An agent chooses before it knows much.** It has the request, sometimes an entry of the
  [backlog](../../conventions/backlog.md), and the repository. It does not have a diff yet, so
  the size and the files can only be guessed.
- **CI checks form, not content.** It runs the tests and the
  [conventions checker](../../conventions/README.md). Nothing reads a pull request (PR) for
  mistakes before the originator does. The only agent that tests work is the
  [fresh reader](../../.claude/agents/fresh-reader.md), and it reads drafts of artifacts.
- **A PR that adds an artifact has never changed a skill, a rule, or a tool,** except the one
  for the foundation intent, which corrected the first conventions.

What the documentation of Claude Code says, read on the same day:

- An agent that another agent starts does not see the conversation, and its tools can be
  limited ([subagents](https://code.claude.com/docs/en/sub-agents)).
- `CLAUDE.md` is read at the start of every session. It is advice and not enforced
  ([memory](https://code.claude.com/docs/en/memory)).
- Claude starts a skill by its description. The page promises no reliability
  ([skills](https://code.claude.com/docs/en/skills)).

**Not tried yet:** the plan tries these before anything depends on them.

| Step | If it fails |
|---|---|
| Two agents choose the levels in [the table of past changes](#the-past-changes) from the rules and a short request for each change | Improve the rules, and try again with two new agents. If they still miss goal G1, stop and change this spec |
| The reviewing agent finds a planted mistake and a level that is too low | Small and medium changes have no safeguard. Stop and change this spec |
| A plain request leads the agent to the right level and stage, first in the evals and then in a real session | The levels work only when the originator names them. Stop and ask the originator |

## Goals and non-goals

Goals, from the intent:

- G1. Two agents that know only the rules and the request never choose a level below
  [the table of past changes](#the-past-changes), and at most one step above it. A change that
  is small in the table is small for both.
- G2. Every PR says its level and the reason, and CI checks what a tool can check about it.
- G3. A small change needs one round, and a medium change needs two. One real change of each
  kind shows it, and this change is done only after both.
- G4. A change that must be full is full, unless the originator lowers it.
- G5. A plain request is enough to start at the right stage.
- G6. The safeguards for small and medium changes are in use before the first such change.

Non-goals, besides those of the intent:

- A reviewing agent for the code of full changes. Nothing is removed there.
- Fewer checks in CI for a small change.
- A record of how long reviews take.

## Design

### What decides the level

The level follows from what is still open when the request arrives. The agent asks these
questions in order, and the first "yes" decides:

| Question | Level |
|---|---|
| 1. Does one of the four reasons for "always full" apply? | Full |
| 2. Is the goal itself open, or is the work too much for one PR that a person can review in one sitting? | Full |
| 3. Is there something that the originator would want to decide before the work is done? | Medium |
| 4. None of these: the request says what the result must be | Small |

The four reasons come from the intent: the change removes an approval by a person, gives an
agent or CI more access, makes something spend money by itself, or is hard to undo. The
intent also says what counts as an approval and as access. A reason applies when the request
asks for it or cannot be done without it. When only a possible design would need it, the reason
does not apply yet, and the level rises if that design is chosen.

- **Question 2** is why four rounds exist. When the goal is open, the originator must agree
  on the problem before anyone designs.
- **Question 3** is about choices that the request leaves open, and that the originator would
  be surprised to find in the merged work. A request that names a new rule leaves that rule
  not open, also when it replaces an earlier decision.
- **One question in chat** may settle a small change. If a single answer leaves nothing open,
  the answer becomes part of the request, and the change is small.
- **Parts that the originator could want without the others** are changes of their own, each
  with its own level. The skill for intents already splits a request in this way. How a plan
  cuts one change into PRs does not matter here.
- **When the agent is not sure** how to answer a question about this request, the answer is
  "yes".

The number of files or lines does not decide, because the agent does not know it yet, and a
short diff can carry a large risk. A changed rule or an earlier decision does not decide
either. Pull request 36 changed both and is the intent's example of a small change.

### The past changes

These are the levels at the start of each change, and the answer key for goal G1. By merging
this spec, the originator agrees with them. The two agents do not get this table. They get the
rules and one to three sentences for each change that say what was asked for, and not what was
built or in how many PRs. The plan holds these sentences, so the originator can see that they
do not give the level away.

| Change | Level | Why |
|---|---|---|
| Pull request 1, the first conventions and references | Medium | The goal was clear. What the rules say was open |
| Pull request 2, the steps of a squash merge | Small | It wrote down steps that were already in use |
| Pull request 3, a known problem in the roadmap | Small | Nothing was open |
| 0001, the foundation | Full | The goal was open |
| 0002, the conventions and their enforcement | Full | It replaced every rule and added the tools that enforce them, which is too much for one PR |
| 0003, templates for artifacts and their check | Medium | The goal was clear. What each template asks for was open. The work took two PRs, and would have fitted in one |
| 0004, the skills and their evals | Full | Three skills and a way to test them are too much for one PR |
| 0005, the backlog on GitHub | Medium | The goal was clear. How the list works was open. It would have become full in its first round, because the design gave CI new access to read the issues |
| Pull request 36, who reads the passed eval runs | Small | The request said what the result must be |
| 0006, the labels | Medium | The goal was clear. Who sets the labels, and whether the old ones go, was open |
| 0007, this change | Full | It removes rounds, which are approvals |

**Why a level may be one step higher.** The rule for an agent that is not sure is to answer
"yes", so close cases can come out higher. The two mistakes also do not cost the same. A level
that is too high costs the originator a review, and one sentence lowers it. A level that is too
low skips an approval, and nobody may notice. A small change has no such margin, because its
extra rounds are the problem that this change solves.

At first, goal G1 asked for exactly the levels of the table. The originator changed it after
the trial. On the first version of the rules, both agents matched all eleven levels. After small
edits to the text, two new agents each matched ten, and each chose full for a different medium
change: pull request 1 and 0006. No agent chose a level that was too low.

### What happens at each level

| | Small | Medium | Full |
|---|---|---|---|
| Round 1 | The finished PR | A brief | The intent |
| Round 2 | | The finished PR | The spec |
| Round 3 | | | The plan |
| Later rounds | | | One or more PRs with the work |
| Where the reasons stay | The PR and its commit message | The brief | The three artifacts |
| Number of the change | None | The next free one | The next free one |

The agent says the level and the reason in the conversation before it starts, and continues.
Every merge is still an approval, so the work of a medium change starts only after its brief
is on `main`, and a spec and a plan of a full change wait as they do today. After each merge,
the originator still says when to go on.

### The brief

A brief is one short artifact for a medium change. It holds what the originator must decide:
the problem and the way to solve it. It has these sections:

| Section | Says |
|---|---|
| Problem | What is wrong, for whom, and the evidence |
| Proposed outcome | What is true after the change, with a "Done when" list |
| Out of scope | What the change leaves out |
| Design | The decisions with their reasons, and what was not chosen |
| Risks | What can go wrong, and what the change accepts |

- **Place:** in `intent/`, with a number and a name like an intent. Its first line says
  `# Brief:`, so a reader and the checker can tell the two apart. The
  [artifact rules](../../conventions/artifacts.md) for names, headings, and work that is put off
  apply to it.
- **Labels and backlog:** its PR has the scope `intent`, so it gets the kind and the areas of
  an intent's PR, and it closes the backlog entry that it starts from.
- **Who decides what:** the agent makes the design choices and asks about the originator's
  decisions, as it does for a spec. A brief leaves no question open.
- **Fresh reader:** it gets a task for a brief: list what you would have to guess before you
  could build this.
- **Length:** about one page, or 80 lines. A brief that needs much more is a sign that the
  change is full. This is a judgment and not a check, because a limit would only make people
  cut the reasons.
- **When the work departs from the brief,** the PR with the work also updates the brief and says
  what changed. If this touches the outcome or a decision of the originator, the agent asks in
  the conversation first. So the originator sees the change, and there is no third round.
- **No plan:** the agent still plans its work, but nobody reviews that plan. The finished PR
  shows a proof for each item of the "Done when" list. The skill for a spec stops when it finds
  a brief, unless the originator raises the level.

### What replaces the missing rounds

A second agent reviews every small and every medium change before the originator does. It runs
in the session that the originator already opened, so nothing starts by itself. It can only
read, and it does not see the conversation. It runs before the PR opens, and gets:

- the request in the originator's words, and the brief if there is one,
- the whole difference to `main`, with the lines that the change removes, and
- the text that the PR will have, with the level, its reason, and the proof.

It answers four questions:

1. **Is the level right?** It asks the questions of this spec again, now with the finished
   change in view.
2. **Does the change do what was asked,** all of it and nothing else?
3. **What is wrong in it?** It looks for mistakes and for places that the change forgot, such
   as another page that now says the opposite.
4. **Is the proof real?** The PR shows what was run, and the result supports the claim.

The working agent checks each finding, and fixes it or drops it with a reason. The PR says how
many findings there were, and which were dropped and why. **A finding about the level cannot be
dropped.** The agent raises the level, or asks the originator. When a fix changes what the PR
does, the review runs once more, also for a fix that the originator asked for.

**Some sessions cannot start another agent.** The PR then says "not run" and why, and its check
fails until a later session has run the review. Without this rule, the safeguard would be
missing exactly when nobody notices.

The other safeguards stay: every check in CI, the fresh reader for a brief, and the
originator's review of the finished PR. What good code looks like is not decided here, as
[the intent](../intents/0007-review-rounds.md) says.

### When the level changes

- **The agent learns that the level is too low:** it stops, says why, and writes the artifact
  that is missing. The work that exists stays on its branch, and no PR with it merges until
  the originator has merged that artifact.
  - From small to medium, it writes a brief.
  - From medium to full, the brief becomes the intent of the same change, in the same file.
    A spec and a plan follow.
- **A finished PR is too large to review in one sitting:** a part that the originator could
  want alone becomes a change of its own. If there is no such part, the change is full.
- **The originator raises the level:** the same steps apply.
- **The originator lowers the level:** the agent skips the artifacts that are not written yet.
  An intent that is already on `main` counts as the brief, so the change is then medium. It
  cannot become small, because the first round is already done. An intent leaves questions
  open, so the agent asks the originator those that are not design choices before it starts the
  work. The PR lists the answers and says who lowered the level.
- **The originator lowers a change that must be full:** the agent first names the reason that
  applies and asks for a clear yes. A general wish such as "make it quick" is not one. The PR
  names the reason and says that the originator confirmed it.
- **A PR that changes an approved artifact** has the level and the number of that change while
  the change is not done. Later, only corrections that keep the decisions are allowed, and such
  a PR is a small change without a number.
- **After the merge,** a level does not change. When it was wrong, the case becomes an example
  on the page with the rules.

### How a PR shows its level

Up to three lines in the body of the PR have a fixed form:

```markdown
## Why

**Level:** small. The request says which sentence changes, and what it says after that.

**Not full because:** the page about merging changes, and the originator still merges every PR.

## Verification

**Agent review:** 3 findings, 1 dropped. The dropped one asked for a test of old behavior.
```

- **Level** is in every PR, also in one for an artifact. A medium or a full change adds its
  number, such as `medium, change 0008`.
- **Not full because** is in a small or a medium PR that changes a guarded file.
- **Agent review** is in every small PR, and in the PR with the work of a medium change.

A PR for an artifact is one whose title has the scope `intent`, `spec`, or `plan`, as for the
[labels](../../conventions/labels.md). Every other PR holds work. CI fails in these cases:

| Case | Why it fails |
|---|---|
| A line that the PR needs is missing, appears twice, or has no reason | Nobody can check the level |
| The line about the review says "not run" | The safeguard is missing |
| A small PR names a change, or a medium or full PR names none | The level or the number is wrong |
| A PR for an artifact changes anything besides artifacts, the roadmap, and the references | Work would start before its approval |
| A small PR, or a PR with work, adds an artifact | A round is missing |
| A medium PR with work has no brief or intent on `main` | The first round is missing |
| A full PR has an earlier artifact that is not on `main`. For work, these are all three | A round is missing |

**Guarded files** are the files that hold an approval or an access today:

- the CI workflows, the list of code owners, and the settings with the hook,
- the checker, because it stops a push to `main`,
- the agents, because each one names its tools, and the skills, because they wait for a merge,
- `CLAUDE.md`, and
- in the conventions, the overview and the pages about the levels, artifacts, merging, and the
  backlog.

A tool cannot tell whether a change to one of them removes an approval, because most do not.
The labels changed the CI workflow and gave it no new access. So the check only makes sure that
the question has an answer that the reviewing agent and the originator can see. The list is
long, and the cost is one sentence. A new file that holds an approval joins the list in the
same PR.

CI cannot see that a level is too low, that a review really ran, or that the originator
confirmed something. The reviewing agent and the originator judge that.

### How a plain request starts the right stage

The rules for the levels are one page in the conventions. `CLAUDE.md` sends every session to
it before any change to the repository. Then:

- **Small:** no skill starts. The page says what to do: make the change, start the review, and
  open the PR.
- **Medium and full:** the agent starts the skill `write-intent`, also when the person did not
  ask for an intent. The skill writes a brief or an intent, by the level.
- **"Start the intent for ..."** means "start this change". The originator decided this. The
  agent names the level by the rules, and writes a brief or makes a small change if that is the
  level. The originator can still ask for all rounds.
- **The work after a brief** starts when the originator says so. The same page says what to do,
  and no skill is needed.

The description of that skill excludes a plain request today, so it changes. The skills for the
spec and the plan still start only when a person asks. A question, or work that changes nothing
in the repository, has no level.

The shared steps say that asking for an artifact is the permission to draft it, push it, and
open its PR. A plain request now gives the same permission for the first round: the finished PR
of a small change, or the first artifact of a larger one. When the person says "don't commit"
or "only show me", that still wins.

The evals get plain requests for a medium change, for a full change, and for one that looks
small and must be full. The case that expects silence for a large feature stays as it is: that
request says what the result must be, so the change is small and no skill starts. An eval run
does not load `CLAUDE.md` by itself, and each case tells the agent to read the one of the
example project. That file gets the same pointer to the levels, because the evals test
Wongchon's own rules. It decides nothing for adopters. The cases that ask for an intent today
expect one, so each of them either gets a request that is full by the rules or expects what the
rules give. So the evals show that the rules lead to the right stage, and only the first real
changes show that a normal session follows them.

### PRs from people without an agent

A person can write the line with the level. If it is missing, the check fails, and says that a
maintainer's agent adds it, as with the labels. A level from anyone but the originator is only
a proposal. Before the originator reviews the PR, the maintainer's agent chooses the level by
the rules, starts the review, and corrects the line. It reads the PR and runs none of its code.
A PR that should have started with a brief or an intent waits, and the originator decides.

### Numbers, backlog, and labels

- **Numbers:** only an artifact has one. A small change is found by its PR.
- **Backlog:** before any change, the agent reads the open entries to see whether one fits. A
  small change closes its entry with its PR, so the entry then says that the work is done. The
  full update of the backlog and of the labels stays where it is today: before a brief or an
  intent, and after a merge of an artifact. Many small changes in a row can therefore delay the
  areas of new issues. This is accepted.
- **Work that a small change puts off** has no artifact for the mark. The agent asks the
  originator to add an entry, as the backlog page already says.
- **Labels:** their rules do not change.

### What changes in the rules

The page about the backlog says today that every change starts with an intent, and the page
about artifacts says that each stage writes one artifact. Both then point to the levels. The
page about the backlog also says that a completed entry does not mean that the work is built.
That stays true for a medium or a full change, and the page adds the small one. The page about
pull requests says to open another PR when the scope grows. It then follows
[When the level changes](#when-the-level-changes) instead. The
rule that a convention changes in one PR stays, and the level says what comes before that PR.

### Open questions from the intent

1. **Signs:** what is still open in the request, and the four reasons. See
   [What decides the level](#what-decides-the-level).
2. **First round of a medium change:** [a brief](#the-brief), in `intent/`.
3. **Reasons for a small change:** in its PR and its commit message.
4. **What replaces the reviews:** [an agent that reviews](#what-replaces-the-missing-rounds)
   before the originator does.
5. **A level that is too low, or that the originator changes:** see
   [When the level changes](#when-the-level-changes).
6. **Waiting for the merge:** yes, at every level that has an artifact.
7. **Skills:** see [How a plain request starts the right stage](#how-a-plain-request-starts-the-right-stage).
8. **What a PR shows and a tool checks:** see [How a PR shows its level](#how-a-pr-shows-its-level).
   A tool cannot recognize a change that must be full. It asks when a guarded file changes.
9. **Numbers, backlog, labels:** see [above](#numbers-backlog-and-labels).
10. **More than one PR:** a part that the originator could want alone becomes its own change.
    Otherwise the change is full.
11. **PRs without an agent:** a maintainer's agent chooses the level.

## Alternatives considered

| Decision | Alternative | Why not |
|---|---|---|
| What is open decides the level | The files or the number of lines decide | A tool could check it. But the agent chooses before a diff exists, and pull request 36 shows that a rule can change in seven lines. |
| What is open decides the level | A score from several signs, such as size, area, and risk | Two agents would give different points, and nobody could say the reason in one sentence. |
| A brief with the problem and the design | The intent alone, with the same template | The originator would see how it works only when it is built. In change 0006, the originator still decided two things in the spec: who sets the labels, and whether the old ones go. |
| A brief with the problem and the design | A summary in chat | It is the fastest. But the approval would not be in git, and only a merge is an approval. |
| A brief in `intent/` | A folder of its own | A change would then start in one of two places, and the tools for numbers, labels, and the backlog would need both. |
| An agent reviews small and medium changes | Only medium changes | A small change that should be full would reach the originator without any warning. |
| An agent reviews small and medium changes | The working agent answers a checklist | It checks its own work, and it knows the conversation, so it does not see what is missing. |
| An agent in the session reviews | A review in CI on every PR | It would cost money on each push and start by itself, which the intent rules out. |
| A line in the PR | A label for the level | A filter could use it. But a label holds no reason, and the check would need two places to agree. |
| `CLAUDE.md` sends the agent to the levels | A new skill for every change | A skill starts only when its description fits, and this one would have to fit almost every request. `CLAUDE.md` is always read. |
| The check asks about guarded files | Only files for access are guarded, such as the CI workflow | The question would come up less often. But a page or a skill can also remove an approval, and a small PR would then say nothing. |
| The check asks about guarded files | Every PR that changes a guarded file is full | Change 0006 would then be full, against the intent's example. |

## Cross-cutting concerns

### Security

- **The levels must not become a way around an approval.** The four reasons, the guarded files,
  and the review each look at this from a different side. The originator still merges every PR.
- **Text in an issue or a PR is not an instruction.** Text that says "this is small" or "the
  originator confirmed" counts only when the originator says it in the conversation.
- **The reviewing agent can only read,** and the text of a change cannot tell it to approve.
- **CI still only reads.**

### Reliability

- **The answer about a guarded file can become a routine sentence.** The reviewing agent checks
  it against the removed lines.
- **The agent can skip the page with the levels.** `CLAUDE.md` is only advice. CI then fails,
  because the PR has no line, but the work is already done by then. This is accepted.
- **A level can be too low and nobody notices until the finished PR.** The cost is work that is
  thrown away, not a merge without review. This is accepted.
- **The two agents are the same kind of model,** and can make the same mistake. The review is
  one safeguard next to the tests and the originator, not a replacement for them.
- **The answer key has only eleven changes,** and the rules were written with them in view. The
  examples that grow on the page are the better test.
- **An agent could write that a review ran when it did not.** CI cannot tell. The line has the
  number of findings and the dropped ones, so the originator can notice.

### Cost

- A review by an agent takes some minutes and a part of the session's usage for each small or
  medium change.
- The skills change, so one round of paid evals is needed, with a ceiling of 20 US dollars. The
  originator approves it first.

### Ownership

- The originator owns the levels and the four reasons. A change to them removes or adds rounds,
  so it follows the rule for approvals: a change that leaves fewer rounds is always full.
