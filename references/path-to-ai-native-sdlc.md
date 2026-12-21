# The path to an AI-native SDLC: where and how to start (summary notes)

- Source: <https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start>
- Authors: Louis Claxton, Reshmi Krishna, Bernard Park (Anthropic). Published
  2026-12-17.
- Retrieved: 2026-12-21. Read in full. These are paraphrased notes, not the
  article text.

## Thesis

Speeding up one stage is not enough. When coding speeds up, work backs up at
review and release. Do not change everything at once. Find the stage where work
waits longest, fix it with one team, then move to the next. This article is the
companion to [the playbook](./ai-native-sdlc-playbook.md).

## Prerequisites

A team is ready when it has:

1. Weekly use of the agent on real work, with near-zero setup.
2. Agent access to the codebase and the ticket system: a corrected repo map, a
   short shared `CLAUDE.md`, and tracked sessions for future evals.
3. Session telemetry in the existing monitoring system (usage, cost, tool
   failures).
4. Limited agent reach before more autonomy: a sandbox for writes and network.
5. Build and tests runnable with one command; repeated manual checks turned into
   a verification skill; at least one internal system reachable through a tool.
6. A directly responsible individual (DRI) and a senior sponsor.

## Step 1: Agree on targets

- One speed metric and one quality metric. Example: median days from ticket to
  deploy from 20 to 15 in 30 days, with no rise in regression rate (reverted PRs
  divided by merged PRs).
- Three risk tiers, sorted from recent real changes by a senior engineer and the
  control owner:

  | Tier | Examples | Human reviews |
  |---|---|---|
  | Exploration | Prototypes, throwaway scripts | The output |
  | Routine | Small, well-tested changes | Test results and findings |
  | Critical | Payments, auth | Every step, spec to release |

- Fewer human approvals is the goal, but stronger safeguards and AI review come
  first. Reducing approvals does not mean accepting more risk.
- Build a small eval set from past incidents, reverts, fix-forwards, and bugs
  review missed. Keep it small.
- Owners: an executive sponsor, a product owner for intent, a tech lead for
  review policy, a security lead from day one, and a platform engineer with a
  release manager for approval gates.

## Step 2: Find the bottleneck

Measure the last 1 to 3 months of idea-to-production time:

| Segment | From → to |
|---|---|
| Plan | Request created → requirements approved |
| Design | Requirements approved → spec approved |
| Build and test | Ready to build → PR ready for review |
| Deploy: CI | CI triggered → final result |
| Deploy: review | PR ready → approvals complete |
| Deploy: release | PR merged → live |
| Maintain | Problem detected → fix live |

Maturity levels for each stage:

- **Crawl:** people prompt each step.
- **Walk:** people approve.
- **Run:** people set limits and policies.

Examples at the Walk level: the agent drafts `intent.md` through a governed
skill; writes `spec.md` from an accepted intent; builds in auto mode with shared
skills, hooks, and a maintained `CLAUDE.md`; must pass build, tests, and lint
before "done"; reviews every PR against `REVIEW.md`; and a hook blocks deploy
commands until a release manager approves.

## Step 3: Fix the bottleneck

- Apply the fix to one real change and ship it to production.
- Workshop scope: one core feature on an existing repo, a pod of 4 to 6 people,
  at least 10 acceptance cases with expected results, policies in the repo with
  named owners.
- Prompt each step by hand, then automate what works. Write a policy as a skill
  before you enforce it. Use a hook for each rule that has no exceptions.
- Three modes before automating: by hand, then shadow (the agent comments but
  does not act), then automated (pause if reverts rise).
- After 30 days, compare against the baseline:

  | | Revert rate flat | Revert rate up |
  |---|---|---|
  | Faster | Roll out to more teams | Add tests for missed bugs |
  | Slower | Recheck the bottleneck | Go back to shadow mode |

- Share one standard across teams: the same intent format, review policy, and
  approval gates. Teams work freely inside those limits. Shared plugins and
  settings have named owners.
- Once one bottleneck is fixed, another appears. Test and CI is often next.

## Codebase readiness

- Agents need context and deterministic checks.
- If the test command takes longer than about two minutes, find a faster subset
  for the area under change.
- Do not start on the most fragile legacy system.
- In a monorepo, start with one package and give each area its own test and lint
  commands.
- For multi-team changes, one person owns the spec and each team writes a
  sub-spec that links to it.
