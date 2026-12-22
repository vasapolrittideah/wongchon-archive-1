---
name: write-intent
description: Turns a request into an intent, tests the draft, and opens its pull request. Use when a person asks for an intent directly, such as "start the intent for user accounts" or "write an intent for this idea", in any language. Not for a request to build, fix, or explain something, even a large one, and not for editing an intent that is already approved.
---

# Write an intent

An intent says what is wrong, for whom, and what is true when it is fixed. It is the
first artifact of a change, and a person approves it before anyone designs.

Follow [the shared steps](../shared/steps.md) from start to end. Read that file now.
This page adds only what is special to an intent.

## What to read

- `conventions/templates/intent.md` for the sections.
- The project's foundation intent and its roadmap, if there are any. The change must
  fit them.
- Every intent on the same subject, and what earlier changes put out of scope.
- The code and documents that show the problem today. They are your evidence.

## Is it one change?

Ask whether a person could approve and use one part of the request without the
others. If so, the request is more than one change:

1. Propose the parts and their order, and say why.
2. Ask which part comes first.
3. Write the intent for that part only. Name the others under "Out of scope".

## What the person usually decides

- **Who has the problem,** when several groups could.
- **What counts as done.** Offer criteria that someone can check, instead of asking
  for them.
- **What is left out.** People rarely say this without being asked. Propose the
  boundary that you expect.
- **Limits on money, time, or people.**

When the person names a solution, ask what it is for. Write the need as the problem.
Keep the solution as a constraint only if the person insists on it.

When an answer is only a good-sounding word, such as "scalable" or "modern", ask what
the person would see if it were true.

## What the design decides

The shared steps tell you to make design choices yourself. An intent is the exception:
leave them open. How the result is built, what it looks like, what a message says, and
what happens in a rare case go under "Open questions", even when you know a good answer.
If the person tells you to choose, that covers their decisions, not the design.

## A good intent

- The problem has evidence: a file, a number, or something that happened.
- The "Done when" list is short. Each criterion comes from something the person said or
  from a decision that is marked as yours, and someone else can check it.
- Nothing in it chooses a design, unless a constraint forces the choice.
- Every open question can be answered by design work. A question that only the
  person can answer was asked before the draft.
