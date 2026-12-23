# Conventions

These rules apply to every change in this repository. Open only the file you
need:

- [Commit messages](./commits.md)
- [Branch names](./branches.md)
- [PRs](./pull-requests.md)
- [Labels](./labels.md)
- [Levels](./levels.md): how many rounds a change needs
- [Asking and confirming](./asking.md): what an agent asks, and when it waits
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
| The spec of a full change links to its intent before the plan | Checker: CI |
| An artifact that a PR moves is not new, and is approved when its old path is on `main` | Checker: CI |
| A PR for an artifact changes only artifacts, the roadmap, and the references | Checker: CI |
| A small PR, and the work of a medium change, reports the agent review | Checker: CI |
| A small or medium PR that changes a guarded file says why it is not full | Checker: CI |
| Artifact files are in a folder for their kind, and are named `NNNN-slug.md` | Checker: CI |
| One change shares one number and slug across its artifacts | Checker: CI |
| An artifact has the title and exactly the `##` headings of its [template](./templates/), in order | Checker: CI |
| Every section of an artifact has text | Checker: CI |
| The mark for work that is put off has the right form, and a name once in an artifact | Checker: CI |
| Every marked item on `main` is in the backlog | Checker: CI, when a PR adds an intent or a spec |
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
| An agent asks about what the originator will see, and stops when it is stuck | Prose: a tool cannot see the conversation. Eval cases test it |
| A medium or a full change waits for a yes to its summary | Prose: a tool cannot see the conversation. Eval cases test it |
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
cost money, so CI does not run them, and an eval batch has only the runs that the change needs.

### Choose the runs

When you change a file in `.claude/skills/` or `.claude/agents/`, or something in the table, ask
what the change can do to the work of an agent. Take every row that fits:

| The change | The eval cases to run |
|---|---|
| Only a path, a link, or words with the same meaning | None. The tests and a review check it |
| What a skill or an agent does, also when a rule moves to another page | The cases that test this behavior |
| When a skill starts, such as its description | The `trigger` cases that could now start another skill or none, and the `silent-*` cases that could now start one |
| A new case, or another prompt or rubric | That case |
| Another judge model | The cases that a model grades |
| Another model for the work, or a large change to a page that every skill follows | All cases |

Before you run anything, tell the originator which cases you chose, what you will learn from
them, and the cost that you expect from earlier batches. Ask for a maximum amount that covers
the evals, reruns, and the second judge. Then wait for a yes. The yes is for these cases and
this amount: another case, or more money, needs a new one.

In the PR, name the cases that you ran, or say why you ran none. Say also when no case tests
what you changed.

### Run them

Each case runs three times. This command runs the cases whose name fits `NAME`, which can be a
pattern such as `draft-*`. For other cases, use it again with another name and another `BATCH`
folder:

```bash
claude plugin eval .claude --case NAME --ablation none --runs 3 --max-cost-usd AMOUNT --judge-model JUDGE --output-dir BATCH --scaffold --keep-temp --no-publish --allow-tools Bash Write Edit
```

- **All cases:** use `--tag trigger`, and then `--tag quality`, in place of `--case NAME`.
- **A new case with the tag `quality`:** use `--ablation with-without` in its first batch. It
  also runs the case without the skill, and shows whether the skill helps. Later batches do not
  need this.
- **Another rubric or judge model:** let a second, stronger model grade the texts of the cases
  that you ran for it. Use the script once for each `BATCH` folder. It lists the grades on which
  the two models differ. A person decides those, from the rubric and the text, without being
  told who gave which grade:

  ```bash
  python3 scripts/second_judge.py BATCH/aggregate-result.json --model STRONGER --case NAME --max-cost-usd AMOUNT --output BATCH/second.json
  ```

- **Cost:** `AMOUNT` is what is left of the approved amount. The tool checks it only before a
  run starts, so leave room for the runs that are not finished, and for the second judge. An
  eval batch has a ceiling of 20 US dollars. When you need more, as for all cases, say in your
  question that the amount is above the ceiling.
- **Models:** `JUDGE` and `STRONGER` are model names. Do not use the default judge. In the
  first trial it failed answers that met every point of a rubric.
- **Set-up:** on Linux, install `bubblewrap` and `socat` first. Add `-j 4` to run four at a time.

### Read the result

A model does not answer in the same way each time, and the judge can be wrong too. So one failed
run says little: a case that goes well in 90% of its runs still fails at least one of three in
about a quarter of all batches.

| Failed runs of a case | What you do |
|---|---|
| One of three | Look for the cause: the skill, the agent, the case, or the judge. If you find one, fix it and run only that case again. If not, report the failed run. It does not show that the skill got worse |
| Two or three of three | Something is wrong. Find the cause before you go on |

- **Compare each case with the last batch that ran it.** When the prompt, the rubric, the judge,
  or the model for the work is another one, the scores cannot be compared. Say so.
- **Never run a case again only to get a pass.** Run it again after a fix.
- **The goal of a change** can ask that no case fails two of its three runs. Do not ask that every
  case passes all of them, or as many as in an earlier batch.
- **Read the runs.** `--keep-temp` keeps the folder of each run and prints its path. The
  transcript is `out/trace.jsonl`. A person reads every failed run. In the first eval batch of
  a new case, an agent reads every passed run with the skill, and compares what the agent did
  in it with the conventions. A grader can pass a run that breaks a rule.
- **Report in the PR:** the model, the scores, the scores of each case in its last batch, the number
  of runs, the cost, who read the runs, and the cause of each failed run. When there are any, add
  the scores without the skill, what the agent found in the passed runs, how often the two models
  differed, and which grades the person chose there.
- **Do not change a rubric only to make a run pass.** Change it when a person disagrees with
  the grade, and say so in the PR.
