# Wongchon

Wongchon is a layer that makes AI agents the main actor in the software
development lifecycle, with people reviewing and approving. It is built with its
own process. [`ROADMAP.md`](./ROADMAP.md) has the current phase.

## Conventions

Read the file for your task before you start it:

| Before you | Read |
|---|---|
| Change anything in this repository | [`conventions/levels.md`](./conventions/levels.md), to choose the level, and [`conventions/asking.md`](./conventions/asking.md), for what to ask and to confirm first |
| Write or change any text in this repository | [`GLOSSARY.md`](./GLOSSARY.md), for the words |
| Write a commit message | [`conventions/commits.md`](./conventions/commits.md) |
| Create a branch | [`conventions/branches.md`](./conventions/branches.md) |
| Open or edit a PR | [`conventions/pull-requests.md`](./conventions/pull-requests.md) |
| Open an issue, or set a label | [`conventions/labels.md`](./conventions/labels.md) |
| Add or change an intent, spec, or plan | [`conventions/artifacts.md`](./conventions/artifacts.md) |
| Put work off, or change the backlog | [`conventions/backlog.md`](./conventions/backlog.md) |
| Prepare a PR for review or merge | [`conventions/merging.md`](./conventions/merging.md) |

A hook checks your git commands, and CI checks every PR. When a check fails, its
message says how to fix the problem. Fix the cause. Do not work around the check.

A person merges every PR. Never merge one, and never push to `main`.

## Commands

```bash
python3 -m unittest discover tests
```

```bash
python3 scripts/check_conventions.py --help
```
