# All Code Is Slop (Except Mine) (summary notes)

- Talk by Lauren Tan (poteto), AI Engineer Code Summit, about 17 minutes.
- Video: <https://www.youtube.com/watch?v=O_zcc6Xl12g> (not watched for these
  notes).
- Retrieved: 2026-12-21. These are paraphrased notes, not the talk text.
- Sources used:
  - An auto-generated transcript,
    <https://sozai.app/transcript/all-code-is-slop-lauren-tan-spacexsi/>. It is
    complete from start to end but has speech-to-text errors. It does not show
    the slides.
  - Write-ups by Web Reactiva,
    <https://www.webreactiva.com/blog/all-code-is-slop-poteto>, and AI Engineer
    Guide,
    <https://aiengineerguide.com/til/all-code-is-slop-except-mine-by-lauren-tan/>.
    Both are secondary sources.
- Figures below are as the speaker stated them. They were not checked against the
  video.

## Thesis

The engineer's job is to keep or raise code quality while greatly increasing
output. That takes trust in agents. Trust here does not mean blind trust. It
means investing in the agent's environment so the agent does the right thing by
default.

The codebase is one of the agent's largest inputs. An agent copies whatever it
finds there as "the established pattern", including workarounds, deprecated
code, and tech debt. The speaker compares the codebase to a garden: weeds spread
before you notice, so keep it as clean as you can.

## The pyramid of controls

Spend effort in this order. The first two layers are deterministic. Each layer
lower in the list is less reliable or more expensive.

| Order | Layer | Examples | Notes |
|---|---|---|---|
| 1 | Codebase | API design, architecture, module boundaries, refactoring | Removes a class of mistakes outright |
| 2 | Static analysis | Lint rules, types, compilers, tests, CI | Constrains the agent through code |
| 3 | Verification | Runtime checks, formal models (TLA+, Lean), property-based UI tests | Finds bugs and checks that the agent understood the intent |
| 4 | Prose | Skills, `AGENTS.md`, rules, comments | Only for what needs judgment and cannot be enforced |
| 5 | Human review | Reviewing verification artifacts | The most expensive layer |

## The core rule

When you correct an agent, do not add another line to the rules or to
`AGENTS.md`. Turn the correction into a deterministic check, or remove the
problem through better API design or architecture. Code is reproducible, and a
failing check in CI does not depend on the agent reading and following a rule.

Over time there is less left to review. Eventually agents can merge most of
their own PRs.

Practical steps:

1. Log every correction.
2. For each one, ask whether it can become a lint rule, a type, a test, or an API
   change.
3. Write a lint error that says what to do instead, not only what is wrong. A
   good lint message reaches the agent exactly when it needs it.
4. Put the rule in prose only if it cannot be enforced.
5. Add the check first to block new occurrences, then clean up the old ones,
   because agents keep copying them.

## Examples from the speaker's teams

- **Ban APIs that need nuance.** "Anything that requires nuance to use well often
  leads to slop." Her team bans React `useEffect` in product code and allows it
  only inside their own framework's APIs. That removed the problem from code
  review.
- **Encode boundaries in the directory structure.** Agents imported main-process
  code into the renderer of an Electron app, which caused long tasks and UI
  stutter. The fix was separate top-level `main` and `renderer` directories, with
  cross-imports blocked by a dependency-graph analyzer and lint rules.
- **Fix the architecture, not the symptom.** Agents used `setTimeout`,
  `requestAnimationFrame`, and `requestIdleCallback` to patch a mismatch between
  an imperative host and declarative React. The timers spread, and comments that
  justified them made the pattern spread faster.
- **Ban almost all comments.** Comments go stale, humans do not read them, nothing
  enforces them, and they give agents an escape hatch to justify not doing the
  right thing. Her team went from 65,824 comments to 1,227. Lint rules with useful
  error messages replaced them.

## Anti-patterns

- Agents use markdown (docs, comments, rules, skills) to write down why they did
  not do the right thing.
- Agents over-correct: one small correction becomes a rule that can never be
  broken.
- Leaving deprecated code and workarounds in place, where the next agent copies
  them.
- Automating a loop you do not trust: "if your inner coding loop produces slop,
  then automating that loop just produces more slop."

## Verification

- **Runtime.** Give the agent a way to run the app and the same debugging tools a
  human uses, such as the Chrome DevTools Protocol.
- **Feature map.** A list of user-visible features that gives agents a shared
  vocabulary, so they do not guess what "the thing in the left sidebar" means.
- **Project CLIs inside skills.** Agents reuse the same driver every time. This
  saves tokens and makes the driver testable.
- **Formal verification.** TLA+ model checking for major user flows, such as
  notifications across devices. Lean proofs for algorithms, such as a
  virtualization library checked for flicker. It found several bugs, but it is
  not a silver bullet.
- **Property-based UI testing.** State properties that must always hold, and let
  a tool search for an action sequence that breaks them.
- **Cost.** Most of the speaker's tokens now go to verification, not to writing
  code. The techniques are old, but agents make the expensive ones affordable.

## Human review

Review has shrunk to looking at verification artifacts: videos, screenshots,
diagrams, and formal-verification output. Most product code no longer needs deep
human review.

## Reported results

- About 11,000 PRs to production from her team in one month, about 3,000 of them
  her own.
- About one stable release per day.
- 227 people with at least one PR in October, many of them occasional
  contributors.
- Revert rate steady at about 0.5%.

## Order of work

1. When you correct an agent, improve the codebase first: add a lint rule, then
   clean up the old pattern.
2. Make verification strong. It is a prerequisite for automation.
3. Build the outer loop (orchestration, fuzzing each release, auto-merge) only
   after those foundations hold.

## Relevance to Wongchon

- Wongchon adopts pstack's principles as prose, the least trusted layer. Where a
  principle or rule can be checked by a machine, Wongchon should enforce it with
  a hook, lint, or CI check, and keep prose only for judgment calls.
- This matches the Anthropic articles: write a policy as a skill first, then use
  a hook for each rule that has no exceptions.
- pstack's [`/correct`](https://github.com/cursor/plugins/tree/main/pstack/skills/correct)
  and [`/no-prose`](https://github.com/cursor/plugins/tree/main/pstack/skills/no-prose)
  skills implement this rule. Wongchon has not adopted them.
