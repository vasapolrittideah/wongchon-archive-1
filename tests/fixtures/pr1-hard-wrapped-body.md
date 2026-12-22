## Why

Wongchon is built with its own process, so it needs sources to build from and
conventions to work under before it can define either. This PR bootstraps both
(phase 0 of the roadmap).

## What changed

- `references/`: paraphrased summaries of the sources Wongchon is built from.
  - `ai-native-sdlc-playbook.md` and `path-to-ai-native-sdlc.md`: the Anthropic
    articles. Wongchon follows their process.
  - `pstack-principles.md`: 23 of the 24 pstack principles by Lauren Tan. Never
    Block on the Human is excluded because it conflicts with the human gates.
  - `all-code-is-slop-talk.md`: Lauren Tan's talk on enforcing rules with code
    and checks before prose.
  - `README.md`: index and the decision on what each source contributes.
- `ROADMAP.md`: the bootstrap phases, the rules for the bootstrap, and open
  questions for phase 2.
- `CONVENTIONS.md`: temporary v0 conventions based on Conventional Commits.

An early commit vendored a pstack snapshot (MIT) and a later commit removed it.
Squash merging keeps it out of `main` history.

## Verification

- Read every file in the final diff. No source code or copied article text
  remains under `references/`.
- All 7 commits follow the v0 commit format.
- No tool enforces v0 yet. That is planned for phase 2.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01C2UQ6Yr5TL43AT68aWJneH
