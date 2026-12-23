# Artifacts

The [level](./levels.md) of a change says which artifacts it needs: none for a small change, a
brief for a medium one, and an intent, a spec, and a plan for a full one. Each one is in a
folder at the repository root:

| Stage | Folder | Says | Template |
|---|---|---|---|
| Define | `intent/` | The problem, the outcome, and the constraints | [`intent.md`](./templates/intent.md) |
| Design | `spec/` | The design and its trade-offs | [`spec.md`](./templates/spec.md) |
| Build | `plan/` | The files, the order of work, and the proof | [`plan.md`](./templates/plan.md) |
| Define and design, for a medium change | `intent/` | [The problem and the design](./levels.md#the-brief), on about one page | [`brief.md`](./templates/brief.md) |

Merging an artifact to `main` approves it. The next stage starts after that. An
artifact has no status line: on `main` it is approved, and in an open PR it is
proposed.

## Checked by a tool

- The file is named `NNNN-slug.md`: a four-digit number and a kebab-case name for
  the change.
- The intent, spec, and plan for one change share the same number and slug, for
  example `intent/0002-workflow-conventions.md` and
  `spec/0002-workflow-conventions.md`. A reader can then follow one change
  through every stage.
- The first line has the kind of artifact and a name, such as
  `# Spec: Workflow conventions`. In `intent/`, it is `# Brief:` or `# Intent:`.
- The `##` headings are exactly those of the template, in the same order. Add
  structure with `###` headings.
- Every section has text. When a section does not apply, write "None" and the
  reason. The template's comments do not count as text.
- Work that is put off has the mark from [`backlog.md`](./backlog.md), in the right
  form, and once in an artifact.

Run this after `git add` and before you commit:

```bash
git ls-files -z intent spec plan | xargs -0 python3 scripts/check_conventions.py artifacts
```

## Your judgment

- A new change takes the number after the highest one in use in any of the three
  folders. Check open PRs too.
- Copy the template, and replace each comment with your text. The headings and the
  mark `backlog` stay in English, and the text can be in any language.
- Follow these rules when you write the text:
  - Use the words of the [glossary](../GLOSSARY.md), and one word for one meaning in the
    whole artifact. For example, do not call the same thing a "check" in one section and a
    "validation" in the next.
  - Use the active voice: "CI checks the branch", not "the branch is checked".
  - Put the condition before the instruction: "If the check fails, fix the cause."
  - Put one idea in each sentence.
- Put a detail in the spec if changing it changes a trade-off or something a user
  relies on. Otherwise put it in the plan. For example, "CI is the authority, and
  the hook gives early feedback" is a spec decision. The hook's settings belong in
  the plan.

## Change an approved artifact

Change the same file through a PR. Git keeps the history.

- **Plan or brief:** update it in the same PR as the work that departs from it. Before a brief
  changes its outcome or a decision of the originator, ask.
- **Intent or spec:** merge the change before the work that depends on it
  continues.
- **After the last PR of the change merges:** give a new need a new number. Only
  corrections that keep the decisions, such as a broken link, go in the old file. Such a
  correction is a small change.

An artifact records one change. For the rules in force, read the
[conventions](./README.md).
