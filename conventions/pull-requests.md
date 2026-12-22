# Pull requests

## Checked by a tool

- The title equals the subject of the PR's one [commit](./commits.md). The
  reviewer then approves the same subject that lands on `main`.
- The body has these headings, in this order. The
  [template](../.github/pull_request_template.md) has them.

  ```
  ## Why
  ## What changed
  ## Verification
  ```

- Each paragraph and list item is on one line. GitHub shows a line break in a PR
  body as a line break, so hard-wrapped text looks broken.
- The body has no agent session link. The commit already carries it.

## Your judgment

- `## Why` gives the reason for the change, not a list of files.
- `## Verification` shows what you ran or checked and its result. Say what you
  did not test.
- Keep a PR small enough to review in one sitting. When the scope grows, open a
  new PR on top of it.
