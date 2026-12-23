# Spec: One glossary for the whole project

- Intent: None. A medium change starts with its spec
- Author: vasapolrittideah (originator)
- Drafted by: Claude, from backlog entry
  [54](https://github.com/vasapolrittideah/wongchon/issues/54) and the originator's decisions
- Parent: [`0001-wongchon-foundation.md`](../intents/0001-wongchon-foundation.md)

## Context and scope

Some words in the project have several meanings, and some meanings have several words. Agents
follow these texts as rules, so each one has to guess what a word means. Three examples:

- **"Round" has three meanings:** a review by the originator in
  [`levels.md`](../../conventions/levels.md), a set of paid eval runs in the
  [conventions](../../conventions/README.md), and a test by the fresh reader in the
  [shared steps](../../.claude/skills/shared/steps.md).
- **"Plan" is a stage and an artifact:** the plan stage produces the intent, and the artifact in
  `plan/` belongs to the build stage. Both are in one table in
  [`artifacts.md`](../../conventions/artifacts.md).
- **One person has three names:** mostly "originator" in the conventions, mostly "the person" in
  the skills, and "the owner" where the conventions ask for a yes to paid evals.

The [writing rules](../../conventions/artifacts.md) ask for one word for one meaning, but only
inside one artifact. Nothing says which word that is.

## Goals and non-goals

`GLOSSARY.md` declares the project's terms, and every text in use has only those words for those
meanings. The texts in use are `CLAUDE.md`, `ROADMAP.md`, the conventions with their templates,
the skills, the agents, the PR template, and the messages of the scripts.

The change is done when these goals are met:

- **G1:** `GLOSSARY.md` has every term from the design below, each with one meaning,
- **G2:** the PR shows a search of the texts in use for "round", "plan", "kind", and each word for a
  person, and every use that is left has the declared meaning,
- **G3:** CI fails when a Markdown text in use has a phrase that the glossary forbids, and a test
  proves it,
- **G4:** `CLAUDE.md` and the writing rules for artifacts send an agent to the glossary, and
- **G5:** in a paid eval batch, no case passes fewer of its runs than in its last batch, in
  [PR 51](https://github.com/vasapolrittideah/wongchon/pull/51) or
  [PR 35](https://github.com/vasapolrittideah/wongchon/pull/35), or the originator accepts it.

Non-goals:

- **Merged artifacts, 0001 to 0007.** They record what was decided at the time. The originator
  decided this. The glossary explains their old words instead.
- **The references.** They summarize the work of other people, in the words of that work.
- **The prompts and rubrics of the evals.** With new ones, the scores could not be compared.
- **New names for folders, commands, labels, or skills.** Only text changes.
- `backlog` **A glossary for adopters (#27).** The plugin must answer how the terms reach
  another project.

## Design

**The file.** `GLOSSARY.md` is at the root, because it covers more than the conventions. A row has
the term, its meaning, and the phrases that are never right. A page that explains a term in full,
such as `levels.md`, keeps its rules, and the row links to it. A second table explains the words
that only merged artifacts use: gate, risk tier, product owner, and the old names below.

**The terms that change.** The originator decided the rows originator, person, and define and verify:

| Term | Meaning | Instead of |
|---|---|---|
| originator | Who asks for a change, decides what it must do, and approves it. Someone who only sends a PR is not the originator | "the person", "the owner", and "reviewer", where they mean this |
| person | Anyone who is not an agent. "A human merges every PR" becomes "a person" | "human" |
| code owner | Who approves changes to the files in GitHub's `CODEOWNERS` | "the owner" of the conventions |
| define, verify | The first and the fourth stage. The stages are now define, design, build, verify, and deploy. The word "stage" is only needed where the name could mean something else | "plan stage", "test stage" |
| plan | Only the artifact. The private plan for a medium change becomes "the steps" | |
| round | One PR that the originator reviews and merges | |
| eval batch | The paid eval runs for one change to a skill or an agent | "round" |
| reading | One use of the fresh reader on a draft | "round" |
| agent review | The review by the agent `change-reviewer` | "the review by an agent" |
| PR | A pull request on GitHub, also in headings and descriptions | "pull request" |
| kind | The label of a PR. "Kind of artifact" is written in full, and other uses get another word | |

The glossary also declares the terms that keep their meaning: adopter, maintainer, agent, change,
level, stage, phase, artifact, intent, brief, spec, guarded file, backlog, entry, mark, area, eval
case, and run. Each meaning comes from the page that explains the term today.

**The stages keep their order and their content.** Two names change, so they differ from the
Anthropic articles and from the [foundation intent](../intents/0001-wongchon-foundation.md). The glossary
maps the old names to the new ones.

**The check.** A new command of the checker reads the phrases that are never right from the
glossary: "human", "the owner", "pull request", "review by an agent", "plan stage", and "test
stage". It searches the Markdown texts in use, with their comments and descriptions, also across
a line break and in the plural. It skips code, so a text can still quote a phrase. CI runs it on
every PR. A word that is sometimes right, such as "round" or "the person", stays a matter of
judgment.

**The approvals stay.** "Ask the owner" about paid evals becomes "ask the originator", and the
code owner still approves the conventions. `GLOSSARY.md` gets a code owner too, joins the guarded
files, and has the area conventions.

**The evals.** Their example project gets a copy of the glossary, as it has one of the
conventions. Otherwise the new links would lead nowhere.

## Alternatives considered

| Alternative | Why it lost |
|---|---|
| The old names of the stages, always with the word "stage" | The originator first chose this, and changed it in the review of the work. The names still clashed with the artifact `plan` and the commit type `test`, so a scope such as `test(test)` was possible |
| A new name for the build stage too | It clashes with the commit type `build`, but this repository has never used that type |
| "Owner" for the originator | It clashes with GitHub's code owners |
| Only prose, without a check | The conventions prefer a check, and the old words would come back |

## Cross-cutting concerns

- **A new word changes what a skill does.** The eval batch shows this. The conventions set its
  ceiling at 20 US dollars, but the batches in PR 35 and PR 51 cost 25 and 34. Before the batch
  starts, the originator gets an estimate and approves an amount for this batch only.
- **A replacement changes a rule by accident,** for example where "the person" means anyone and
  not the originator. Each place is changed by reading it, not by search and replace, and the
  agent review compares the old and the new rule.
