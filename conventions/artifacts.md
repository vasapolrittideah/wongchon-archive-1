# Artifacts

Each stage of a change writes one artifact, in a folder at the repository root:

| Stage | Folder | Says | Template |
|---|---|---|---|
| Plan | `intent/` | The problem, the outcome, and the constraints | [`intent.md`](./templates/intent.md) |
| Design | `spec/` | The design and its trade-offs | [`spec.md`](./templates/spec.md) |
| Build | `plan/` | The files, the order of work, and the proof | [`plan.md`](./templates/plan.md) |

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

## Your judgment

- A new change takes the number after the highest one in use in any of the three
  folders. Check open PRs too.
- Copy the template, and replace each comment with your text. Keep every `##`
  heading as it is, in English and in the same order. Add structure with `###`
  headings. The text can be in any language.
- When a section does not apply, keep it and write "None" and the reason.
- Put a detail in the spec if changing it changes a trade-off or something a user
  relies on. Otherwise put it in the plan. For example, "CI is the authority, and
  the hook gives early feedback" is a spec decision. The hook's settings belong in
  the plan.

## Change an approved artifact

Change the same file through a PR. Git keeps the history.

- **Plan:** update it in the same PR as the code that departs from it.
- **Intent or spec:** merge the change before the work that depends on it
  continues.
- **After the last PR of the change merges:** give a new need a new number. Only
  corrections that keep the decisions, such as a broken link, go in the old file.

An artifact records one change. For the rules in force, read the
[conventions](./README.md).
