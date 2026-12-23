# Conventions

These rules apply to every change in this repository. Open only the file you
need:

- [Commit messages](./commits.md)
- [Branch names](./branches.md)
- [PRs](./pull-requests.md)
- [Labels](./labels.md)
- [Levels](./levels.md): how many rounds a change needs
- [Artifacts](./artifacts.md)
- [Backlog](./backlog.md)
- [Merging](./merging.md)

The [glossary](../GLOSSARY.md) says what the words on these pages mean.

## What enforces each rule

A tool enforces every rule that a machine can check. Prose keeps only the rules
that need judgment.

- **Checker:** [`scripts/check_conventions.py`](../scripts/check_conventions.py).
- **CI:** [`conventions.yml`](../.github/workflows/conventions.yml) runs the
  checker on every PR. It is the authority for every contributor.
- **Hook:** [`.claude/settings.json`](../.claude/settings.json) runs the checker
  before Claude Code runs a git command. It gives early feedback, and an agent
  can get around it, so CI checks the same commits again.

| Rule | Enforced by |
|---|---|
| Commit subject is `type(scope): subject` with a listed type | Checker: hook and CI |
| Subject is lower case, has no trailing period, and is at most 72 characters | Checker: hook and CI |
| Commit body lines are at most 72 characters, except trailers and URLs | Checker: hook and CI |
| Branch is `type/short-description`, or an environment branch | Checker: CI |
| PR title uses the commit subject format and equals the commit subject | Checker: CI |
| A PR has one commit when it merges, with no `fixup!` commits | Checker: CI |
| PR body has the three headings in order | Checker: CI |
| PR body has no hard-wrapped lines and no agent session link | Checker: CI |
| PR body has no two horizontal lines in a row | Checker: CI |
| A PR has exactly one kind, the one that its title gives | Checker: CI |
| A PR that is not for an artifact has exactly the areas of its files | Checker: CI |
| An artifact's PR has at least the areas of its files | Checker: CI |
| A PR has its level, a reason, and a number that fits the level | Checker: CI |
| The earlier artifacts of a change are on `main` | Checker: CI |
| A PR for an artifact changes only artifacts, the roadmap, and the references | Checker: CI |
| A small PR, and the work of a medium change, reports the agent review | Checker: CI |
| A small or medium PR that changes a guarded file says why it is not full | Checker: CI |
| Artifact files are named `NNNN-slug.md` | Checker: CI |
| One change shares one number and slug across its artifacts | Checker: CI |
| An artifact has the title and exactly the `##` headings of its [template](./templates/), in order | Checker: CI |
| Every section of an artifact has text | Checker: CI |
| The mark for work that is put off has the right form, and a name once in an artifact | Checker: CI |
| Every marked item on `main` is in the backlog | Checker: CI, when a PR adds an intent |
| Every file that a skill or an agent names exists | Checker: CI |
| A text in use has no phrase that the [glossary](../GLOSSARY.md) forbids | Checker: CI, for Markdown files |
| Only people with triage access put work in the backlog | GitHub: only they can add a label |
| A backlog entry closes when the first PR of its change merges | GitHub, from `Closes #N` in the PR body |
| Squash merge is the only merge method | GitHub setting |
| The branch of a PR has the newest `main` when it merges | GitHub setting |
| Nobody pushes to `main` directly | Branch protection. The hook for agents |
| An agent force-pushes only with `--force-with-lease` | Checker: hook |
| A person merges every PR | Prose: GitHub cannot tell an agent from the account it uses |
| An agent force-pushes only its own PR branch | Prose: git does not record who owns a branch |
| Subject uses the imperative mood, and the body says why | Prose: judgment |
| Scope names the part of the repository that changes | Prose: judgment |
| An artifact's PR has the areas of its subject | Prose: judgment |
| An issue has every area that fits | Prose: judgment. A tool cannot tell "none fits" from "nobody looked" |
| The level fits the change | Prose: judgment. The agent `change-reviewer` and the originator check it |
| The agent review really ran, and dropped no finding about the level | Prose: a tool sees only the report |
| The originator confirmed a lower level for a change that is always full | Prose: GitHub cannot tell an agent from the account it uses |
| A new file that holds an approval or an access joins the guarded files | Prose: judgment |
| No tool changes the color of a label | Prose: no step edits a label |
| A new artifact takes the next free number | Prose: open PRs can hold numbers that are not on `main` |
| A detail goes in the spec or the plan, by the line in [`artifacts.md`](./artifacts.md) | Prose: judgment |
| A word has the meaning that the [glossary](../GLOSSARY.md) gives it | Prose: judgment |
| The text of an artifact follows the writing rules in [`artifacts.md`](./artifacts.md) | Prose: judgment |
| Work that waits is marked, and work that nobody intends to do is not | Prose: judgment. The merge approves it |
| The first PR of a change that starts from an entry has `Closes #N` | Prose: a tool cannot know where a change came from |
| An agent asks before it adds or drops other work in the backlog | Prose: GitHub cannot tell an agent from the account it uses |
| The title of an issue is clear without its body | Prose: judgment |
| An approved artifact changes through a PR to the same file | Prose: judgment |
| Keep a PR small | Prose: judgment |
| `## Verification` shows what was run and its result | Prose: judgment |

