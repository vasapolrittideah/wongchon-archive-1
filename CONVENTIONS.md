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

Name each artifact `NNNN-slug.md`:

- `NNNN` is a four-digit number, one higher than the highest number in use in
  any of the three folders. The first is `0001`.
- `slug` names the change in kebab case, for example `wongchon-foundation`.
- The intent, spec, and plan for one change share the same number and slug, for
  example `intent/0001-wongchon-foundation.md` and
  `spec/0001-wongchon-foundation.md`.

## Merging

Every PR lands on `main` as one commit, through **Squash and merge**. Keep each
PR small. When the scope grows, open a new PR on top of it instead of growing
the first one.

Steps:

1. **While working:** commit as often as you like on the PR branch.
2. **Before review:** squash the branch into one commit with a v0 commit
   message, including its trailers. Push with `--force-with-lease`.
3. **During review:** add each requested change as a `fixup!` commit
   (`git commit --fixup <sha>`), so the reviewer sees only what changed.
4. **After approval:** fold the fixups into the one commit with
   `git rebase --autosquash`, and push with `--force-with-lease`. If this
   dismisses the approval, the reviewer approves again.
5. **Merge:** a human clicks **Squash and merge** and keeps the default message.
   GitHub uses the one commit's message and adds `(#N)` to the title.

Rules:

- A human approves and merges every PR.
- An agent never pushes to `main` and never approves its own PR.
- An agent force-pushes only its own PR branch, and only with
  `--force-with-lease`.
- The squash commit keeps the trailer lines, such as `Claude-Session:` and
  `Co-Authored-By:`, as its last paragraph.
