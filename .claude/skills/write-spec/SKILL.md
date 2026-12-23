---
name: write-spec
description: Turns an approved intent into a spec, tests the draft, and opens its pull request. Use when a person asks for a spec or a design directly, such as "start the spec for 0004" or "write the spec for the merged intent", in any language. Not for explaining an existing spec, for building the change, or for editing a spec that is already approved.
---

# Write a spec

A spec says how the change works and why it works that way. Someone reads it to agree
with the decisions, before anyone plans the files.

Follow [the shared steps](../shared/steps.md) from start to end. Read that file now.
This page adds only what is special to a spec.

## Stop when the change has a brief

A brief is in `intent/` too, but its first line starts with `# Brief:`. It already holds the
design, and the next round is the finished work. Say so and stop, unless the originator raises
the level. Then follow `conventions/levels.md`: the brief becomes an intent first.

## What to read

- `conventions/templates/spec.md` for the sections.
- The intent on `main`. Its "Done when" list gives you the goals, and its "Open
  questions" are your work.
- The specs that this design touches, and the decisions they made.
- The code that the design changes.
- The official documentation of every tool that the design depends on. Do not design
  on what you remember. Say which claims you checked and which you did not.

## Start from the open questions

Answer every open question of the intent. For most of them you look something up or
make a design choice. Go through them first, because they show which decisions are
left for the person.

If the answer to one shows that the intent is wrong, or that the change is really
several changes, stop. Propose a change to the intent, and do not design around it.

## What the person usually decides

- **What users will notice:** a new step, a changed command, or something they lose.
- **Cost:** money each month, or time that someone has to spend.
- **A trade-off with no clear winner,** such as simple against flexible, when it
  matters to the people who use the result.
- **Anything that breaks an earlier decision.**

Do not ask about a choice that only a developer would notice. Make it, and give the
alternative that you did not take.

## Spec or plan?

`conventions/artifacts.md` says which details belong in which. When a sentence names a
file, an option, or an exact value, check it against that rule. Most of them belong in
the plan.

## A good spec

- Each goal comes from the intent, and each criterion of the intent has a goal.
- Each main decision has a real alternative and the reason that it lost. An
  alternative that nobody would choose does not count.
- It says what can go wrong and which risks it accepts.
- It names what nobody has tried yet, so that the plan can try that first.
- No question is left open.
