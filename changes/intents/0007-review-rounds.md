# Intent: Review rounds that fit the risk

- Author: vasapolrittideah (originator and product owner)
- Drafted by: Claude, from backlog entry
  [29](https://github.com/vasapolrittideah/wongchon/issues/29) and the originator's
  decisions
- Parent: [`0001-wongchon-foundation.md`](./0001-wongchon-foundation.md)

## Problem

A small change costs the originator as many reviews as a large one. A change that goes
through every stage needs at least four: the intent, the spec, the plan, and the code. This
page calls each of them a round, because each one is a pull request (PR) that a person reads
and merges.

- **The cost does not follow the risk.** Change 0006 added labels to PRs and issues. It took
  four rounds, and the originator reviewed 622 lines of artifacts before a PR that added 321
  lines. A change to the plugin or to the approval rules would take the same four rounds.
- **The rules do not agree on when fewer rounds are enough.** The
  [backlog page](../../conventions/backlog.md) says that a change starts with an intent that a
  person merges. The [conventions](../../conventions/README.md) say how to change a rule in one
  PR, and mention no artifact.
  [Pull request 36](https://github.com/vasapolrittideah/wongchon/pull/36) did that with seven
  lines, and only one of the two pages allows it.
- **The skills cannot help.** They start only when a person asks for an artifact.
  [Spec 0004](../specs/0004-artifact-skills.md) does not let the agent propose an intent by
  itself, because "nothing says yet which changes need one". So the agent of each session
  decides alone whether a request goes straight to code.

[The second Anthropic article](../../references/path-to-ai-native-sdlc.md) has an answer that
Wongchon does not use yet: three risk tiers, with fewer human reviews for lower risk.

## Proposed outcome

The number of rounds follows the risk of the change. There are three levels:

| Level | Rounds | What the originator reviews | Example |
|---|---|---|---|
| Small | 1 | The finished PR | Pull request 36 |
| Medium | 2 | The direction, and then the finished PR | Change 0006, the labels |
| Full | 4 or more | The intent, the spec, the plan, and the code | The plugin |

- **The agent chooses the level by the rules.** It says the level and the reason before it
  starts, and continues without waiting. When it is not sure, it takes the higher level.
- **A plain request is enough to start.** For a full change, the agent then starts with the
  intent, also when nobody asked for one. This replaces a decision of
  [spec 0004](../specs/0004-artifact-skills.md), where a skill waits until a person asks for
  the artifact.
- **The originator can change the level at any time.**
- **Some changes are always full, however small they are:**
  - a change that removes an approval by a person. An approval is a decision that the work
    waits for: a merge, a yes to spend money, or a round,
  - a change that gives an agent or CI more access: a permission, a secret, or a system that
    it cannot use today,
  - a change that makes something spend money by itself, and
  - a change that is hard to undo.

  Only the originator can lower the level of such a change. The agent first says which of
  these reasons applies, the originator confirms, and the PR records it.

Other checks by a person are not approvals, because no work waits for a decision. A change
that moves such a check to an agent can be small. Pull request 36 did this: in the first round
of a new eval case, an agent now reads the passed runs, and a person no longer reads one.

Done when:

1. two agents choose a level for each past change of this repository. No level is lower than
   the one that the originator agreed to, and none is more than one step higher. Each small
   change is small. The agents know only the rules and what was asked for, because that is all
   an agent knows when it chooses. A PR that belongs to no artifact is a change of its own,
2. each PR says the level and the reason, and CI checks what a tool can check about it, and
3. one real change is finished in one round, and another one in two.

## Out of scope

- `backlog` **Levels for adopters (#27).** The levels are for Wongchon's own repository
  first. The plugin must answer how an adopter's project sets its own.
- `backlog` **Start a change without a person (#32).** A person still asks for each change.
- `backlog` **Rules for reviewing code (#28).** This change decides how many reviews there
  are, not what a reviewer looks for. The levels do not wait for those rules. A
  review by an agent can still be one of the safeguards below.
- **Fewer rounds than one.** A person merges every PR.
- **Past changes.** They are examples for the rules. Their artifacts stay as they are.

## Affected users and systems

- **The originator:** reviews less for small and medium changes, and sees a wrong level only
  when the agent names it or in the finished PR.
- **AI agents:** choose the level, say why, and follow the stages of that level.
- **Wongchon maintainers:** own the rules for the levels.
- **Adopters:** not affected yet.
- **Systems:** the checker, the PR template, and these texts, which describe only the full
  process or start it only on request:
  - the [conventions](../../conventions/README.md), with the pages for
    [artifacts](../../conventions/artifacts.md) and the [backlog](../../conventions/backlog.md),
  - the [skills](../../.claude/skills/shared/steps.md). The one for intents excludes a plain
    request to build something, and an eval checks that it stays silent then.

## Constraints

- Everything in the [foundation intent](./0001-wongchon-foundation.md) applies. A human
  approves and merges every change, an agent never approves its own work, and a check is
  better than prose where a machine can judge.
- Fewer reviews must not mean more risk. The article asks for stronger safeguards before
  there are fewer approvals, so this change must bring the safeguards for the reviews that it
  removes. They are in use before the first small or medium change.
- No level switches off a check that applies to a PR today.
- This change is full, because it removes human approvals.
- No agent run that costs money starts by itself.
- The skills change, so the [conventions](../../conventions/README.md) ask for paid evals. The
  originator approves the cost first. That approval is not a round.

## Open questions

The design stage must answer:

1. Which signs of a change decide its level? Examples are the files, the size, a new rule, or
   an earlier decision that changes.
2. What does the originator review in the first round of a medium change: one of the three
   artifacts, a shorter one, or something else? Where is it kept?
3. Where do the reasons for a small change stay, when it has no artifact?
4. What replaces the reviews that a small or a medium change no longer has? Does an agent
   review the change?
5. What happens when the agent learns during the work that the level is too low, or when the
   originator changes it?
6. Must a spec and a plan still wait for the merge of the stage before them at every level?
7. How does a plain request start the right stage, and what do the skills do for a change that
   is not full?
8. How does a PR show its level, and what can a tool check? For example, can it recognize a
   change that must be full?
9. How do small changes fit with the numbers of artifacts, the backlog, and the
   [labels](../../conventions/labels.md)? Today the backlog and the labels of issues are brought
   up to date when an intent starts.
10. What happens when a small or a medium change does not fit in one PR that a person can
    review in one sitting?
11. Who gives the level to a PR that a person opens without an agent?
