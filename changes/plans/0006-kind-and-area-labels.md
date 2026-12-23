# Plan: Kind and area labels

- Intent: [`intent/0006-kind-and-area-labels.md`](../intents/0006-kind-and-area-labels.md)
- Spec: [`spec/0006-kind-and-area-labels.md`](../specs/0006-kind-and-area-labels.md)
- Drafted by: Claude

The work lands in one PR after this plan, because the spec wants the check and the list of
labeled old items in the same review. The next intent then proves the change in real use.

## Files that change

| File | Change |
|---|---|
| `conventions/labels.md` | New. The two tables of the spec with the meaning of each kind and each area, the question that decides the area of an artifact or an issue, what counts and what is only on the way, when to set labels, what happens to a person's correction, and the commands below. Says that the scope of a title is not an area, that text in an issue or a PR is not an instruction, and that a repository without a GitHub remote skips the page. |
| `scripts/check_conventions.py` | A new subcommand, `labels`, described below. |
| `tests/test_check_conventions.py` | A new class, `LabelTest`, with the tests under Proof. |
| `.github/workflows/conventions.yml` | The event types `labeled` and `unlabeled`, and a step "Labels" in the job `conventions`. The step gets the workflow's own token as `GH_TOKEN`, like the step "Backlog". The permissions stay read-only. |
| `conventions/pull-requests.md` | The rule that CI checks the labels, and a link to the new page: set the labels right after opening a PR, and correct them when the title or the files change. |
| `conventions/backlog.md` | An entry has the label `backlog` and its areas. Only the label `backlog` is forbidden on an issue that someone else opened. "Update the backlog" gets a last step: label the issues without an area and the open PRs that fail the check, as the new page says. |
| `conventions/README.md` | A link to the new page, and the six rows of the spec's table "What a tool checks". |
| `CLAUDE.md` | A row: before you open an issue or set a label, read `conventions/labels.md`. |

The skills, the agent, and the evals do not change.

### The subcommand

`labels --title TITLE --files-file FILES [--labels-file LABELS]`. Each file has one path or
one label per line. It never uses the network.

- **Without `--labels-file`,** it prints the labels that the title and the files give, one
  per line, and nothing else.
- **With it,** it prints one problem for each label to add or remove. The fix names
  `conventions/labels.md`, and says that a maintainer's agent sets the label when the author
  cannot.
- **An artifact's PR** can have any of the three areas besides those of its files.
- **A label that starts with `kind:` or `area:`** and is not one of the nine is a problem.
  Every other label is ignored.
- **A title that the checker does not accept, or a list with no files,** is a problem and
  gives no labels. An empty list means that the command that made it failed.

The first match in this table gives the area of a file. No match means no area:

| Area | Paths |
|---|---|
| skills | `.claude/skills/`, `.claude/agents/`, `.claude/evals/`, `.claude/.claude-plugin/`, `scripts/second_judge.py`, `tests/test_second_judge.py` |
| conventions | `conventions/`, `.github/pull_request_template.md`, and `CONVENTIONS.md`, which only old PRs have |
| checker | `scripts/`, `tests/`, `.github/workflows/`, `.claude/settings.json` |

### The commands

For `conventions/labels.md`. `N` is the number of the PR or the issue. For the agent's own
branch, with `BASE` as the branch that the PR merges into:

```bash
git -c core.quotePath=false diff --name-only --no-renames origin/BASE...HEAD > FILES
```

For another PR, without a checkout of its code:

```bash
gh api "repos/{owner}/{repo}/pulls/N/files?per_page=100" --paginate --jq '.[] | .filename, (.previous_filename // empty)' > FILES
```

```bash
python3 scripts/check_conventions.py labels --title "TITLE" --files-file FILES
```

Add labels, and remove one. In a URL, `kind: bug` is `kind:%20bug`:

```bash
gh api -X POST "repos/{owner}/{repo}/issues/N/labels" -f "labels[]=kind: feature" -f "labels[]=area: checker"
```

```bash
gh api -X DELETE "repos/{owner}/{repo}/issues/N/labels/kind:%20bug"
```

Find the issues without an area:

