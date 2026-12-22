# Intent: Artifact templates

- Author: vasapolrittideah (originator and product owner)
- Drafted by: Claude, from the roadmap and the originator's decisions
- Status: Proposed. Merging this file to `main` accepts it.
- Parent: [`0001-wongchon-foundation.md`](./0001-wongchon-foundation.md)

## Problem

Every change in Wongchon goes through an intent, a spec, and a plan, but nothing
defines what each one must contain:

- **Each artifact is shaped by hand.** The agent chose the sections of the first
  ones from [the playbook notes](../references/ai-native-sdlc-playbook.md) and,
  for the spec, from an outside guide. The next agent can choose differently, so
  a reviewer cannot rely on finding the same thing in the same place.
- **The line between a spec and a plan is not set.**
  [Spec 0002](../spec/0002-workflow-conventions.md) has the file list, the
  subcommands, and the hook settings, which belong in a plan. The reviewer then
  approves the same details twice. [`ROADMAP.md`](../ROADMAP.md) lists this as an
  open question.
- **Nothing checks the content.** The checker looks only at file names and
  numbers. An empty file with a valid name passes.
- **The status line goes stale.** Every artifact on `main` still says
  "Proposed", although merging it approved it.

An adopter would meet the same problems, because the
[Anthropic articles](../references/README.md) do not give full templates.

## Proposed outcome

Wongchon has one template each for an intent, a spec, and a plan. An author knows
what to write, a reviewer knows where to look, and a tool rejects an artifact
that does not follow its template.

- **The intent is the requirement.** An adopter describes what they need in their
  own words. The agent asks questions and drafts the intent, and the adopter
  corrects and approves it. There is no separate requirements form. This answers
  open question 1 of the [foundation intent](./0001-wongchon-foundation.md).
- **Each artifact has its own job.** An intent has the problem, the outcome, and
  the constraints. A spec has the design and its trade-offs. A plan has the
  files, the order of work, and the proof.
- **Headings are fixed and in English. The content can be in any language.** One
  checker then works for every project, and a team can review in its own
  language. This answers the part of open question 3 about adopters' artifacts.

Done when:

1. each of the three artifacts has a template,
2. CI fails an artifact that does not follow its template, with a message that
   says how to fix it,
3. that failure is shown on a real or constructed bad example of each artifact,
4. every artifact in this repository passes, with spec 0002 trimmed to the design
   and its trade-offs, and
5. the spec and plan for this change follow the templates they propose.

Out of scope:

- **Skills that write the artifacts.** They come next, as change 0004, with ideas
  from [agent-skills](https://github.com/addyosmani/agent-skills) by Addy Osmani.
  The templates come first because they define what those skills must produce.
- **Which changes can skip an artifact.** That depends on risk tiers and approval
  gates, so it needs its own intent.
- **Templates for other artifacts,** such as the incident record.

## Affected users and systems

- **Adopters:** state their requirements through an intent, in their own
  language.
- **Reviewers:** find the same information in the same place in every artifact.
- **AI agents:** draft each artifact from its template.
- **Wongchon maintainers:** own the templates and approve changes to them.
- **Systems:** the conventions, the checker, and the CI workflow from
  [change 0002](./0002-workflow-conventions.md).

## Constraints

- Everything in the [foundation intent](./0001-wongchon-foundation.md) applies.
- Start from the headings in the Anthropic playbook for the intent and the plan.
  The playbook gives none for the spec, so base the spec on an existing standard.
- Check with a tool only what a machine can judge, such as whether a section is
  present. Leave the quality of the content to the reviewer.
- Extend the existing checker. Do not add a second tool.
- Define each template in one place, so the checker, the agent, and the 0004
  skills cannot disagree about it.
- Trimming spec 0002 changes where details are written, not what was decided. Do
  not lose a decision that appears nowhere else.

## Open questions

The design stage must answer:

1. Which sections does a spec have?
2. Which sections are required, and how does an author mark one that does not
   apply?
3. Does the intent template add an "Out of scope" section to the playbook's five?
4. What replaces the status line, so that it stays true after the merge?
5. Where do the templates live, and in what form, so that the 0004 skills and the
   later plugin can use them?
6. Can an approved artifact change, for example when the build departs from the
   plan? If so, how is the change recorded?
