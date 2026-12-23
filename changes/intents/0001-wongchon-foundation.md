# Intent: Wongchon foundation

- Author: vasapolrittideah (originator and product owner)
- Drafted by: Claude, from the originator's description

Wongchon (วงจร, "wong-chon") is Thai for a cycle: something that repeats in a
loop. It does not mean an electrical circuit.

## Problem

Teams now use AI coding agents for most of their development work, but each
project has to invent its own process for it. Most do not, so agents produce
"vibe code": each project, and often each session, works differently, quality
varies, and humans cannot review the output with confidence.

The guidance that exists describes what a professional AI-native process looks
like, but it leaves the concrete rules to each team. The
[Anthropic articles](../../references/README.md) define the stages and artifacts
but no commit format, PR template, branch scheme, or definition of done. A team
that wants a professional process must still design one before it can start.

## Proposed outcome

Wongchon is a ready-made AI-native SDLC. It defines the rules and practices for
every stage of development, so that every project that adopts it develops in the
same professional way.

- An adopter writes only their own project's requirements. Wongchon supplies the
  process.
- AI agents do most of the work at every stage. Humans review and approve at
  defined gates.
- Wongchon defines concrete conventions for each stage, such as commit messages,
  branch names, and pull requests.
- Wongchon enforces each rule with code or a check where a machine can check it,
  and uses prose only for judgment calls.

The first release covers five stages: plan, design, build, test, and deploy.

Wongchon is done for a first release when an adopter can:

1. set it up in a new or existing repository without designing any process,
2. take one requirement through every stage to a merged PR, and
3. see each machine-checkable rule fail when it is broken.

## Out of scope

- **The maintain stage.** It comes in a later release, because it needs production
  monitoring.

Open question 4 asks what else Wongchon deliberately does not do.

## Affected users and systems

- **Adopters:** a person or team that sets up Wongchon in their project and
  writes its requirements.
- **Reviewers:** the humans who approve work at each gate, such as a product
  owner or a code owner.
- **AI agents:** the coding agents that do the work under Wongchon's rules.
- **Wongchon maintainers:** the people who change Wongchon itself. Wongchon is
  built with its own process.
- **Systems:** git, GitHub, and Claude Code.

## Constraints

- **Delivery:** Wongchon ships as a Claude Code plugin.
- **Agent:** Wongchon supports Claude Code only.
- **Platform:** Wongchon supports GitHub only.
- **Process:** follow the SDLC in the Anthropic articles: the stages, the
  committed artifacts, the human gates, the risk tiers, and the Crawl, Walk, Run
  adoption path. See [`references/`](../../references/README.md).
- **Principles:** apply the 23 engineering principles summarized in
  [`references/pstack-principles.md`](../../references/pstack-principles.md). Never
  Block on the Human is excluded.
- **Enforcement:** prefer the codebase and static checks over prose, as in
  [`references/all-code-is-slop-talk.md`](../../references/all-code-is-slop-talk.md).
- **Human control:** a human approves and merges every change. An agent never
  pushes to `main` and never approves its own work.
- **Standards:** base conventions on existing standards where one exists, such as
  Conventional Commits.
- **Dogfooding:** Wongchon develops itself under its own rules, starting with the
  temporary [v0 conventions](https://github.com/vasapolrittideah/wongchon/blob/13cca1b/CONVENTIONS.md).

## Open questions

1. **Requirements input:** in what form does an adopter write requirements? Is
   that form the `intent.md` of the first stage?
2. **Updates:** how does an adopter get a newer version of Wongchon's rules, and
   how are rule changes that break an adopter's setup handled?
3. **Language:** what language are Wongchon's own docs in, and what languages can
   an adopter's artifacts use?
4. **Out of scope:** besides the maintain stage, what does Wongchon deliberately
   not do?
