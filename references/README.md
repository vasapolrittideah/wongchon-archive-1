# References

Wongchon is built from the sources summarized in this folder. Each file is a
paraphrased summary with a link to its source. No source text or code is copied
here.

| File | Source | What Wongchon takes |
|---|---|---|
| [`ai-native-sdlc-playbook.md`](./ai-native-sdlc-playbook.md) | The AI-native SDLC playbook (Anthropic) | The process |
| [`path-to-ai-native-sdlc.md`](./path-to-ai-native-sdlc.md) | The path to an AI-native SDLC (Anthropic) | The process and its adoption path |
| [`pstack-principles.md`](./pstack-principles.md) | pstack by Lauren Tan (poteto) | 23 engineering principles |
| [`all-code-is-slop-talk.md`](./all-code-is-slop-talk.md) | "All Code Is Slop (Except Mine)", talk by Lauren Tan | How to enforce rules: code and checks first, prose last |
| [`agent-skills.md`](./agent-skills.md) | agent-skills by Addy Osmani | How a skill gets good questions, tests its draft, and is tested itself |
| [`when-agents-ask.md`](./when-agents-ask.md) | Thirteen pages and papers by Anthropic, OpenAI, and researchers | When an agent asks, stops, and waits for a yes |

## Decision: what Wongchon takes from each source

- **Process: the Anthropic articles.** Wongchon follows their SDLC loop as
  written: the stages, the committed artifacts (`intent.md`, `spec.md`,
  `plan.md`, the PR, the incident record), the human gates, the risk tiers, and
  the Crawl, Walk, Run adoption path.
- **Principles: pstack.** Wongchon adopts only the engineering principles that
  Lauren Tan uses. It does not adopt pstack's playbooks, router, skills, or
  workflow conventions.
- **Excluded principle: Never Block on the Human.** It lets the agent proceed on
  reversible work without asking, which conflicts with the human gates in the
  Anthropic process.

- **Skill practice: agent-skills.** Wongchon adopts ideas for the skills that write
  an intent, a spec, and a plan. It copies no skill and does not adopt the
  lifecycle that the collection defines.

Where the sources conflict on process, the Anthropic articles win.

## Gaps Wongchon must fill

The Anthropic articles fix the loop and the artifacts, but they do not define:

- a commit message format,
- a PR title or body template,
- a branch naming scheme,
- full templates for `intent.md`, `spec.md`, and `plan.md`,
- the contents of `REVIEW.md` beyond its three passes,
- a definition of done.
