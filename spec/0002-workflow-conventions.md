# Spec: Workflow conventions

- Intent: [`intent/0002-workflow-conventions.md`](../intent/0002-workflow-conventions.md)
- Drafted by: Claude
- Status: Proposed. Merging this file to `main` approves it.
- Structure: follows the Google design doc sections described in
  [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/).

## Context and scope

Wongchon develops itself under the temporary v0 conventions in
`CONVENTIONS.md`. The accepted intent names four problems with v0: nothing
enforces it, it is one file that does not scale, its trailer rule cannot hold
after a squash merge, and it has gaps found in use.

This spec designs the real conventions that replace v0. It covers the topics v0
covers: commit messages, branch names, pull requests, artifacts, and merging.
It works within the foundation intent: Claude Code only, GitHub only, and the
Anthropic process.

## Goals and non-goals

Goals, from the intent:

- G1. Cover the v0 topics: commit messages, branch names, pull requests,
  artifacts, and merging.
- G2. Enforce each machine-checkable rule with a named tool. A failure says how
  to fix it.
- G3. Keep each judgment rule as short prose.
- G4. An agent loads only the conventions its task needs. `CLAUDE.md` stays under
  one page.
- G5. Show each enforced rule failing on a real violation.
- G6. Replace `CONVENTIONS.md` in the same PR.
- G7. Base conventions on existing standards. Keep squash merge as the only
  merge method.

Non-goals:

- Artifact templates for `intent`, `spec`, and `plan`.
- Packaging any of this as a plugin. The design only avoids blocking it.
- Code style, test, and review conventions.
- Enforcing rules on contributors outside GitHub PRs, such as local commits that
  are never pushed.

## Design

### Overview

Replace `CONVENTIONS.md` with a `conventions/` folder that has one short file per
topic. One script checks every machine-checkable rule. It runs in two places:

- a Claude Code hook, which stops the agent before a bad commit or push, and
- a GitHub Actions check on every PR, which is the authority for every
  contributor.

GitHub settings enforce the rules that a script cannot. Prose keeps only the
rules that need judgment.

### Files

```
CLAUDE.md                          Under one page. Commands, and links to conventions/.
conventions/
  README.md                        Index and the rule table: each rule and what enforces it.
  commits.md
  branches.md
  pull-requests.md
  artifacts.md
  merging.md
scripts/check_conventions.py       One checker, Python 3 standard library only.
tests/test_check_conventions.py    Tests built from real past violations.
.claude/settings.json              PreToolUse hook that runs the checker on git commands.
.github/workflows/conventions.yml  Runs the checker and the tests on every PR.
.github/pull_request_template.md   The PR body headings.
.github/CODEOWNERS                 Owner of the conventions and their tools.
```

Each file in `conventions/` holds the rules of one topic, the reason for each,
and the tool that enforces it. `CLAUDE.md` names the files, so an agent opens
only the one for its current task.

### Rule table

| Rule | Enforced by |
|---|---|
| Commit subject is `type(scope): subject` with a v0 type | Checker: hook on `git commit`, CI on every PR commit |
| Subject is lower case, has no trailing period, and is at most 72 characters | Checker |
| Body lines are at most 72 characters, except trailers and URLs | Checker |
| Branch is `type/short-description`, or an environment branch such as `claude/...` | Checker: CI on the PR head branch |
| PR title matches the commit format | Checker: CI |
| PR title equals the subject of the PR's one commit | Checker: CI |
| A PR has exactly one commit when it merges; `fixup!` commits fail the check | Checker: CI. The failure says to run `git rebase --autosquash` |
| PR body has `## Why`, `## What changed`, and `## Verification`, in order | Checker: CI. Template: `.github/pull_request_template.md` |
| PR body has no hard-wrapped lines and no agent session link | Checker: CI |
| Artifacts are `intent/`, `spec/`, or `plan/` files named `NNNN-slug.md` | Checker: CI on all artifact files |
| One change shares one number and slug across its artifacts | Checker: CI |
| Squash merge is the only merge method | GitHub setting (already set) |
| Nobody pushes to `main` directly | GitHub branch protection, and the hook for agents |
| An agent force-pushes only with `--force-with-lease`, and never to `main` | Hook |
| A human merges every PR | GitHub: only maintainers can merge. Prose for agents |
| Subject uses the imperative mood. The body says why. | Prose: judgment |
| Keep a PR small. Open a new PR when the scope grows. | Prose: judgment |
| `## Verification` shows what was run and its result | Prose: judgment |

### Checker

`scripts/check_conventions.py` has one subcommand per subject:

```
check_conventions.py commit-msg <file>
check_conventions.py branch <name>
check_conventions.py pr --title <title> --body-file <file> --commits-file <file>
check_conventions.py artifacts <path>...
check_conventions.py git-command <command>
check_conventions.py claude-hook
```

