# Glossary

These are the words of Wongchon. In every text in use, write each word only with the meaning on
this page, and write no other word for that meaning. The texts in use are `CLAUDE.md`,
`ROADMAP.md`, the [conventions](./conventions/README.md) with their templates, the skills, the
agents, the template for PRs, and the messages of the scripts. A new artifact follows this page
too.

CI fails when a page in use has a phrase from the last column. A phrase in code, such as
`human`, is a quote and does not count. The meanings are for nouns: a verb, as in "run the
check", has its everyday meaning. Whether a word has the right meaning is your judgment.

## People and agents

| Term | Meaning | Never write |
|---|---|---|
| originator | The person who asks for a change, decides what it must do, and approves it. Someone who only sends a PR is not the originator. Do not call the originator "the person" or "the reviewer" | `the owner` |
| person | Anyone who is not an agent. Use it when a rule is about every person, and not only about the originator | `human` |
| maintainer | A person who looks after the repository and can set its labels | |
| code owner | A person who approves changes to the files in GitHub's `CODEOWNERS` | |
| adopter | A person or a team that uses Wongchon in another project | |
| agent | An AI agent, such as Claude Code. One that has a file in `.claude/agents/` is called by its name, such as the agent `fresh-reader` | |

## A change

| Term | Meaning | Never write |
|---|---|---|
| change | One piece of work with a level, from the request to the last merge | |
| level | How many rounds a change has: small, medium, or full. See [levels](./conventions/levels.md) | |
| round | One PR that the originator reviews and merges. Evals and the fresh reader have no rounds | |
| stage | A part of the development process, in this order: define, design, build, verify, and deploy. The name can stand alone, as in a table or a scope. Add the word "stage" where the name could mean something else: "the design" is the content of a spec, and "the design stage" is the time when it is made | |
| define | The stage that says what is wrong and what is true when it is fixed | `plan stage` |
| verify | The stage that proves that the finished work does what was asked | `test stage` |
| phase | A row of the [roadmap](./ROADMAP.md). It is not a stage | |
| artifact | An intent, a spec, or a plan. See [artifacts](./conventions/artifacts.md) | |
| intent | The artifact with the problem, the outcome, and the constraints of a full change. The define stage produces it | |
| spec | The artifact with a design and its trade-offs. In a medium change, it is the only artifact, and it also holds the problem | |
| plan | The artifact with the files, the order of work, and the proof of a full change. It belongs to the build stage. "Plan" is no name of a stage, and never means the steps that you decide for yourself | |
| PR | A `pull request` on GitHub | `pull request` |
| agent review | The review of a finished small or medium change by the agent `change-reviewer`. See [levels](./conventions/levels.md#the-agent-review) | `review by an agent` |
| reading | One use of the agent `fresh-reader` on a draft | |
| summary | What an agent says that it understood, before the first artifact or the first edit of a change. See [asking and confirming](./conventions/asking.md#the-summary) | |
| proposal | A name or a place that the agent suggests and the originator will see. One yes can answer several. An artifact in an open PR is "proposed", but it is no proposal | |
| guarded file | A file that holds an approval or an access. See [levels](./conventions/levels.md#guarded-files) | |

## The backlog and the labels

| Term | Meaning | Never write |
|---|---|---|
| backlog | The list of work that waits. See [backlog](./conventions/backlog.md) | |
| entry | An open or closed issue in the backlog | |
| mark | The word `backlog` in front of an item in an artifact. It puts the work of that item off | |
| kind | The label that says what a PR is, such as `kind: feature`. See [labels](./conventions/labels.md). For an intent, a spec, or a plan, always write "kind of artifact" | |
| area | The label that says which part of Wongchon a PR or an issue is about | |

## The evals

| Term | Meaning | Never write |
|---|---|---|
| eval case | One test of a skill, in a folder of `.claude/evals/` | |
| run | One try of an eval case | |
| eval batch | All paid runs for one change to a skill or an agent. See [conventions](./conventions/README.md#change-a-skill) | |

## Words in older artifacts

The artifacts of the changes 0001 to 0009 keep the words of their time. The references
use the old names of the stages too:

| Old word | Read it as |
|---|---|
| `plan` as a stage | Define |
| `test` as a stage | Verify |
| `gate` | An approval by a person |
| `risk tier` | Level |
| `product owner`, `the person` | Originator, when it means who decides about a change |
| `the owner` | Code owner, when it is about who looks after the conventions, and otherwise originator |
| `reviewer` | A person who approves a change, most often the originator. In change 0004, it can also be the agent `fresh-reader`, and in change 0007 the agent `change-reviewer` |
| `human` | Person |
| `pull request` | PR |
| `round` of evals | Eval batch |
| `round` of the fresh reader | Reading |
| `review by an agent` | Agent review |
| `brief` | The spec of a medium change. It was a kind of artifact of its own until change 0009 |
| `intent/`, `spec/`, `plan/` | `changes/intents/`, `changes/specs/`, `changes/plans/` |

## Change this page

Add a term when a text needs a word with a special meaning. Put a phrase in the last column, as
code, only when it is wrong in every text. Before you commit, run the check:

```bash
git ls-files -z CLAUDE.md GLOSSARY.md ROADMAP.md .github conventions .claude/skills .claude/agents | xargs -0 python3 scripts/check_conventions.py terms
```