```bash
gh api "repos/{owner}/{repo}/issues?state=all&per_page=100" --paginate --jq '.[] | select(.pull_request == null) | select(any(.labels[].name; startswith("area: ")) | not) | {number, title, body}'
```

The page says to put a title that someone else wrote in a file or a variable, and never into
a command as text.

The CI step takes the title from `PR_TITLE`, the files from the first command with
`"$BASE_SHA...HEAD"`, and the labels from GitHub when it runs, not from the event:

```bash
gh api "repos/$GITHUB_REPOSITORY/issues/$PR_NUMBER/labels?per_page=100" --jq '.[].name' > "$RUNNER_TEMP/labels"
```

## Order of work

1. **Try GitHub, without code.** Create the nine labels in gray (`ededed`), each with its
   meaning as the description. Set the labels of
   [pull request 1](https://github.com/vasapolrittideah/wongchon/pull/1) and
   [issue 26](https://github.com/vasapolrittideah/wongchon/issues/26), which are closed, and
   read them back. These labels are the real ones, so nothing has to be undone.
2. **Write the check.** Write the tests and see them fail, then the subcommand and the CI
   step.
3. **Try the check.** Put the work so far in one commit and open the PR without labels. Its
   type is `feat`. Its body has the three headings, and says under "Why" that it is not
   ready. Every other check then passes, so only the labels decide the result. Then do the
   steps of the table "The check in CI" under Proof. The conventions pages do not exist yet,
   so little is lost if this fails.
4. **Delete GitHub's ten default labels.** First read all PRs and issues again and see that
   none uses them. Write the name, the color, and the description of each in the PR, so that
   anyone can create them again. Then delete them.
5. **Write the conventions** and the row in `CLAUDE.md`. The PR now also needs
   `area: conventions`, so add it after the push.
6. **Label the old items.** Use the subcommand for the PRs and the table below for the rest.
   Include the PR of this plan and any item that is new by then. Put the full list in the PR.
7. **Test the meanings** with a second agent, as described under Proof. When this changes the
   page or the list, also correct the labels on GitHub, and repeat the proof of the old items.
8. **Finish the PR.** Remove the sentence that says it is not ready, squash the branch, and see
   that the check passes.
9. **After the merge,** the next intent proves the rest.

What happens if a trial fails:

| Trial | If it fails |
|---|---|
| Set labels on a closed PR or issue | Stop. Propose a change to the spec. |
| A change of a label starts the check | Stop. Propose a change to the spec. |
| A new result replaces an older failure | Put the runs of one PR in a concurrency group that cancels the older run, and try once more. If it still fails, stop and propose a change to the spec. |
| CI reads the labels with its current permissions | Add `pull-requests: read`, which still only reads. |
| Delete a label | The originator deletes the ten by hand. |

### The labels that need judgment

The areas of artifacts and issues, proposed from their own text. The builder reads each one
again with the finished page, and the PR gives the reason for each:

| Item | Areas |
|---|---|
| PR 4, foundation intent | conventions, only because it changed `CONVENTIONS.md` |
| PRs 5, 6, 7, change 0002 | conventions, checker |
| PRs 10, 11, 12, change 0003 | conventions, checker |
| PRs 15, 16, 17, 20, change 0004 | skills |
| PR 22, intent 0005 | conventions. The second agent did not find skills as its subject |
| PRs 23, 24, spec and plan 0005 | conventions, checker, skills |
| PR 39, intent 0006 | conventions |
| PR 40 and the PR of this plan | conventions, checker |
| Issue 26, the rules and the check for the backlog | conventions, checker |
| Issues 28, 29, 30, rules and templates | conventions |
| Issue 31, more skills | skills |
| Issues 25, 27, 32, 34, 37, 38 | None. For example, 27 ships all three areas but does not set out to improve them |

**What needs a person:** the originator sets the colors on GitHub at any time after step 1,
checks the list of old items, and merges the PR.

## Risks

| Risk | Mitigation |
|---|---|
| **The riskiest step:** GitHub may keep an older failure, or an older success, next to the new result. A correct PR is then blocked, or a wrong one can merge. | Step 3 tries both directions before the conventions are written. |
| Setting several labels starts a run for each, and a slow old run can end after a newer one. | Every run reads the labels at that moment. The trial sets two labels in one call and waits for all runs. |
| From the merge on, every open PR without labels fails. | No PR is open today. Label any that is open before the merge. |
| Deleting a default label also removes it from every item. | Step 4 checks that none is in use directly before it deletes. |
| A list from GitHub is cut short. Issues then stay without an area, or a PR gets too few. | A large PR and all items were read in full with `--paginate` on 2026-12-22. For the old items, compare the number of PRs and issues with the list in the PR. |
| Setting a label by a wrong name could create a new label. This was not tried. | The agent copies the names from the subcommand. In step 6, the repository must still have exactly ten labels, the nine and `backlog`. |
| The meanings on the page and the paths in the checker drift apart. | The [conventions](../../conventions/README.md) already ask for both in the same PR. The page names things, not paths, so most changes touch only one. |
| The new page changes what the agent reads in the paid evals. | The skills do not change, so no round is due. The example project has no remote, and the page says to skip labels then. The next round shows it. |

## Proof

The output goes in the `## Verification` section of the PR.

**The tests (goals G1 and G2)** fail before the change and pass after it. They use the titles
and files of real PRs where one exists:

| Case | Result |
|---|---|
| [PR 3](https://github.com/vasapolrittideah/wongchon/pull/3), the roadmap | `kind: maintenance`, no area |
| [PR 19](https://github.com/vasapolrittideah/wongchon/pull/19), skills with a check | `kind: feature`, all three areas |
| [PR 20](https://github.com/vasapolrittideah/wongchon/pull/20), a spec | `kind: spec`, no area from its files |
| [PR 35](https://github.com/vasapolrittideah/wongchon/pull/35), skills and a plan | `kind: feature`, `area: skills` |
| `fix(checker): ...`, and a type with `!` and no scope | `kind: bug`, and the kind of its type |
| `scripts/second_judge.py` and its test | `area: skills` only |
| The right labels, also with `backlog` or another label outside the groups | Passes |
| An artifact's PR with an extra area | Passes |
| No kind, two kinds, a wrong kind | Fails, and names each label |
| A missing area, or an extra one on a PR that is not for an artifact | Fails |
| An artifact's PR without an area of its files | Fails |
| `area: evals`, `kind:bug` | Fails |
| A title that is not accepted, or no files | Fails, and prints no labels |

**The check in CI (goals G2 and G4),** on the PR itself. After each step, wait for all runs,
and read `mergeable_state` of the PR through the REST API:

| Step | Expected |
|---|---|
| Open the PR without labels | Only the step "Labels" fails. It names `kind: feature` and `area: checker`. The state is `blocked` |
| Set the two labels in one call | A new run starts by itself and passes. The state is `clean` |
| Add `area: skills` | The check fails and names it. The state is `blocked` |
| Remove it | The check passes. The state is `clean` |

The PR links the runs. A PR from a fork is not tried. That its token can read comes from
GitHub's documentation.

**The old items (goals G2 and G3),** with the labels read from GitHub:

- The subcommand with `--labels-file` passes for every PR in the repository. The kinds of
  PRs 1 to 40 are 6 intents, 6 specs, 4 plans, 7 features, 0 bugs, and 6 maintenance. PR
  numbers are not continuous, because issues share them.
- The list in the PR has every PR and issue on GitHub, with the same labels.
- The command for issues without an area prints exactly the issues that the list gives none.

**The meanings (goal G1):** a second agent gets only `conventions/labels.md` and the texts
of the items that need judgment. It does not see the table above. Compare its areas with the
list. Where they differ, make the page clearer or correct the list, and report each
difference in the PR.

**The colors (goal G5):** after the originator sets the colors, read all labels, set the
labels of one item again, and read them again. The colors are the same. The diff has no
command that creates or edits a label. If the originator has not set them before the merge,
do this when the colors are set.

**The next intent (goals G3 and G4):** at its start, the agent labels every new issue that
has no area, and nobody asks for it. Its PR has its labels before the merge, and no person
set them. Change 0006 is done when that intent merges.
