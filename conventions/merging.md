# Merging

Every PR lands on `main` as one commit, through **Squash and merge**. Each commit
on `main` is then one reviewed change that can be reverted on its own.

## Steps

1. **While working:** commit as often as you like on the PR branch.
2. **Before review:** squash the branch into one commit. Push with
   `--force-with-lease`. A small change, and the work of a medium one, then needs the
   [review by an agent](./levels.md#the-review) before the PR opens.
3. **During review:** add each requested change as a `fixup!` commit, so the
   reviewer sees only what changed:

   ```bash
   git commit --fixup <sha>
   ```

   The `conventions` check fails while the PR has a `fixup!` commit. This is on
   purpose: the PR is not ready to merge. When a fixup changes what the PR does,
   and the PR needs the review by an agent, run that review again.
4. **After approval:** fold the fixups into the one commit, and push with
   `--force-with-lease`:

   ```bash
   GIT_SEQUENCE_EDITOR=: git rebase -i --autosquash origin/main
   ```

   Update the commit message and the PR body if the review changed what they
   describe.
5. **Merge:** a human clicks **Squash and merge** and keeps the default message.
   GitHub uses the one commit's message and adds `(#N)` to the subject.

## Checked by a tool

- The PR has exactly one commit, with no `fixup!` commits, when it merges.
- Squash merge is the only merge method.
- Nobody pushes to `main`.
- An agent force-pushes only with `--force-with-lease`, so it cannot overwrite
  work it has not seen.

## Rules for agents

- Never merge a PR and never approve your own. The merge is where a human accepts
  the change.
- Force-push only your own PR branch.
