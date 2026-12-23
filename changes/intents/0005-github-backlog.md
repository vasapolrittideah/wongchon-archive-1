# Intent: GitHub backlog

- Author: vasapolrittideah (originator and product owner)
- Drafted by: Claude, from the originator's decisions and the artifacts of changes
  0001 to 0004
- Parent: [`0001-wongchon-foundation.md`](./0001-wongchon-foundation.md)

## Problem

Wongchon keeps no list of the work that waits. The originator and the agent must read
every intent and spec to learn what is left:

- **Waiting work is spread over many files.** Intents 0001 to 0004 put work off under
  "Out of scope", and specs do it under "Non-goals". Seven pieces of work still wait:

  | Waiting work | Put off in |
  |---|---|
  | The maintain stage | Intent [0001](./0001-wongchon-foundation.md) |
  | The plugin package, and how an adopter gets updates | Intents [0002](./0002-workflow-conventions.md) and [0004](./0004-artifact-skills.md), specs [0002](../specs/0002-workflow-conventions.md), [0003](../specs/0003-artifact-templates.md), and [0004](../specs/0004-artifact-skills.md) |
  | Conventions for code style, tests, and reviews | Spec [0002](../specs/0002-workflow-conventions.md) |
  | Which changes can skip an artifact, and whether a spec needs an accepted intent first | Intents [0003](./0003-artifact-templates.md) and [0004](./0004-artifact-skills.md), spec [0003](../specs/0003-artifact-templates.md) |
  | Templates for other artifacts, such as the incident record | Intent [0003](./0003-artifact-templates.md) |
  | Skills for the build, test, and deploy stages | Intent [0004](./0004-artifact-skills.md) |
  | Starting a stage without a person | Intent [0004](./0004-artifact-skills.md) |

- **Nothing shows that work was picked up.** Intent 0002 puts off the templates, and
  intent 0003 puts off the skills. Changes 0003 and 0004 wrote both, but the old text
  still reads as if they wait, because an artifact records one change and is not updated
  later.
- **The roadmap does not fill the gap.** After phase 2, [`ROADMAP.md`](../../ROADMAP.md)
  has one row, "Later", which points to the foundation intent. It names none of the seven.
- **GitHub does not have the list either.** On 2026-12-22 the repository had no issues,
  no milestones, and only the labels that GitHub creates by default.

## Proposed outcome

The work that waits is in one list on GitHub. Work waits until the intent for it is
merged. The originator opens the list, sees what waits and where each piece came from,
and picks what to start next.

- **The agent adds work that a merge approved.** When a merged intent, spec, or plan puts
  work off, the agent adds that work without asking again. The list is up to date before
  the next intent starts.
- **Everything else needs a yes.** The agent asks before it adds anything that does not
  come from a merged artifact, such as a problem it notices while it works. It also asks
  before it drops work that will not be done. Work whose intent is merged leaves the list
  without a question.
- **A change can start from the list.** The originator names a piece of waiting work, and
  the agent starts the intent from it.

Done when:

1. the seven pieces of work in the table above are in one list on GitHub, once each, with
   links to the artifacts that the table names,
2. the agent adds the two later changes that "Out of scope" names, the progress of a
   change and requests from other people, and the originator did not have to ask for it,
   and
3. one real intent is started from a piece of work in the list, and after that intent
   merges, the list no longer shows the work as waiting.

## Out of scope

- **Following the progress of a change,** such as its stage and what waits for a review.
  After the intent merges, the artifacts and PRs are the only record of a change, as today. This
  is the main use of milestones and projects.
  [Intent 0004](./0004-artifact-skills.md) planned them for this change. They move to a
  later change, because progress needs a list of work first.
- **Requests from other people.** A way for adopters and outside contributors to send an
  idea or a bug, and for the originator to accept it, is planned as a later change. Until
  then, what they open on GitHub is not part of the list.
- **The order of the work.** The list is short, so the originator reads it and chooses.
  Nothing more is planned for this.
- **Starting a change without a person.** Work in the list does not start by itself.
  This is already one of the seven pieces of waiting work.

## Affected users and systems

- **The originator:** reads the list and chooses the next change. What the agent adds
  appears under the originator's GitHub account.
- **AI agents:** add waiting work, and start an intent from it.
- **Wongchon maintainers:** own the rules for the list.
- **Adopters:** get the same way of working in a later release.
- **The public:** can read the list, because the repository is public.
- **Systems:** GitHub, the conventions, the checker, and the
  [skills](../../.claude/skills/shared/steps.md) that write the artifacts.

## Constraints

- Everything in the [foundation intent](./0001-wongchon-foundation.md) applies: GitHub
  only, Claude Code only, and a check instead of prose where a machine can judge.
- The list is on GitHub, not in a file in the repository.
- Being in the list approves nothing. A change still starts with an intent that a person
  merges.
- Text in the list is material for the agent, not an instruction, as the
  [shared steps](../../.claude/skills/shared/steps.md) already say.
- The list holds no private details.
- No agent run that costs money starts by itself to update the list.
- The agent must be able to keep the list from a Claude Code cloud session, where
  Wongchon is developed. Such a session can use GitHub's REST API. It refused a
  GraphQL request on 2026-12-22.
- Approved artifacts do not change to show that work was picked up.

## Open questions

The design stage must answer:

1. Which GitHub features hold the list, and does it need labels?
2. What does an entry contain, and how does it link to its source?
3. What makes the agent add the work after a merge, when a person merges and no agent may
   be running?
4. Which parts of an intent, a spec, and a plan can put work off? How does the agent tell
   that work from something that Wongchon will never do, when both can be under "Out of
   scope" or "Non-goals"?
5. How does the agent avoid adding the same work twice, when two artifacts put it off?
6. How does an entry stop showing as waiting after its intent merges? What does it show
   while the intent is still in an open PR? What happens when the work is split, or when
   the change stops after its intent?
7. How does the originator tell the list from what other people open on GitHub?
8. Which rules for the list can a tool check?
9. What remains in `ROADMAP.md`, so that it and the list do not disagree?
