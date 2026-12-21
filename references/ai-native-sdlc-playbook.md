# The AI-native SDLC playbook (summary notes)

- Source: <https://claude.com/resources/articles/the-ai-native-sdlc-playbook>
- Authors: Louis Claxton (Applied AI, Anthropic). Published 2026-08-21.
- Retrieved: 2026-12-21.
- Coverage: these are paraphrased notes, not the article text. The first ~40% of
  the page (through the middle of Stage 3) was read verbatim. Stages 4 to 6 come
  from a summary of the remaining text, so check the original before you rely
  on exact wording there.

## Thesis

Code generation is no longer the bottleneck. Planning, review, testing, and
deploy still run at human speed, and controls written for human-authored code
stop keeping up. The fix is to rebuild the process around agents and keep humans
at the gates.

The process becomes a loop, not a line. Each stage ends by committing an artifact
to version control, and the next stage reads that artifact. An accepted artifact
triggers the next stage:

- An accepted `intent.md` triggers design.
- An approved `spec.md` triggers plan mode.
- A merged PR triggers the pipeline.
- A breached production control band writes the next `intent.md`.

Git history is the audit trail: who asked for what, what the agent produced, and
who approved it. Adoption starts with manual prompting at each step. The end
state is a loop where each accepted artifact fires the next gate.

## Stages

| Stage | Artifact | Agent does | Human does |
|---|---|---|---|
| 1. Plan | `intent.md` | Asks analyst questions, drafts from an org template | Originator corrects; product owner accepts or closes |
| 2. Design | `spec.md` | Writes the spec under policy skills, flags concerns | Product owner reviews; go/no-go by a teammate (tech lead for higher risk) |
| 3. Build | `plan.md`, diff, tests | Plan mode, then auto mode | Engineer interrogates and approves the plan |
| 4. Test | Command output, logs | Checks its own work; optional verifier subagent in a fresh context | Reviews evidence |
| 5. Deploy | PR, review findings | Reviews PRs against `REVIEW.md`; fixes review comments | Code owner approves; release manager authorizes production |
| 6. Maintain | Incident record, new `intent.md` | Diagnoses breached control bands | Decides to fix, schedule, or dismiss |

Each play in the article has the same layout: what changes, prerequisites,
infrastructure, how to execute, governance, and leading and lagging metrics.

### 1. Plan: `intent.md`

- Intent comes from an idea, a ticket, or an alert.
- Template sections: Problem, Proposed outcome, Affected users and systems,
  Constraints, Open questions. Plus author and status lines.
- Home: an `intent/` folder in the product repo. Use a dedicated intent repo only
  when intent spans many repos.
- Governance: the product owner's accept or reject is recorded as the merge or
  the closing review.
- Metrics: time from first conversation to committed `intent.md` (leading);
  share of intents accepted into design, and edits to `intent.md` after the first
  `spec.md` commit (lagging).

### 2. Design: `spec.md`

- The agent turns an accepted `intent.md` into a requirements and design spec,
  constrained by org skills for brand, security, compliance, and UX. It names
  areas of concern, especially where policies contradict.
- Run by hand first, then codify as a slash command, then as a non-interactive
  job that opens `spec.md` as a PR when an intent merges.
- The prompt and the skill versions in force are logged in version control.
- Metrics: time from `intent.md` commit to `spec.md` commit; `spec.md` commits
  dated after the first `plan.md` commit for the same change.

### 3. Build

- **Plan mode first.** The agent reads the code without editing and produces a
  plan: files that change, order of work, tests that prove it. The engineer asks
  "what could this break", "which step is most risky", "what options did you not
  take". Iterate until someone who never saw the conversation could implement
  from the plan alone. Commit it as `plan.md` with headings Files that change,
  Order of work, Risks, Proof. When the implementation departs from the plan,
  update `plan.md` in the same commit. A hook can enforce this.
- **Auto mode** after the plan is approved. Prerequisites: a tuned `CLAUDE.md`,
  policy skills, hooks that block unsafe actions, and a runnable test suite.
  Best for a tight spec, small blast radius, and well-tested code.
- **Source of truth.** Name one system of record per artifact. Options: the repo,
  the legacy system (read at session start, written back via MCP), or at minimum
  linkage: artifacts cite the record ID and records hold the commit SHA.
- **`CLAUDE.md`.** Start with `/init`, then cut to what a new joiner needs on day
  one: commands, conventions, architecture, things the agent gets wrong. Keep it
  under a page, in git at the repo root, reviewed like code. When the agent makes
  the same mistake twice, the correction goes into `CLAUDE.md`.
- **Skills** hold institutional knowledge that must be applied consistently. Write
  each from the policy owner's source; the policy owner signs off changes. A
  skill is advisory, so pair a must-hold policy with a hook or a PR-level check.
- **Hooks** are build-time guardrails: block edits to protected paths, run the
  formatter and linter after edits, keep credentials out of the diff. Keep them
  fast and file-scoped. Full test suites run at commit or PR time.
- **Parallel sessions.** One git worktree per session. Start with 2 or 3 and add
  more only while review keeps up. Tasks that share files run serially.
  Subagents live in `.claude/agents/*.md` (for example a verifier with only
  `Bash` and `Read`).

### 4. Test

- Every session checks its own work before a human sees it.
- Wrap verification in one command that exits non-zero on failure, and list it
  in `CLAUDE.md` with an example of healthy output.
- Bug fixes: commit a failing test first, confirm it fails for the expected
  reason, then fix the code without editing the test. A hook can block test-file
  edits during fix tasks.
- Verification is part of "done", and the agent shows the output.
- Continuous evals: 20 to 50 real accepted tasks, each a prompt plus checks. Run
  them on a schedule and on any change to `CLAUDE.md`, skills, or hooks. Each
  production incident adds an eval.

### 5. Deploy

- AI review uses `REVIEW.md` with three passes: Bugs, Security, Compliance
  (against `spec.md`, `plan.md`, and design principles). It separates Important
  findings from nits, caps nits at five, and skips generated files.
- Findings never approve or block a PR alone. Branch protection still requires a
  code owner. The agent that wrote the code cannot approve it.
- Hooks act as approval gates: allow, ask, or block. Team hooks go in
  `.claude/settings.json`; non-negotiable ones go in managed settings. A Bash
  hook does not cover MCP deploy tools.
- CI/CD: start with read-only judgment jobs, then write steps that arrive as PRs.
  The agent never pushes to main and holds no standing production credentials.
  Dev runs free, staging is in between, and production needs a release manager.
- Monthly tuning by the tech lead: rate findings, cap nits, and move
  twice-flagged mistakes into `CLAUDE.md`.

### 6. Maintain

- Triggers (control-band breach, ticket, chat message, schedule) start the agent
  without a person. Findings are written as a Stage 1 `intent.md`, so the work
  re-enters the loop.
- Detection stays deterministic: rolling mean and standard deviation, versioned
  and unit tested. Tiers: 1σ logs only, 2σ diagnoses read-only, 3σ proposes a PR
  or runs a pre-approved runbook.
- Recurring security scans, weekly by default for active services.

## Roles

Originator, product owner, engineer, tech lead, code owner, policy owner, release
manager, platform team.

## Gaps relevant to Wongchon

The article fixes the loop and the artifacts, but it does not define:

- a commit message format,
- a PR title or body template,
- a branch naming scheme,
- full templates for `intent.md`, `spec.md`, and `plan.md`,
- the contents of `REVIEW.md` beyond its three passes,
- a definition of done.
