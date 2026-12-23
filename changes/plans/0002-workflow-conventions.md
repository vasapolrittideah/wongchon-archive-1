# Plan: Workflow conventions

- Intent: [`intent/0002-workflow-conventions.md`](../intents/0002-workflow-conventions.md)
- Spec: [`spec/0002-workflow-conventions.md`](../specs/0002-workflow-conventions.md)
- Drafted by: Claude

The work lands in two PRs after this plan, plus manual GitHub settings. Each PR
has one commit and passes the checks that exist when it merges.

## Files that change

### PR A: the checker

| File | Change |
|---|---|
| `scripts/check_conventions.py` | New. The checker with the six subcommands below. |
| `tests/test_check_conventions.py` | New. `unittest` tests, standard library only. |
| `tests/fixtures/` | New. Real past violations from this repository, one file each. |

The checker has one subcommand per subject:

```
check_conventions.py commit-msg <file>
check_conventions.py branch <name>
check_conventions.py pr --title <title> --body-file <file> --commits-file <file>
check_conventions.py artifacts <path>...
check_conventions.py git-command <command>
check_conventions.py claude-hook
```

- It exits 0 on success. On failure it exits 1 and prints one line per problem.
- `git-command` reads the command that the agent is about to run. It checks the
  message of `git commit -m` or `-F`, blocks `git push` to `main`, and blocks
  `--force` without `--force-with-lease`.
- `claude-hook` reads a hook event from stdin and checks its command in the same
  way. It exits 2 on failure, because exit code 1 does not block a Claude Code
  tool call.

### PR B: enforcement and the new conventions

| File | Change |
|---|---|
| `conventions/README.md` | New. Index and the rule table from the spec. |
| `conventions/commits.md`, `branches.md`, `pull-requests.md`, `artifacts.md`, `merging.md` | New. One topic each, moved from `CONVENTIONS.md` and updated by the spec. |
| `CLAUDE.md` | New. Under one page: the test command, the checker, and links to `conventions/`. |
| `.claude/settings.json` | New. The `PreToolUse` hook with matcher `Bash` and filter `Bash(git *)`. It runs `check_conventions.py claude-hook`. |
| `.github/workflows/conventions.yml` | New. Tests and checks on the `pull_request` events `opened`, `edited`, `synchronize`, and `reopened`, with `contents: read`. The `edited` event reruns the check when the PR title or body changes. |
| `.github/pull_request_template.md` | New. The three PR headings. |
| `.github/CODEOWNERS` | New. `@vasapolrittideah` for `conventions/`, `scripts/`, `.claude/`, and `.github/`. |
| `CONVENTIONS.md` | Deleted. |
| `ROADMAP.md` | Phase 2 done. Remove the v0 rules and the answered open questions. Point to `conventions/`. |
| `intent/`, `spec/` | Links to `CONVENTIONS.md` now point to `conventions/`. Text that describes v0 as it was stays as written. |

### Manual: GitHub settings, by the maintainer

| Setting | Value |
|---|---|
| Branch protection on `main` | Require a pull request and the `conventions` check. Block force-pushes and deletion. No required approvals. |
| Squash merge message | "Default message" (no change). |

## Order of work

1. **PR A: build the checker.** Write the tests from the fixtures first and see
   them fail. Then write the checker until they pass. The checker is not wired
   to anything yet, so this PR changes no behavior.
2. **PR B: wire it up and replace v0.** Add the hook, the workflow, the template,
   and `CODEOWNERS`. Write `conventions/` from `CONVENTIONS.md` and the spec.
   Delete `CONVENTIONS.md` in the same commit (goal G6). PR B is the first PR
   that the new workflow checks, so it must pass its own check.
3. **Manual settings.** After PR B merges, the maintainer turns on branch
   protection. The `conventions` check must have run once before GitHub can
   require it.
4. **First PR under the new conventions.** The next PR after PR B follows the
   new conventions and passes the check (done criterion 4).

PR A comes first because PR B's workflow runs the checker. Splitting them keeps
each PR small: PR A is code and tests, and PR B is wiring and prose.

## Risks

| Risk | Mitigation |
|---|---|
| The checker rejects a valid message, so the hook blocks the agent | Tests include the valid messages already on `main` as passing cases. The hook's failure message says what to change, so the agent is not stuck. |
| PR B fails its own new check | Run the checker locally on PR B's commit, title, and body before opening it. |
| The hook breaks every git command if the script path is wrong | Use `"$CLAUDE_PROJECT_DIR"/scripts/check_conventions.py` in the hook. Run the hook command by hand with a sample hook input before opening PR B. |
| Parsing `git commit -m` from a command string is fragile | Handle `-m`, repeated `-m`, `-F <file>`, and `--fixup`. For any other form, allow the command and leave it to CI. |
| Turning on branch protection blocks the maintainer's own merge | No required approvals, per the spec. The maintainer can still merge after the check passes. |
| Deleting `CONVENTIONS.md` breaks links | Search the repository for `CONVENTIONS.md` in PR B and update each link. |

## Proof

Each item is checked before its PR opens, and its output goes in the PR's
`## Verification` section.

- **Tests:** `python3 -m unittest discover tests` passes.
- **Real violations fail (goal G5).** Each fixture comes from this repository's
  history and must fail with a message that names the fix:

  | Fixture | Source | Expected failure |
  |---|---|---|
  | Two commits, one of them `fixup!` | PR #4 during review, commit `cf6a1fc` | one commit per PR, `git rebase --autosquash` |
  | Nine commits | PR #1 before it was squashed | one commit per PR |
  | PR title differs from the commit subject | PR #5 after the rename, commit `8d0e2dc` | title equals commit subject |
  | Hard-wrapped PR body | PR #1, first body | no hard-wrapped lines |
  | Session link in the PR body | PR #1, a later body | no session link |
  | `intent/wongchon.md` | PR #4, first version | `NNNN-slug.md` |

  Rules with no past violation in this repository get a constructed case, marked
  as constructed in the test name: a subject without a type, an upper-case
  subject, a trailing period, a body line over 72 characters, a bad branch name,
  missing PR headings, an unmatched artifact number, `git push origin main`, and
  `git push --force`.
- **Valid history passes.** Every commit subject and body on `main` today passes
  `commit-msg`.
- **The hook blocks.** In a Claude Code session started at the repository root,
  `git commit -m "Bad message"` is blocked, and the agent sees the checker's
  message. If this session does not load the new project settings, the
  maintainer runs this check in a new session and reports the result on PR B.
- **CI runs.** PR B's `conventions` check runs and passes. A test edit of PR B's
  title to break the format makes it fail, and restoring the title makes it pass.