## Change a convention

Change the rule, the checker, its test, and this table in the same PR. The code owner in
[`CODEOWNERS`](../.github/CODEOWNERS) approves it. Prefer a check over prose: when the
same mistake happens twice, make a tool catch it.

The checker reads the headings from the [templates](./templates/), and CI checks
every artifact. When you change a template, update every artifact in the same PR.

## Change a skill

The checks above do not show whether a skill works. The evals do. They call a model and
cost money, so CI does not run them. When you change a file in `.claude/skills/` or
`.claude/agents/`, ask the originator, then run an eval batch and report it in the PR.

An eval batch has two commands. This one shows that each skill starts when it should, and stays
silent when it should not:

```bash
claude plugin eval .claude --tag trigger --ablation none --runs 3 --max-cost-usd 5 --judge-model JUDGE --scaffold --keep-temp --no-publish --allow-tools Bash Write Edit
```

This one compares the work with and without the skill:

```bash
claude plugin eval .claude --tag quality --ablation with-without --runs 3 --max-cost-usd 13 --judge-model JUDGE --output-dir BATCH --scaffold --keep-temp --no-publish --allow-tools Bash Write Edit
```

When a rubric or the judge model changes, let a second, stronger model grade the drafts of
the cases that changed:

```bash
python3 scripts/second_judge.py BATCH/aggregate-result.json --model STRONGER --case "draft-*" --max-cost-usd 2 --output BATCH/second.json
```

It lists the grades on which the two models differ. A person decides those, from the rubric
and the text, without being told who gave which grade.

- **Cost:** an eval batch has a ceiling of 20 US dollars, split over the three commands.
- **Models:** `JUDGE` and `STRONGER` are model names. Do not use the default judge. In the
  first trial it failed answers that met every point of a rubric.
- **Set-up:** on Linux, install `bubblewrap` and `socat` first. Add `--case NAME` to run
  one case, and `-j 4` to run four at a time.
- **Read the runs.** `--keep-temp` keeps the folder of each run and prints its path. The
  transcript is `out/trace.jsonl`. A person reads every failed run. In the first eval batch of
  a new case, an agent reads every passed run with the skill, and compares what the agent did
  in it with the conventions. A grader can pass a run that breaks a rule.
- **Report in the PR:** the model, the scores with and without the skill, the number of runs,
  the cost, who read the runs, what the agent found in the passed runs, how often the two
  models differed, and which grades the person chose there.
- **Do not change a rubric only to make a run pass.** Change it when a person disagrees with
  the grade, and say so in the PR.