- It exits 0 on success. On failure it exits 1 and prints one line per problem:
  the rule, what it found, and how to fix it. For example:
  `commit subject: "Add intent" is not "type(scope): subject". Fix: docs(intent): add ...`
- `git-command` reads the command that the agent is about to run. It checks the
  message of `git commit -m` or `-F`, blocks `git push` to `main`, and blocks
  `--force` without `--force-with-lease`.
- `claude-hook` reads a hook event from stdin and checks its command in the same
  way. It exits 2 on failure, because exit code 1 does not block a Claude Code
  tool call.
- It uses only the Python 3 standard library, so CI and the hook need no install
  step.

### Claude Code hook

`.claude/settings.json` adds a `PreToolUse` hook with matcher `Bash` and the
filter `Bash(git *)`. It runs `check_conventions.py claude-hook`. On failure the
hook exits 2, so Claude Code blocks the call and shows the checker's message to
the agent.

### CI

`.github/workflows/conventions.yml` runs on `pull_request` events: `opened`,
`edited`, `synchronize`, and `reopened`. It:

1. runs the tests, then
2. checks every commit in the PR, the head branch name, the PR title and body,
   and all artifact files. A new file can clash with one already on `main`, so
   checking only the changed files would miss it.

The `edited` event matters: changing the PR title or body reruns the check.

### GitHub settings

- **Branch protection on `main`:** require a pull request and the `conventions`
  check, and block force-pushes and deletion.
- **Required approvals: none.** PRs open under the maintainer's account, and
  GitHub does not let an author approve their own PR. The human gate is the
  maintainer's merge.
- **Squash message default:** keep "Default message". It uses the one commit's
  message, which the checker has already validated.

These settings belong to the maintainer. The plan lists them as manual steps.

### Agent session after a squash merge

Keep `Claude-Session:` as a line at the end of the commit body. After a squash
merge, git parses only the `Co-authored-by:` paragraph that GitHub appends as
trailers. The link stays in the history, and `git log --grep` finds it. No tool
depends on parsing it as a trailer.

### Open questions from the intent

1. **Files:** one file per topic in `conventions/`, indexed by
   `conventions/README.md`.
2. **Enforcement:** see the rule table.
3. **Agent session:** see [Agent session after a squash merge](#agent-session-after-a-squash-merge).
4. **Templates:** `.github/pull_request_template.md`. Agents open PRs through the
   API, so the template guides humans, and CI checks everyone.
5. **Owner:** the maintainer, `@vasapolrittideah`, owns `conventions/`,
   `scripts/`, `.claude/`, and `.github/` through `.github/CODEOWNERS`.
6. **Ships to adopters:** the `conventions/` files, the checker, the hook, and the
   workflow use no paths or names specific to this repository, so a later release
   can package them. The `claude/...` branch exception and `CODEOWNERS` stay
   repository-specific.

## Alternatives considered

| Decision | Alternative | Why not |
|---|---|---|
| A Python checker with no dependencies | [commitlint](https://commitlint.js.org/), the common Conventional Commits checker | It needs Node.js and a package install in CI and in the hook. It checks only commit messages, so branches, PRs, and artifacts would still need a second tool. |
| A Claude Code hook plus CI | Local git hooks through a hook manager such as pre-commit or Husky | Each contributor must install them, and they are easy to skip. The hook covers the agent with no install, and CI covers everyone. |
| One file per topic | Keep one `CONVENTIONS.md` | Every agent would read every rule on every task, and the file grows with each rule. |
| Plain files linked from `CLAUDE.md` | One skill per topic | A skill's description is always in context, and its body loads when Claude decides it matches. Conventions are needed on a known event, such as a commit, and the checker already tells the agent what is wrong. A skill can come later if agents miss the files. |
| Merge is the human gate | Require one approval | GitHub blocks an author from approving their own PR, so with one maintainer no PR could merge. |
| `Claude-Session:` as plain text | Edit each squash message so all trailers form one paragraph | It undoes the default-message workflow and adds a manual step to every merge. |
| `Claude-Session:` as plain text | Store the session link outside git, such as only in the PR | The link would be lost from the history. |

## Cross-cutting concerns

### Security

- The hook matches the command as text, so an agent can bypass it, for example
  with an alias or a subshell. It is a guardrail. CI and branch protection are
  the controls.
- The workflow needs only read access to the repository. It runs with
  `permissions: contents: read` and uses no secrets.

### Reliability

- A hook that times out does not block the call. The checker must stay fast,
  and CI catches anything the hook misses.
- The project hook loads only when Claude Code starts at the repository root.
  Elsewhere, only CI applies.

### Review workflow

- During review, a PR with `fixup!` commits fails the check on purpose. The
  failure is the signal that the PR is not ready to merge.
- GitHub writes the squash commit after CI runs. The checker validates the
  inputs to that commit, the one commit and the PR title, not the result.

### Ownership

- With one maintainer, there is no approval gate before the merge. A second
  maintainer would allow one required approval.
