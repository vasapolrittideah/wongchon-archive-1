# Conventions

> **Temporary: v0.** These rules bootstrap Wongchon until phase 2 of the
> [roadmap](./ROADMAP.md) defines the real conventions and replaces this file.

v0 is based on existing standards only. Nothing here is invented for Wongchon.

## Commit messages

Follow [Conventional Commits 1.0](https://www.conventionalcommits.org/en/v1.0.0/).

```
type(scope): subject

Body: why the change is needed and what it does.
```

- `type` is one of `feat`, `fix`, `docs`, `refactor`, `test`, `build`, `ci`,
  or `chore`.
- `scope` is the area changed, such as `references` or `roadmap`. Leave it out
  only when the change has no single area.
- `subject` is in the imperative mood and lower case, with no period.
- The body explains why. Wrap it at 72 characters.

## Branch names

```
type/short-description
```

- `type` uses the same values as commit messages.
- `short-description` is kebab case, for example `docs/wongchon-intent`.

**Exception:** when the agent's environment assigns a branch name, use that
name. For example, a Claude Code cloud session can require a `claude/...`
branch.

## Pull requests

- The title uses the commit message format.
- The body has these headings, in this order:

  ```
  ## Why
  ## What changed
  ## Verification
  ```

- `## Verification` shows what was run or checked and its result.
- Do not hard-wrap lines in the PR body. Write each paragraph and list item on one line. GitHub wraps them for display.
- Do not put an agent session link in the PR body. Each commit carries it as a trailer, such as `Claude-Session:`.

## Artifacts

Put each stage's artifact in a folder at the repository root:

| Stage | Folder |
|---|---|
| Plan | `intent/` |
| Design | `spec/` |
| Build | `plan/` |

## Merging

- A human approves every PR before it merges.
- When you squash merge, keep the commits' trailer lines, such as
  `Claude-Session:` and `Co-Authored-By:`, in the squash commit message.
- An agent never pushes to `main` and never approves its own PR.
