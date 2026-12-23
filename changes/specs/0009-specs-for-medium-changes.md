# Spec: Specs for medium changes, and one folder for all artifacts

- Intent: None. A medium change starts with its spec
- Author: vasapolrittideah (originator)
- Drafted by: Claude, from backlog entry
  [49](https://github.com/vasapolrittideah/wongchon/issues/49) and the originator's decisions
- Parent: [`0001-wongchon-foundation.md`](../intents/0001-wongchon-foundation.md)

## Context and scope

The one artifact of a medium change, the brief, does not fit the rest of the process:

- **No source has it.** Wongchon [follows the Anthropic articles](../../references/README.md) for its
  artifacts, and they have an intent, a spec, and a plan. [Spec 0007](./0007-review-rounds.md)
  added the brief without a source.
- **The name does not say what is inside.** "Brief" says that the text is short. A product brief
  is usually about the problem, but ours also holds the design.
- **It is in the wrong place.** The goal of a medium change is clear, and the way to reach it is
  open. So a brief is mostly a design, but it is in `intent/`, and its PR has the label
  `kind: intent`. A tool has to read the first line of a file to know what it is.

The folders have a problem too. `intent/`, `spec/`, and `plan/` are three folders at the root for
one record, their names are singular, and `spec/` clashes with the tests of a Ruby project.

The sources support a medium change with only a spec, without prescribing it. One thing departs from them: the playbook keeps
intents in `intent/` at the root. The
[best practices for Claude Code](https://code.claude.com/docs/en/best-practices) describe the same
steps: Claude asks questions, writes `SPEC.md`, builds from it in a new session, and an agent
reviews the work against it. The
[playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) lets a plan start from
"intent.md or spec.md". Neither says what a medium change needs.

## Goals and non-goals

There are three kinds of artifacts, and all of them are in `changes/`:

| Level | Artifacts before the work | Folder |
|---|---|---|
| Small | None | |
| Medium | A spec | `changes/specs/` |
| Full | An intent, a spec, and a plan | `changes/intents/`, `changes/specs/`, `changes/plans/` |

The number of rounds stays the same for each level.

The change is done when these goals are met:

- **G1:** every artifact is in `changes/`, the three old folders are gone, and a search shows that every
  relative link that works today still leads to a file,
- **G2:** no text in use has the word "brief" for an artifact, except where the glossary explains old
  words, and the template for it is gone,
- **G3:** unit tests show that CI accepts the work of a medium change with only a spec on `main`, and
  rejects it with nothing there, and that a full change still needs all three artifacts,
- **G4:** in a paid eval batch, a plain request for a medium change leads to a spec, and no case passes
  fewer of its runs than in [PR 57](https://github.com/vasapolrittideah/wongchon/pull/57), or the
  originator accepts it, and
- **G5:** after the merge, the check of the backlog passes with the new paths. The PR cannot show this, so
  the agent reports it in the conversation.

Non-goals:

- **Other rules for the levels.** The questions that choose a level, the four reasons for a full
  change, and the agent review stay.
- **New names for the kinds of artifacts.** The title `# Spec:`, the scope `docs(spec)`, the label
  `kind: spec`, and the files of the templates stay singular.
- **The decisions in merged artifacts.** Their place and their links change, and the two briefs get
  the form of a spec.
- `backlog` **Artifact folders for adopters (#27).** The plugin must answer where an adopter's
  project keeps its artifacts.

## Design

The originator decided that a medium change uses a spec, that the folders have these names, and
that both parts are one change. One change needs only one paid eval batch. The rest is Claude's
choice.

**The spec of a medium change** has the same template as every spec. Without an intent, it also
says what the intent would say. The line `- Intent:` says "None", and why:

| In a brief | In the spec |
|---|---|
| Problem | Context and scope |
| Proposed outcome, with "Done when" | Goals and non-goals, as numbered goals that someone can check |
| Out of scope | Goals and non-goals, as non-goals |
| Design | Design, and Alternatives considered |
| Risks | Cross-cutting concerns |

It leaves no question open, and the PR with the work shows a proof for each goal. No plan follows,
so the author decides the steps of the work. When the work departs from the spec, the same PR
updates it, as for a brief today. So there is no third round. The spec of a full change keeps its
rule: its update merges first. The comments in the template cover both cases. The target for its
length becomes about 100 lines. It was 80, but the nine briefs of the evals in
[PR 51](https://github.com/vasapolrittideah/wongchon/pull/51) had 89 to 105.

**Numbers.** A number belongs to a change, and not to a folder. A new change takes the number after
the highest one in all three folders, as today. The files of a full change always share one
number, and a folder can lack a number. The page about artifacts says so.

**When the level changes:**

- **From medium to full:** the agent writes the intent with the same number, and it merges first.
  Then the spec, in its open PR or in a new one, links to the intent and answers its open
  questions. The plan follows. CI rejects a change to the spec in the PR of the intent. It also
  rejects the plan while the spec on `main` has no link to the intent, and the skill for a plan
  stops too.
- **From full to medium:** an intent on `main` counts as the spec, as it counts as the brief today.

**The skills.** `write-spec` also starts from a request for a medium change, and `write-intent` only
from one for a full change. If the level does not fit the skill that started, the agent continues
with the other skill. `write-spec` still stops when the change has an intent that is not on `main`,
also in an open PR. What both do first, which is to choose the level, read the backlog, and split
the request, moves to a page that they share. The rule about the comments of a backlog entry is
also on the main page of both skills, because the evals showed that an agent can load them before
it has read the shared page. The special rules for a medium change get their own
page, because in PR 51 the rules for a brief on the main page seemed to make intents worse. The
agent `fresh-reader` tests a spec without an intent as it tests a brief today: it lists what it
would have to guess before it could build the change.

**The checker and CI:**

- The folder alone gives the kind of artifact. A file in `changes/` but in none of the three folders
  fails, and so does a new artifact in an old folder. An added intent needs the level full. An added spec
  can be medium or full, but when its intent is on `main`, it must be full.
- The check of the backlog also runs when a PR adds a spec, because a medium change starts with one.
- A PR moves an artifact when it removes the file from one folder for artifacts, new or old, and adds
  one with the same file name in another. The moved file is not a new artifact, and it counts as approved when its old path
  is on `main`, as the kind that it has there. Changes to its text are allowed, as they are today for an artifact that stays in
  its place. Without this rule, the PR with this work could not pass.

**The evals.** The example project and the graders get the new folders, also those that prove that no
draft exists. Those now look for an intent and for a spec. `draft-brief` becomes a case for the spec of a medium change, with the same request,
and `plain-medium` expects `write-spec`. Both passed all three runs in PR 57, and must do so again.
Both did. Two models differed about one run of `draft-medium-spec`, and the originator decided that it
passes.
The other cases keep their prompts and rubrics, so their scores can be compared.

**The old files.** The two briefs, 0008 and 0009, become specs with the same decisions. In the
other artifacts, only the targets of links change. The glossary explains "brief" and the old
folders as old words.

**After the merge,** the agent changes the paths in the source lines of the backlog. Today these are
27 lines in 9 issues. Before the merge, the new links would lead nowhere.

## Alternatives considered

| Alternative | Why it lost |
|---|---|
| Rename the brief to "proposal", with its own folder | The name fits, but it is one more kind of artifact without a source |
| Only an intent for a medium change | The originator would see the design only in the finished work. Spec 0007 rejected it for this reason |
| No artifact, and the decisions only in the conversation | A later session cannot read them, and only a merge is an approval |
| Numbers for each folder or each level | One number would mean several changes, and a new level would need a new number |
| One folder for each change, such as `changes/0009-name/spec.md` | It shows a change in one place, but the originator chose folders by kind |

## Cross-cutting concerns

- **The wrong skill starts, or none.** Two descriptions now fit a plain request. The eval cases for
  a plain request show this.
- **The eval batch costs money.** The last one cost 33 US dollars, and the conventions set a ceiling
  of 20. Merging this spec approves no amount. The agent asks first, with an estimate.
- **Old links break.** 15 merged PRs link to the old paths on `main`. This is accepted, because the
  files are easy to find by their number.
- **The backlog is wrong for some minutes** between the merge and the new source lines. Only a PR
  that adds an artifact in that time would fail, and it can run again.
- **The PR has many files.** Most are only moved. The PR lists the ones to read.
