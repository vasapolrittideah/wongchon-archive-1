# Artifacts

Each stage of a change writes one artifact, in a folder at the repository root:

| Stage | Folder | Says |
|---|---|---|
| Plan | `intent/` | The problem, the outcome, and the constraints |
| Design | `spec/` | The design and its trade-offs |
| Build | `plan/` | The files, the order of work, and the proof |

Merging an artifact to `main` approves it. The next stage starts after that.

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
