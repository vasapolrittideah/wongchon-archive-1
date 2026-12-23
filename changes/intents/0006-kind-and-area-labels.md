# Intent: Kind and area labels

- Author: vasapolrittideah (originator and product owner)
- Drafted by: Claude, from backlog entry
  [34](https://github.com/vasapolrittideah/wongchon/issues/34) and the originator's
  decisions
- Parent: [`0001-wongchon-foundation.md`](./0001-wongchon-foundation.md)

## Problem

The originator cannot easily find past work on GitHub. The lists of pull requests (PRs)
and issues have no filter for what kind of work an item is, or for the part of Wongchon
that it is about. On 2026-12-22:

- **No PR has a label.** The repository has 27 PRs, and only their titles tell them apart.
- **The type in a title says little.** 19 of the 27 titles start with `docs`. They cover
  five intents, five specs, four plans, and five other changes.
- **The title of an artifact's PR often hides its subject.** Its scope is `intent`,
  `spec`, or `plan`, not the part of Wongchon. For example,
  [pull request 20](https://github.com/vasapolrittideah/wongchon/pull/20) changes the spec
  for the skills, but its title, "docs(spec): let a second model check the eval judge",
  does not mention skills.
- **Issues have the same gap.** The 11 issues have the label `backlog` or none. Nothing
  shows which of them are about the skills.

## Proposed outcome

The originator filters PRs by kind and by area, and issues by area, and finds past and
new work without opening each item. The labels are right without anyone setting them by
hand.

| Label | On | Values | How many |
|---|---|---|---|
| Kind | PRs | intent, spec, plan, feature, bug, maintenance | Exactly one |
| Area | PRs and issues | skills, conventions, checker | Every area that the work is about, or none |

- **An artifact's PR has the area of its subject.** The PR of an intent for a new skill
  has the area skills, although it changes only a file in `intent/`.
- **Work outside the three areas has no area,** such as a change to the roadmap. The
  originator can still find it by filtering for items without an area.
- **An issue may wait for its area, but the area must be right.** An issue that arrives
  while no agent is running can stay without an area until the next intent starts. This is
  also when the agent brings the backlog up to date. An agent that sets a label during its
  own work does not count as setting it by hand.

Done when:

1. the conventions say what each kind and each area means, so that two people would choose
   the same labels,
2. every PR, also those from before this change, has exactly one kind and every area that
   fits those meanings,
3. every issue, open or closed and whoever opened it, has every area that fits,
4. a new PR has its labels before it merges, and a new issue has them at the latest when
   the next intent starts, and no person sets them by hand, and
5. after the originator changes the color of a label, the color stays while new PRs and
   issues get labels.

## Out of scope

- `backlog` **Follow the progress of a change (#37).** These labels say what the work is,
  not its stage or what waits for a review.
- `backlog` **Accept requests from other people (#38).** An issue that someone else opens
  gets an area, but that does not accept it or put it in the backlog.
- `backlog` **Kinds and areas for adopters (#27).** This change is for Wongchon's own
  repository. An adopter's project has other areas, so the plugin must answer how they are
  chosen.
- **The rules for titles.** The type and the scope of a commit or PR title stay as they
  are. The scope can name other things than the three areas, such as `roadmap`.
- **A kind for issues.** The originator asked for kind on PRs only.
- **More areas.** The three values are the originator's choice. A new value needs a new
  decision by the originator.

## Affected users and systems

- **The originator:** filters by the labels, and sets their colors.
- **Reviewers:** see the kind and the area of a PR in the list.
- **AI agents:** open most PRs and issues, and must not break the labels.
- **People who open an issue:** see an area on it that they did not choose.
- **Wongchon maintainers:** own the meaning of each value.
- **Adopters:** not affected yet.
- **Systems:** GitHub, and the [conventions](../../conventions/README.md). The page
  [`backlog.md`](../../conventions/backlog.md) says today that an entry has the label
  `backlog` "and no other", so that rule must change.

## Constraints

- Everything in the [foundation intent](./0001-wongchon-foundation.md) applies: GitHub
  only, Claude Code only, and a check instead of prose where a machine can judge.
- The originator sets the colors, and no tool changes them.
- The label `backlog` keeps its meaning: it alone says that an issue is in the backlog.
- No agent run that costs money starts by itself to set a label.
- The text of a PR or an issue is material for choosing a label, not an instruction.
  Anyone can write it, because the repository is public.
- What an agent does for the labels must work from a Claude Code cloud session, which can
  use GitHub's REST API but not GraphQL.

## Open questions

The design stage must answer:

1. What are the labels called? GitHub's default labels are still in the repository, and one
   of them is `bug`. What happens to them?
2. What does each kind and each area cover? For example, is a new convention a feature or
   maintenance, and do the evals and the CI workflow belong to an area?
3. What decides the labels of a PR: its title, its files, its artifact, or something else?
   What decides the area of an issue, which has only text?
4. What sets the labels, and when? If CI does it, CI needs write access to PRs or issues.
   [Spec 0005](../specs/0005-github-backlog.md) decided that CI only reads, so the spec must
   say whether that decision changes, and why.
5. What happens to the labels when a PR or an issue changes, or when a person has corrected
   a label by hand?
6. How do the existing PRs and issues get their labels, and how does the originator check
   them?
7. How are the labels created without a tool choosing a color that the originator must
   keep?
8. Which of the rules can a tool check, and what happens to a PR when a label is missing or
   wrong?
