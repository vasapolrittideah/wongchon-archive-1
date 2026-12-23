# Intent: Workflow conventions

- Author: vasapolrittideah (originator and product owner)
- Drafted by: Claude, from the decisions made while bootstrapping
- Parent: [`0001-wongchon-foundation.md`](./0001-wongchon-foundation.md)

## Problem

Wongchon develops itself under the temporary
[v0 conventions](https://github.com/vasapolrittideah/wongchon/blob/13cca1b/CONVENTIONS.md). v0 was written by hand to get started, and
it has four problems:

- **Nothing enforces it.** Every rule is prose. An agent follows a rule only if
  it reads the rule and chooses to. That is the least trusted layer in
  [the talk notes](../../references/all-code-is-slop-talk.md).
- **It does not scale.** It is one file that every agent must read whole, and it
  will grow with every new rule.
- **One rule cannot hold.** After a squash merge, git no longer reads
  `Claude-Session:` as a trailer. See the open questions in
  [`ROADMAP.md`](https://github.com/vasapolrittideah/wongchon/blob/13cca1b/ROADMAP.md).
- **It has gaps found in use.** For example, it does not say that a PR title and
  its commit subject must match.

## Proposed outcome

Real conventions replace v0 and cover the same topics: commit messages, branch
names, pull requests, artifact folders and names, and merging.

- Each rule that a machine can check is enforced by a tool, such as a git hook,
  a Claude Code hook, a CI check, or a GitHub setting. A broken rule fails with a
  message that says how to fix it.
- Each rule that needs judgment stays as prose, kept short.
- An agent loads only the conventions its current task needs.
- Wongchon uses these conventions on itself, and they are the conventions it
  later ships to adopters.

Done when:

1. every v0 rule is either enforced by a named tool or kept as prose with a
   reason,
2. each enforced rule is shown to fail on a real violation, such as a past
   mistake in this repository,
3. `CONVENTIONS.md` is replaced in the same PR, and
4. the next PR after the merge follows the new conventions.

## Out of scope

- **Templates for the intent, the spec, and the plan.** This change covers only the
  topics that v0 covers.
- **The plugin package.** Adopters receive these conventions in a later release.

## Affected users and systems

- **AI agents:** follow the conventions on every change.
- **Reviewers:** rely on the checks, so review can focus on judgment.
- **Wongchon maintainers:** own the conventions and approve changes to them.
- **Adopters:** receive these conventions in a later release.
- **Systems:** git, GitHub (settings, branch protection, Actions), and Claude
  Code (hooks, skills, settings).

## Constraints

- Everything in [the foundation intent](./0001-wongchon-foundation.md) applies:
  Claude Code only, GitHub only, and the Anthropic process.
- Base each convention on an existing standard where one exists, such as
  Conventional Commits.
- Keep squash merge as the only merge method, with one commit per PR.
- Keep any always-loaded agent instructions, such as `CLAUDE.md`, under one
  page.
- Do not rewrite history on `main`. Commits made under v0 stay as they are.

## Open questions

The design stage must answer:

1. How to split the conventions into files, and where each file lives.
2. Which tool enforces each rule, and which rules stay as prose.
3. How to record the agent session after a squash merge.
4. Which files are templates, such as a PR template.
5. Who owns each convention and approves changes to it.
6. Which parts of these conventions belong in this repository only, and which
   ship to adopters in the plugin.
