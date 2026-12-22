# Conventions

These rules apply to every change in this repository. Open only the file you
need:

- [Commit messages](./commits.md)
- [Branch names](./branches.md)
- [Pull requests](./pull-requests.md)
- [Artifacts](./artifacts.md)
- [Merging](./merging.md)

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
| Artifact files are named `NNNN-slug.md` | Checker: CI |
| One change shares one number and slug across its artifacts | Checker: CI |
| An artifact has the title and exactly the `##` headings of its [template](./templates/), in order | Checker: CI |
| Every section of an artifact has text | Checker: CI |
| Every file that a skill or an agent names exists | Checker: CI |
| Squash merge is the only merge method | GitHub setting |
| Nobody pushes to `main` directly | Branch protection. The hook for agents |
| An agent force-pushes only with `--force-with-lease` | Checker: hook |
| A human merges every PR | Prose: GitHub cannot tell an agent from the account it uses |
| An agent force-pushes only its own PR branch | Prose: git does not record who owns a branch |
| Subject uses the imperative mood, and the body says why | Prose: judgment |
| Scope names the area changed | Prose: judgment |
| A new artifact takes the next free number | Prose: open PRs can hold numbers that are not on `main` |
| A detail goes in the spec or the plan, by the line in [`artifacts.md`](./artifacts.md) | Prose: judgment |
| An approved artifact changes through a PR to the same file | Prose: judgment |
| Keep a PR small | Prose: judgment |
| `## Verification` shows what was run and its result | Prose: judgment |

## Change a convention

Change the rule, the checker, its test, and this table in the same PR. The owner
in [`CODEOWNERS`](../.github/CODEOWNERS) approves it. Prefer a check over prose:
when the same mistake happens twice, make a tool catch it.

The checker reads the headings from the [templates](./templates/), and CI checks
every artifact. When you change a template, update every artifact in the same PR.
