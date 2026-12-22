# Branch names

```
type/short-description
```

CI checks both parts:

- `type` uses the same values as [commit messages](./commits.md), so the branch
  says what kind of change it holds.
- `short-description` is kebab case, for example `docs/wongchon-intent`.

**Exception:** when the agent's environment assigns a branch name, use that
name. Claude Code cloud sessions assign `claude/...` names, and the checker
accepts them.
