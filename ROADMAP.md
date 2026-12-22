# Roadmap

Wongchon is built with Wongchon. Its own conventions are one of the things it
defines, so it started from a small hand-written set, v0, and replaced that set
through its own process.

## Phases

| Phase | Goal | Status |
|---|---|---|
| 0. Bootstrap | Write temporary v0 conventions. | Done |
| 1. Intent | Write Wongchon's own intent, [`intent/0001-wongchon-foundation.md`](./intent/0001-wongchon-foundation.md), under v0. | Done |
| 2. Conventions | Replace v0 with the real [conventions](./conventions/README.md) through the loop, from [`intent/0002-workflow-conventions.md`](./intent/0002-workflow-conventions.md). | Done |
| 3. Later | Set by the accepted [foundation intent](./intent/0001-wongchon-foundation.md). | Open |

Commits made under v0 stay as they are. Do not rewrite history.

## Open questions

### Where the line is between a spec and a plan

[`spec/0002-workflow-conventions.md`](./spec/0002-workflow-conventions.md) has
details that belong in a plan, such as the file list, the subcommands, and the
hook settings. When the artifact templates are defined, set the line: a spec has
the design and its trade-offs, and a plan has the files, the order of work, and
the proof. Then trim spec 0002 to match.
