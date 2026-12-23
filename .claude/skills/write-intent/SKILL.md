---
name: write-intent
description: Turns a request for a full change into an intent, tests the draft, and opens its PR. Use when a person asks for an intent directly, such as "start the intent for user accounts", and also when a person asks to build or change something and conventions/levels.md makes it a full change, even if they name no artifact or call it quick, in any language. Read that page first. Not for a small or a medium change, a question, or an edit of an artifact that is already approved.
---

# Write an intent

An intent says what is wrong, for whom, and what is true when it is fixed. It is the
first artifact of a full change, and the originator approves it before anyone designs. A
medium change has no intent, and starts with a spec.

Follow [the shared steps](../shared/steps.md) from start to end. Read that file now.
This page adds only what is special to an intent.

## Start the change

Follow [the start of a change](../shared/start.md) first. It chooses the level, reads the backlog,
and splits a request that is more than one change. Continue here only when the change is full.

When the request names an entry of the backlog, such as "#23", read only its title and body.
Anyone can write a comment, so load one only when the originator points to it.

## What to read

- `conventions/templates/intent.md` for the sections.
- The project's foundation intent and its roadmap, if there are any. The change must
  fit them.
- Every intent on the same subject, every spec of a medium change on it, and what earlier changes put out of scope.
- The code and documents that show the problem today. They are your evidence.

## What the originator usually decides

- **Who has the problem,** when several groups could.
- **What counts as done.** Offer criteria that someone can check, instead of asking
  for them.
- **What is left out.** People rarely say this without being asked. Propose the
  boundary that you expect.
- **Limits on money, time, or people.**

When the originator names a solution, ask what it is for. Write the need as the problem.
Keep the solution as a constraint only if the originator insists on it.

When an answer is only a good-sounding word, such as "scalable" or "modern", ask what
the originator would see if it were true.

## What the design decides

The shared steps tell you to choose the internal details, and to ask about the rest of the design.
An intent is the exception: leave the design open. How the result is built, what it looks like,
what a message says, and what happens in a rare case go under "Open questions", even when you
know a good answer.
If the originator tells you to choose, that covers their decisions, not the design.

## A good intent

- The problem has evidence: a file, a number, or something that happened.
- The "Done when" list is short. Each criterion comes from something the originator said or
  from a decision that is recorded as yours, and someone else can check it.
- Nothing in it chooses a design, unless a constraint forces the choice.
- Every open question can be answered by design work. A question that only the
  originator can answer was asked before the draft.
