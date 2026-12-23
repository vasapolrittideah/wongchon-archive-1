# Commit messages

Follow [Conventional Commits 1.0](https://www.conventionalcommits.org/en/v1.0.0/).

```
type(scope): subject

Body: why the change is needed and what it does.

Trailers
```

## Checked by a tool

- `type` is one of `feat`, `fix`, `docs`, `refactor`, `test`, `build`, `ci`, or
  `chore`.
- `subject` starts in lower case and has no period at the end.
- The whole first line is at most 72 characters, so git and GitHub show all of
  it.
- Body lines are at most 72 characters, because `git log` does not wrap them.
  Trailers and lines with a URL can be longer.

## Your judgment

- Write `subject` in the imperative mood: "add the checker", not "added the
  checker".
- `scope` is the part of the repository that changes, such as `references` or
  `roadmap`. Leave it out only when the change has no single part.
- The body says why the change is needed. The diff already shows what changed.
- An agent ends the body with its trailers, such as `Co-Authored-By:` and
  `Claude-Session:`. After a squash merge, git no longer reads `Claude-Session:`
  as a trailer, because GitHub adds its own last paragraph. The link stays in the
  message, and `git log --grep` finds it.
