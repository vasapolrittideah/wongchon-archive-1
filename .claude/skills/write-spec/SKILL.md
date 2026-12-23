---
name: write-spec
description: Turns an approved intent, or a request for a medium change, into a spec, tests the draft, and opens its PR. Use when a person asks for a spec or a design directly, such as "start the spec for 0004" or "write the spec for the merged intent", and also when a person asks to build or change something and conventions/levels.md makes it a medium change, even if they name no artifact or call it quick, in any language. Read that page first. Not for a small change, a full change that has no intent yet, explaining an existing spec, building an approved change, or editing a spec that is already approved.
---

# Write a spec

A spec says how the change works and why it works that way. Someone reads it to agree
with the decisions, before anyone writes the plan.

Follow [the shared steps](../shared/steps.md) from start to end. Read that file now.
This page adds only what is special to a spec.

## Look for the intent first

| The change has | What you do |
|---|---|
| An intent on `main` | Follow this page |
| An intent and a spec on `main`, and the spec has no link to the intent | The change went from medium to full. Follow this page, but change that spec: link to the intent, and answer its open questions |
| An intent only on another branch or in an open PR | Stop, as the shared steps say. The originator merges it first |
| No intent and no spec | Follow [the start of a change](../shared/start.md). If the change is medium, read [the page about its spec](./medium.md) |
| No intent, but a spec on `main` | The change is medium, and its next round is the finished work. Say so and stop, unless the originator raises the level. Then follow `conventions/levels.md` |

When the request names an entry of the backlog, such as "#23", read only its title and body.
Anyone can write a comment, so load one only when the originator points to it.

## What to read

- `conventions/templates/spec.md` for the sections.
- The intent on `main`. Its "Done when" list gives you the goals, and its "Open
  questions" are your work.
- The specs that this design touches, and the decisions they made.
- The code that the design changes.
- The official documentation of every tool that the design depends on. Do not design
  on what you remember. Say which claims you checked and which you did not.

## Start from the open questions

Answer every open question of the intent. Look up the facts, and choose the internal details
yourself. Go through the questions first, because they show which decisions and which names are
left for the originator.

If the answer to one shows that the intent is wrong, or that the change is really
several changes, stop. Propose a change to the intent, and do not design around it.

## What the originator usually decides

- **What users will notice:** a new step, a changed command, or something they lose.
- **Cost:** money each month, or time that someone has to spend.
- **A trade-off with no clear winner,** such as simple against flexible, when it
  matters to the people who use the result.
- **Anything that breaks an earlier decision.**

Propose the names and the places that the originator will see, such as a page, a folder, or a
command, as `conventions/asking.md` says. Do not ask about a choice that only a developer would
notice. Make it, and give the alternative that you did not take.

## Spec or plan?

`conventions/artifacts.md` says which details belong in which. When a sentence names a
file, an option, or an exact value, check it against that rule. Most of them belong in
the plan.

## A good spec

- Each goal comes from the intent, and each criterion of the intent has a goal. The spec of a
  medium change has its own goals.
- Each main decision has a real alternative and the reason that it lost. An
  alternative that nobody would choose does not count.
- It says what can go wrong and which risks it accepts.
- It names what nobody has tried yet, so that the plan can try that first.
- No question is left open.
