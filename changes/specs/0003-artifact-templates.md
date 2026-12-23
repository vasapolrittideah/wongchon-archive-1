# Spec: Artifact templates

- Intent: [`intent/0003-artifact-templates.md`](../intents/0003-artifact-templates.md)
- Drafted by: Claude

## Context and scope

The accepted intent asks for one checked template each for an intent, a spec, and
a plan. Today the sections are chosen by hand, and the checker from
[change 0002](./0002-workflow-conventions.md) looks only at file names.

This spec designs the templates, the check, and the rule for changing an approved
artifact. It answers the intent's six open questions. It follows the templates it
proposes, so it has no status line.

## Goals and non-goals

Goals, from the intent:

- G1. Each of the three artifacts has a template, defined in one place.
- G2. CI fails an artifact that does not follow its template. The message says how
  to fix it.
- G3. A bad example of each artifact is shown to fail.
- G4. Every artifact in this repository passes, and spec 0002 has only the design
  and its trade-offs.
- G5. The content can be in any language.
- G6. The 0004 skills and the later plugin can use the templates without a second
  copy of the rules.

Non-goals:

- Skills that write the artifacts. They are change 0004.
- Which changes can skip an artifact, and whether a spec needs an accepted intent
  first. Both depend on risk tiers and gates.
- Judging whether the content is good. The reviewer does that.

## Design

### One template file per artifact, read by the checker

Each template is a Markdown file with the title, the headings, and a short comment
under each heading that says what to write there. The three files live with the
[conventions](../../conventions/README.md).

The checker reads the headings from the template. It has no list of its own, so
the template, the check, and the skills cannot disagree. To change a template, you
edit one file.

### Sections

| Intent | Spec | Plan |
|---|---|---|
| Problem | Context and scope | Files that change |
| Proposed outcome | Goals and non-goals | Order of work |
| Out of scope | Design | Risks |
| Affected users and systems | Alternatives considered | Proof |
| Constraints | Cross-cutting concerns | |
| Open questions | | |

- **Intent:** the five sections of the Anthropic playbook, plus "Out of scope".
  People often disagree about what is left out without noticing, so the reviewer
  must always see it. "Proposed outcome" ends with the criteria for done, because
  the later artifacts build on them.
- **Spec:** the sections of a
  [Google design doc](https://www.industrialempathy.com/posts/design-docs-at-google/),
  which spec 0002 already uses. It has no "Open questions" section: a spec that
  still has open questions is not ready to approve.
- **Plan:** the four headings of the playbook, unchanged.

Above the first section, each template has lines for the author and for links to
the earlier artifacts. The checker does not check these lines.

### The line between a spec and a plan

Ask what happens if the detail changes:

- If a trade-off or something a user relies on changes, it belongs in the spec.
- If only the way the work is done changes, it belongs in the plan.

For example, "CI is the authority, and the hook gives early feedback" belongs in
spec 0002. The list of files and the hook's settings belong in plan 0002.

### What the checker requires

An artifact passes when:

1. its title starts with its kind, such as `# Intent: `,
2. its second-level headings are exactly those of its template, in the same order,
   and
3. every section has content. Comments copied from the template do not count.

An author who needs more structure uses third-level headings, which are free. When
a section does not apply, the author keeps it and writes "None" and the reason. The
reviewer then sees a decision, not a gap.

Headings are in English, and nothing else is matched against words. The check
therefore works for content in any language.

CI checks every artifact, not only the changed ones, as it does for file names
today. An agent can run the same check before it commits.

### Approval has no status line

The status line is removed. An artifact on `main` is approved, and an artifact in
an open PR is proposed. The file cannot say something that is no longer true.

The playbook gives the intent a status line, so this is a deliberate difference.
The playbook also records the product owner's decision as the merge, and this
design keeps only that record.

### Changing an approved artifact

Change the same file through a PR. Git keeps the history.

- **Plan:** update it in the same PR as the code that departs from it.
- **Intent or spec:** merge the change before the work that depends on it
  continues, because the reviewer approved the old decision.
- **After the last PR of the change merges:** a new need takes a new number. Only
  corrections that keep the decisions, such as a broken link, go in the old file.

An artifact records one change. It does not describe the current system. The
[conventions](../../conventions/README.md) hold the rules in force.

### Existing artifacts

All existing artifacts move to the templates in the same change that turns on the
check:

- Every artifact loses its status line.
- Intents 0001 and 0002 get an "Out of scope" section, written only from what is
  already decided. Intent 0003 has that text already, and it gets the heading.
- Spec 0002 loses its implementation details. A detail that is already in plan
  0002, the conventions, or the code is deleted. A detail that is nowhere else
  moves to plan 0002.

## Alternatives considered

| Decision | Alternative | Why not |
|---|---|---|
| The checker reads the template | Keep the headings in the checker, as it does for PR headings | The template and the checker would each have a list, and the 0004 skills could add a third. |
| Exactly the template's headings | Allow extra second-level headings | A plan could then have a "Design" section, which is the problem this change fixes. Third-level headings give enough freedom. |
| Keep an unused section and write "None" | Let the author leave it out | The reviewer and the checker cannot tell "does not apply" from "forgotten". |
| "Out of scope" is its own section | Put it under "Proposed outcome" | A tool can require a section, but not a paragraph. Intents 0001 and 0002 have no such list. |
| No status line | Write "Accepted" from the first draft | It is false while the PR is open. |
| No status line | Update the status at each step | Each update needs its own PR, and a forgotten one makes the file wrong again. |
| Change the approved file | Add a change log to the file | It repeats git and is easy to forget. |
| Change the approved file | Never change it, and write a new artifact | Every small correction would start a new loop. |
| An artifact records one change | Keep the spec up to date as a description of the system, as [agent-skills](https://github.com/addyosmani/agent-skills) does | Every later change would have to update every older spec, and nothing can check that. |
| The Google design doc for the spec | The agent-skills spec template | It has commands, project structure, and code style. Those belong in the plan or the conventions. |

## Cross-cutting concerns

### Reliability

- **A template change breaks every older artifact.** CI checks all of them, so the
  PR that changes a template must also update them. That is cheap with the few
  artifacts here. It is not cheap for an adopter with hundreds, who gets a new
  template in an update. This is part of open question 2 of the
  [foundation intent](../intents/0001-wongchon-foundation.md), and a release to
  adopters needs an answer to it.
- **The check proves the shape only.** A section with one useless sentence passes.
  The human review stays the gate for quality.

### Security

- The checker reads artifacts as text and never runs them. The workflow keeps its
  read-only access and uses no secrets.
- One PR can change a template and an artifact together, and so weaken the check.
  The reviewer sees the template in the diff. `CODEOWNERS` already covers the
  conventions folder.

### Ownership

- The owner of the conventions also owns the templates.
