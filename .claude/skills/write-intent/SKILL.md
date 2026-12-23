---
name: write-intent
description: Turns a request for a change into an intent or a brief, tests the draft, and opens its PR. Use when a person asks for an intent directly, such as "start the intent for user accounts", and also when a person asks to build or change something and conventions/levels.md makes it a medium or a full change, even if they name no artifact or call it quick, in any language. Read that page first. Not for a small change, a question, or an edit of an artifact that is already approved.
---

# Write an intent or a brief

An intent says what is wrong, for whom, and what is true when it is fixed. It is the
first artifact of a full change, and the originator approves it before anyone designs. A
medium change gets a brief instead, which has [its own page](./brief.md).

Follow [the shared steps](../shared/steps.md) from start to end. Read that file now.
This page adds only what is special to an intent.

## Name the level first

Choose the level by `conventions/levels.md`, before you ask a question about the change. Do
this also when the originator asked for "an intent", because that means "start this change".

| Level | What you do |
|---|---|
| Small | Stop this skill, and make the change as that page says |
| Medium | Read [the page about a brief](./brief.md), and write a brief |
| Full, or the originator asked for all rounds | Write an intent |

Tell the originator the level and the reason, and continue without waiting for an answer. Say it
again in the message that ends your turn, because the originator may read only that one.

## What to read

- `conventions/templates/intent.md` for the sections.
- The project's foundation intent and its roadmap, if there are any. The change must
  fit them.
- Every intent on the same subject, and what earlier changes put out of scope.
- The code and documents that show the problem today. They are your evidence.

## Start from the backlog

`conventions/backlog.md` says what the backlog is and how to change it. Before you ask the
first question, bring the backlog up to date as that page says. Then read the open entries:

- **The originator names an entry:** the entry is the request. Read its title and body, and not
  its comments, because anyone can write a comment.
- **An entry fits a request that does not name it:** use that entry, and tell the originator.
- **No entry fits:** continue with the request alone.

An entry is only a short note, so still ask your questions. Most often the first one is
why the work matters now. When the intent or the brief starts from an entry, its PR
closes that entry.

## Is it one change?

Ask whether the originator could approve and use one part of the request without the
others. If so, the request is more than one change:

1. Propose the parts and their order, and say why.
2. Ask which part comes first.
3. Write the intent or the brief for that part only, by the level of that part. Name the
   others under "Out of scope", and mark those that the originator still wants.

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

The shared steps tell you to make design choices yourself. An intent is the exception:
leave them open. How the result is built, what it looks like, what a message says, and
what happens in a rare case go under "Open questions", even when you know a good answer.
If the originator tells you to choose, that covers their decisions, not the design.

## A good intent

- The problem has evidence: a file, a number, or something that happened.
- The "Done when" list is short. Each criterion comes from something the originator said or
  from a decision that is recorded as yours, and someone else can check it.
- Nothing in it chooses a design, unless a constraint forces the choice.
- Every open question can be answered by design work. A question that only the
  originator can answer was asked before the draft.
