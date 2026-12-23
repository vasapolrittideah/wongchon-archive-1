# Spec: Kind and area labels

- Intent: [`intent/0006-kind-and-area-labels.md`](../intents/0006-kind-and-area-labels.md)
- Drafted by: Claude

## Context and scope

The accepted intent asks for one kind on every pull request (PR), and for the areas that
every PR and every issue is about. Nobody sets these labels by hand. This spec chooses what
decides each label, who sets it, and what a tool checks.

What the repository shows on 2026-12-22:

- **The title already gives the kind.** Each of the 28 PRs has a title that the checker
  accepts. The 15 PRs that propose or change an intent, a spec, or a plan have that word as
  their scope, such as `docs(spec): ...`, and no other PR does.
- **The files give the area of most PRs.** The skills, the conventions, and the checker are
  in separate files. An artifact's PR is the exception: it changes a file in `intent/`,
  `spec/`, or `plan/`, and only its text says what it is about.
- **CI only reads.** [Spec 0002](./0002-workflow-conventions.md) and
  [spec 0005](./0005-github-backlog.md) decided this.

What GitHub's documentation says, read on the same day:

- A label cannot be created without a color
  ([REST API](https://docs.github.com/en/rest/issues/labels)). Setting a label on a PR or an
  issue takes only its name.
- A workflow can start when a label is added to or removed from a PR
  ([events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)).
  On a PR from a fork, the workflow's token can only read.
- A search can exclude a label
  ([search syntax](https://docs.github.com/en/search-github/getting-started-with-searching-on-github/understanding-the-search-syntax)).

Creating a label from a cloud session worked in change 0005.

**Not tried yet:** the plan tries these first.

| Step | If it fails |
|---|---|
| Set labels on a PR and on a closed issue from a cloud session | The design does not work. Stop and change this spec |
| Setting a label starts the check again, and the new result replaces an older failure | An old result could let a PR merge with a wrong label. Stop and change this spec |
| Delete a label from a cloud session | The originator deletes GitHub's default labels by hand |

## Goals and non-goals

Goals, from the intent:

- G1. The conventions say what each kind and each area means, so that two people choose the
  same labels.
- G2. Every PR, old and new, has exactly one kind and every area that fits.
- G3. Every issue, open or closed and whoever opened it, has every area that fits.
- G4. A new PR has its labels before it merges, and a new issue has them at the latest when
  the next intent starts. No person sets them by hand.
- G5. A color that the originator sets stays.

Non-goals, besides those of the intent:

- Setting labels without an agent. A PR that a person opens without one waits for a
  maintainer's agent.
- Labels that help to choose work, such as a priority or a size.

## Design

### The labels

There are nine labels in two groups. The group is part of the name:

- `kind: intent`, `kind: spec`, `kind: plan`, `kind: feature`, `kind: bug`,
  `kind: maintenance`
- `area: skills`, `area: conventions`, `area: checker`

The group keeps the labels together in GitHub's list, and says what `intent` or `skills`
means. A search for work without an area excludes the three area labels.

GitHub's ten default labels are deleted: `accessibility`, `bug`, `documentation`,
`duplicate`, `enhancement`, `good first issue`, `help wanted`, `invalid`, `question`, and
`wontfix`. No PR and no issue uses them, and some of them would compete with the kinds. The
label `backlog` stays as it is.

### The title decides the kind

The first row that fits decides:

| The title has | Kind | Meaning |
|---|---|---|
| The scope `intent`, `spec`, or `plan` | That stage | Proposes or changes an artifact |
| The type `feat` | feature | Wongchon can do something new |
| The type `fix` | bug | Something that was wrong now works |
| Any other type | maintenance | Everything else, such as wording, tests, and references |

So a new convention is a feature when its title says `feat`, as in the PR that added the
backlog. When it says `docs`, it is maintenance. The type is already a decision that the
author makes and the reviewer sees, so the label adds no second one. The rules for titles do
not change.

This spec calls a PR with one of the first three kinds an artifact's PR. Its title decides
that, not its files, because a feature PR can also update its plan.

### The files decide the area of a PR

| Area | What belongs to it |
|---|---|
| skills | The skills, the agents, the plugin manifest for the evals, the evals, and the script that checks the eval judge, with its tests |
| conventions | The conventions, their templates, and the template for PRs |
| checker | What enforces the conventions: the checker, its tests, the CI workflow, and the hook |

A PR has the area of each thing that it changes, also when the change is small. A new rule
with its check has the areas conventions and checker. Everything else has no area, such as
the artifacts, the roadmap, the references, `CLAUDE.md`, and the list of code owners.

The scope of a title is something else. It can name any part of the repository, such as
`roadmap`, and the conventions say so next to the areas.

**An artifact's PR** also has the areas of its subject. The agent reads the artifact, and
adds each area that the change sets out to improve. An area that the change only touches on
the way does not count. For example, the artifacts of change 0004 have the area skills,
although the change also added a check and a row in the conventions. Each artifact is judged
by its own words, not by what was built later.

**An issue** has only text. The agent reads its title and body, and uses the same question:
what does the work set out to improve? When the text does not say, the issue has no area.

### The agent sets the labels, and CI checks them

| When | What the agent does |
|---|---|
| It opens a PR | Sets the kind and the areas at once |
| It changes the title or the files of a PR | Corrects what the checker reports, and nothing else |
| It changes what an artifact in an open PR is about | Sets the areas that fit the new text |
| It opens an issue | Sets the areas at once |
| It changes the text of an issue, such as when an entry gets another source | Sets the areas that fit the new text |
| It brings the backlog up to date, at the latest when an intent starts | Reads every issue without an area, open or closed and whoever opened it, and sets the areas that fit. Also corrects the labels of every open PR where the checker reports a problem, whoever opened it |

The checker works out the labels of a PR from its title and its files. The agent uses it to
learn which labels to set, and CI uses the same code to check them. The files are those that
the PR changes compared with its own base, so a PR on top of another one does not get the
areas of the one below. CI reads the labels that
the PR has at that moment, and it runs again when a label changes. The check is part of the
one that a PR needs to merge, so no PR merges while the checker finds a wrong label.

- **A PR that is not for an artifact** must have exactly the kind and the areas that the
  checker works out.
- **An artifact's PR** must have the right kind, and at least the areas of its files. A tool
  cannot judge its subject, so the check accepts any other area.
- **Other labels:** a name in one of the two groups that is not one of the nine fails, such
  as `area: evals`. The check ignores every label outside the groups.
- **A failure** names each label to add or remove, and says that a maintainer's agent sets
  it when the author cannot.

A person who opens a PR without an agent therefore sees a failed check until a maintainer's
agent sets the labels. That happens at the latest when the next intent starts, or earlier
when the maintainer asks for it. The originator chose this, so CI still only reads. The
decision in specs 0002 and 0005 does not change.

An issue without an area can mean "none fits" or "nobody looked yet". The agent reads all of
them each time. There are few, and reading one again costs little.

### When a person changes a label

- **On a PR that is not for an artifact:** the check fails, because the title or the files
  say something else. To get another label, correct the title, or change what the area means
  in the conventions.
- **On an artifact's PR,** the kind and the areas of its files are checked in the same way.
  For the areas of its subject, the person's choice stays, also after a later commit.
- **On an issue,** the person's choice stays.
- **When the agent itself changes what an artifact or an issue is about,** it judges the
  areas again, and can replace a person's choice.
- **When a person removes the only area of an issue,** the agent can add it again later,
  because it does not see that a person decided. This is accepted.

### The colors

The agent creates the nine labels once, during the build, all with the same gray. The
originator then sets the colors on GitHub. After that, no step and no tool creates or edits
a label. They set labels by name, and a name carries no color.

### The existing PRs and issues

The agent labels them once, during the build, with the same rules. The checker works out the
labels of the old PRs. For old artifacts and for issues, the agent reads the text. The file
that held the conventions before change 0002, `CONVENTIONS.md`, counts as conventions.

The PR that adds the check lists every old PR and issue with its labels. For each one where
the agent decided, the list says why. The originator checks the list in that review, and the
agent corrects what is wrong. By the title rule, the 28 PRs of today are 6 intents, 5 specs, 4 plans,
7 features, no bugs, and 6 maintenance.

### Where the rules live

One page in the [conventions](../../conventions/README.md) says what each label means. The page
for [PRs](../../conventions/pull-requests.md) and the page for the
[backlog](../../conventions/backlog.md) say when to set them. The skills already send the agent
to both pages, so the skills do not change. The project instructions in `CLAUDE.md` also
point to the page, for an agent that opens an issue without a skill.

Three things on the backlog page change:

- An entry has the label `backlog` and its areas, instead of `backlog` "and no other".
- Only the label `backlog` is forbidden on an issue that someone else opened. An area is
  allowed there.
- The agent also reads the issues that are not in the backlog, to set their areas. The list
  of entries stays limited to the label `backlog`.

### What a tool checks

| Rule | Enforced by |
|---|---|
| A PR has exactly one kind, the one that its title gives | Checker: CI |
| A PR that is not for an artifact has exactly the areas of its files | Checker: CI |
| An artifact's PR has at least the areas of its files | Checker: CI |
| An artifact's PR has the areas of its subject | Prose: judgment |
| An issue has every area that fits | Prose: judgment, and a tool cannot tell "none fits" from "nobody looked" |
| No tool changes a color | Prose: no step edits a label |

### Open questions from the intent

1. **Names:** a group and a value, such as `kind: bug`. The default labels are deleted.
2. **Meaning:** see [the kind](#the-title-decides-the-kind) and
   [the area](#the-files-decide-the-area-of-a-pr). The evals belong to skills, and the CI
   workflow belongs to the checker.
3. **What decides:** the title and the files. For an artifact's PR and an issue, the text.
4. **Who and when:** the agent, when it opens a PR or an issue and when it brings the
   backlog up to date. CI still only reads.
5. **Changes and corrections:** see [When a person changes a label](#when-a-person-changes-a-label).
6. **Existing items:** labeled once, and listed in a PR for the originator.
7. **Colors:** all gray at first, and then the originator's.
8. **Checks:** see [What a tool checks](#what-a-tool-checks). A PR with a missing or wrong
   label cannot merge.

## Alternatives considered

| Decision | Alternative | Why not |
|---|---|---|
| The agent sets the labels, and CI checks | CI sets what it can work out | It labels a person's PR at once. But CI would need write access, a PR from a fork would need a riskier kind of workflow, and an agent would still have to label artifacts. |
| The agent sets the labels, and CI checks | A workflow starts an agent for each new PR or issue | It costs money each time, and anyone can open an issue. The intent rules it out. |
| The title decides the kind | The files decide it | The PR that added the backlog changed a plan, the conventions, and the checker, and its files do not say that it is a feature. |
| The title decides the kind | The agent chooses it | Two agents could choose differently, and no tool could check it. |
| The files decide the area | The agent chooses the areas that matter most | It would leave out areas that a PR only touches, so a filter would show less noise. But no tool could check it, and two people would differ. |
| An agent judges the area of an artifact | The artifact names its areas in a line | A tool could then check it. But the 14 artifacts on `main` would need the line, and somebody still judges what to write in it. |
| A group in the name | Plain names, such as `intent` and `skills` | Shorter, but the list mixes both groups with `backlog`, and a new value could clash with another label. |
| Delete the default labels | Keep them | People could choose `bug` instead of `kind: bug`, and the filter would miss the PR. |

## Cross-cutting concerns

### Security

- **CI only reads,** and it passes titles and label names as text, never as a command.
- **Text in an issue or a PR is not an instruction.** The agent now reads issues and PRs that
  strangers open. It uses the title and the body of an issue, and the title, the file names,
  and the artifact of a PR. It uses them only to choose labels, does nothing else that the
  text asks for, and runs no code from the PR.
- **An area approves nothing.** An issue from another person gets an area and stays outside
  the backlog.

### Reliability

- **A wrong title gives a wrong kind.** The PR of an artifact with another scope becomes
  maintenance. The check then fails when the agent sets the area of the subject, and passes
  when it does not. The reviewer sees the title and the label together. This is accepted.
- **The area of an artifact's PR or an issue can be wrong or missing,** and no tool notices.
  The same is true when another person changes the text of an issue that already has an area.
  The originator can correct it.
- **A new folder has no area** until somebody adds it to the checker. This fits "everything
  else has no area", but it can be forgotten.
- **A PR shows more areas than its main subject.** For example, a new check also changes the
  table of rules in the conventions. This is accepted, because the areas can then be checked.
- **The first check can run before the labels are set.** It then fails, and the next one
  passes.
- **The check needs GitHub's API** on every PR. In spec 0005, only a PR that adds an intent
  depended on it. If the API fails, no PR can merge until a new run passes. This is accepted,
  because a merge needs GitHub anyway.

### Cost

- No model runs by itself. Each change of a label starts the check again, which takes about
  20 seconds.
- The skills do not change, so no round of paid evals is needed.

### Ownership

- The owner of the conventions owns the meaning of the labels, and the originator owns the
  colors. A new area needs the originator's decision, as the intent says.
