# Plan: Artifact templates

- Intent: [`intent/0003-artifact-templates.md`](../intents/0003-artifact-templates.md)
- Spec: [`spec/0003-artifact-templates.md`](../specs/0003-artifact-templates.md)
- Drafted by: Claude

The work lands in two PRs after this plan. PR A is prose, and PR B is code. Each
PR has one commit and passes the checks that exist when it merges.

## Files that change

### PR A: the templates and the existing artifacts

| File | Change |
|---|---|
| `conventions/templates/intent.md`, `spec.md`, `plan.md` | New. The title, the lines above the first section, and the headings from the spec, with a comment under each heading that says what to write. |
| `conventions/artifacts.md` | Link the templates. Add the line between a spec and a plan, the meaning of `main` instead of a status line, and the rule for changing an approved artifact. |
| `CLAUDE.md` | "Add an intent, spec, or plan" becomes "Add or change". |
| `intent/0001-wongchon-foundation.md` | Remove the status line. Add "Out of scope": the maintain stage, and a pointer to open question 4 for the rest. |
| `intent/0002-workflow-conventions.md` | Remove the status line. Add "Out of scope" from the non-goals in spec 0002 that the intent stage already knew: artifact templates and the plugin package. |
| `intent/0003-artifact-templates.md` | Remove the status line. Move the "Out of scope" list under its own heading. |
| `spec/0002-workflow-conventions.md` | Remove the status line. Trim it as in the next table. |
| `plan/0002-workflow-conventions.md` | Remove the status line. Take over the details that spec 0002 loses. |

What happens to each part of the design in spec 0002:

| Part | Action |
|---|---|
| Overview, rule table, GitHub settings, agent session, answers to open questions | Keep. They are decisions. |
| Files | Delete the file tree, which plan 0002 already lists. Keep one sentence: one file per topic, so that an agent opens only what it needs. |
| Checker | Keep that there is one checker, that it needs no install, and that each message names the fix. Move the subcommand list and the exit codes to plan 0002. |
| Claude Code hook | Keep that the hook blocks a bad command before it runs. Delete the matcher and the filter, which plan 0002 already has. |
| CI | Keep that CI checks the whole PR and every artifact file, and why. Move the event list, and the reason for the `edited` event, to plan 0002. |

### PR B: the check

| File | Change |
|---|---|
| `scripts/check_conventions.py` | The `artifacts` subcommand also reads each file and checks its title, headings, and content against the template of its kind. |
| `tests/test_check_conventions.py` | New tests, listed under Proof. The existing artifact tests name files that do not exist, so they now create them in a temporary folder. |
| `tests/fixtures/` | New. Intent 0001 as it was before PR A. |
| `conventions/artifacts.md` | The three checked rules, under "Checked by a tool". |
| `conventions/README.md` | Rows for the new rules in the table. "Change a convention" says that a template change updates every artifact in the same PR. |
| `ROADMAP.md` | Remove the answered open question about specs and plans. |

The CI workflow does not change. It already runs the `artifacts` subcommand on
every artifact.

## Order of work

1. **PR A: write the templates and move the artifacts to them.** Start with the
   three templates, then the artifacts, then the conventions. For spec 0002, copy
   each detail to plan 0002 before deleting it from the spec.
2. **PR B: turn on the check.** Write the tests first and see them fail. Then
   change the checker until they pass. Update the conventions last.

PR A comes first because CI checks every artifact. If the check came first, its
own PR would fail on three intents that have no "Out of scope" section. The split
also lets the reviewer read the trimmed spec without code beside it.

## Risks

The riskiest step is trimming spec 0002, because no tool can tell whether a
decision was lost.

| Risk | Mitigation |
|---|---|
| A decision disappears from spec 0002 | PR A's body lists every removed paragraph and where its content is now. The reviewer checks that list against the diff. |
| An "Out of scope" section adds a decision that nobody approved | Use only text from merged files, and name the source of each item in PR A's body. |
| An artifact departs from its template between PR A and PR B | PR B's first run checks every artifact and fails on it. |
| A heading inside a code block or a comment counts as a section | Use the code block handling that the PR body check already has, and remove comments first. One test covers each case. |
| A section with only a code block counts as empty | Look for headings with code blocks hidden, but look for content in the original text. One test covers it. |
| The checker finds the templates only when it runs from the repository root | Find them from the script's own location. One test runs the checker from another folder. |

## Proof

Each item is checked before its PR opens, and its output goes in the PR's
`## Verification` section.

PR A:

- **The artifacts fit the templates.** A throwaway script compares the headings of
  every artifact with its template and finds no difference. The same script, run
  before PR A, reports the missing "Out of scope" section in all three intents and
  nothing else.
- **No links break.** Every relative link in the changed files points to a file and
  a heading that exist.

PR B:

- **Tests:** `python3 -m unittest discover tests` passes, and the new tests fail
  without the checker change.
- **Bad examples fail (goal G3).** Each message names the file and the fix:

  | Example | Source | Expected failure |
  |---|---|---|
  | An intent with no "Out of scope" | Real: intent 0001 before PR A | missing heading |
  | A spec with no "Alternatives considered" | Constructed | missing heading |
  | A plan with a "Design" section | Constructed | heading not in the template |
  | Two sections in the wrong order, and a repeated section | Constructed | order of the headings |
  | A section with only the template's comment | Constructed | empty section |
  | A title that starts with another kind | Constructed | title |
  | An empty file | Constructed | title and headings |

- **Good examples pass.** These are every artifact in the repository (goal G4), an
  intent written in Thai (goal G5), a section with "None" and a reason, and an
  artifact with third-level headings.
- **The template is the only source (goal G1).** A test copies the checker and the
  templates, renames one heading in the copied template, and sees an artifact fail
  that passed before.
- **CI fails on a bad artifact (goal G2).** Before review, push a commit to PR B
  that removes a section from an artifact. The "Artifacts" step fails. Remove the
  commit, and the check passes. PR B's body links both runs.
