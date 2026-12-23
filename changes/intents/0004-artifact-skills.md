# Intent: Artifact skills

- Author: vasapolrittideah (originator and product owner)
- Drafted by: Claude, from the originator's decisions and the work on changes 0002
  and 0003
- Parent: [`0001-wongchon-foundation.md`](./0001-wongchon-foundation.md)

## Problem

Wongchon has a [template](../../conventions/artifacts.md) for the intent, the spec,
and the plan, and a check for their shape. Nothing tells the agent how to get from
a request to a good draft:

- **The steps live in one conversation.** Changes 0002 and 0003 went through the
  three stages by hand. Another session does not know which questions to ask, what
  to read first, or where to stop, so the result depends on the session.
- **The questions are not planned.** In change 0003 the agent first sent three
  questions at once. It also asked before opening each artifact's PR, and the
  answer was always yes.
- **The check proves the shape only.** A draft with useless sentences, a hidden
  assumption, or a goal that nobody can check still passes. The reviewer is the
  first to notice.
- **An adopter has no way to start.** [Change 0003](./0003-artifact-templates.md)
  decided that an adopter describes a need in their own words and the agent drafts
  the intent. No tool does that yet.

## Proposed outcome

Wongchon has one skill each for writing an intent, a spec, and a plan. A person
starts a skill with a request or an approved artifact, answers only the questions
that need them, and gets a PR to review.

- **The skill asks only what a person must decide.** It reads the repository first.
  Then it asks one question at a time, each with the answer it expects and why.
- **The skill opens the PR and stops.** Starting the skill is the request to draft,
  check, push, and open the PR. The skill never merges, and it never starts the
  next stage by itself.
- **The draft is tested before a person sees it.** Someone who never saw the
  conversation must be able to use the artifact, as the
  [playbook](../../references/ai-native-sdlc-playbook.md) asks for a plan. The skill
  checks this before it opens the PR.
- **The skills follow proven practice.** They adapt ideas from
  [agent-skills](https://github.com/addyosmani/agent-skills) by Addy Osmani, such
  as stating assumptions first, answering the excuses an agent uses to skip a step,
  and ending with evidence. Where it conflicts with the Anthropic playbook, the
  playbook wins.

Done when:

1. each of the three skills produces an artifact that passes the check, in a new
   session that has only the repository and the request,
2. each skill has evals that show it starts when it should, stays silent when it
   should not, and keeps its steps when the user asks it to hurry,
3. the evals show that each skill does better than an agent without it,
4. one real change of Wongchon goes through all three skills to an approved plan,
   and
5. `references/` says what Wongchon takes from agent-skills and what it leaves out.

## Out of scope

- **The plugin package.** The skills work in this repository first, on real work.
  Packaging needs its own intent, because it must also ship the templates, the
  checker, and the CI workflow, and must answer how an adopter gets updates.
- **Skills for the build, test, and deploy stages.** They come after these three
  prove useful.
- **Starting a stage without a person,** such as a job that writes the spec when an
  intent merges. The playbook does this only after the manual skill works.
- **GitHub Issues, labels, milestones, and projects.** They are planned as change
  0005. Until then, a skill starts from a request in the conversation.
- **Which changes can skip an artifact.** It depends on risk tiers and needs its
  own intent.

## Affected users and systems

- **Originators and product owners:** start the skills, answer the questions, and
  approve the result.
- **Engineers:** question and approve the plan.
- **AI agents:** follow the skills instead of inventing the steps.
- **Wongchon maintainers:** own the skills and their evals.
- **Adopters:** get the skills in a later release.
- **Systems:** Claude Code skills, the templates, the checker, and GitHub PRs.

## Constraints

- Everything in the [foundation intent](./0001-wongchon-foundation.md) applies:
  Claude Code only, GitHub only, and a human merges every PR.
- A skill does not repeat a rule that lives in the conventions or a template. It
  points there, so that there is still one source.
- A rule that a machine can check goes in the checker, not in a skill. A skill is
  only advice to the agent.
- The skills must move into a plugin later without a rewrite.
- A skill talks to the person in the person's language.
- Evals that call a model cost money, so a person starts them. CI runs only checks
  that are free.
- Write the text in our own words, as `references/` already requires. If any text
  is copied from agent-skills, keep its MIT license notice.

## Open questions

The design stage must answer:

1. Does a person start each skill by name, or may the agent start one when a
   request fits?
2. How does a skill test a draft with a reader who never saw the conversation, and
   what happens to the findings?
3. What do the three skills share, and where does the shared part live?
4. What does a skill do when nobody can answer its questions, such as in a
   scheduled run?
5. What do the evals look like, what do they compare against, and how is a result
   judged and recorded?
6. How does a skill handle a request that is too large for one change?
