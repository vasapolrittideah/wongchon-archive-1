# Roadmap

Wongchon is built with Wongchon. Its own conventions are one of the things it
defines, so it starts from a small hand-written set, v0, and replaces that set
through its own process.

## Phases

| Phase | Goal | Status |
|---|---|---|
| 0. Bootstrap | Write the temporary v0 conventions in `CONVENTIONS.md`. | Done |
| 1. Intent | Write Wongchon's own intent, [`intent/0001-wongchon-foundation.md`](./intent/0001-wongchon-foundation.md), under v0. | Done |
| 2. Conventions | Define the real conventions through the loop (intent, spec, plan, PR), starting with [`intent/0002-workflow-conventions.md`](./intent/0002-workflow-conventions.md). Merging them replaces v0. | In progress |
| 3. Later | Set by the accepted [foundation intent](./intent/0001-wongchon-foundation.md). | Open |

The v0 conventions are in [`CONVENTIONS.md`](./CONVENTIONS.md).

Rules for the bootstrap:

- v0 applies to every change until phase 2 merges.
- When phase 2 merges, replace `CONVENTIONS.md` with the real conventions in
  the same PR.
- Keep commits made under v0 as they are. Do not rewrite history.
- Change v0 only to unblock work, and say why in the commit body.

## Open questions

### Phase 2: how to structure the real conventions

The real conventions will be large, so one `CONVENTIONS.md` will not scale. The
phase 2 spec must decide:

- How to split them, for example one file per topic such as
  `conventions/commits.md`.
- Which rules a tool enforces (a commitlint config, a git hook, CI) and which
  stay as prose. Per [the talk notes](./references/all-code-is-slop-talk.md),
  enforce every rule a machine can check, and keep prose for judgment calls.
- Which files are templates, such as `.github/pull_request_template.md`.
- How agents load a convention only when they need it, for example a skill per
  task, while `CLAUDE.md` stays under one page.
- Who owns each convention and approves changes to it.

### Phase 2: commit trailers after a squash merge

A GitHub squash merge makes the merger the commit author and appends
`Co-authored-by:` as its own last paragraph. Git reads trailers only from the
last paragraph, so `Claude-Session:` is no longer parsed as a trailer. Commits
`477b1d1` (#1) and `c03670a` (#2) show this. The link is still in the message
text, so `git log --grep` finds it.

The last rule under Merging in `CONVENTIONS.md` cannot hold with the default
squash message. The phase 2 spec must decide how to record the agent session,
for example:

- Accept the link as plain text in the body.
- Have the merger edit the squash message so all trailers form one paragraph.
- Record the session somewhere other than a trailer.
