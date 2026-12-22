---
name: write-plan
description: Turns an approved spec into a plan with files, order of work, risks, and proof, tests the draft, and opens its pull request. Use when a person asks for the plan of a change directly, such as "start the plan for 0004" or "write the plan for the merged spec", in any language. Not for planning a task in the conversation, for starting to build, or for updating a plan while building.
---

# Write a plan

A plan says which files change, in which order, and how to prove that the result
works. Someone who never saw the conversation must be able to build from it.

Follow [the shared steps](../shared/steps.md) from start to end. Read that file now.
This page adds only what is special to a plan.

## What to read

- `conventions/templates/plan.md` for the sections.
- The intent and the spec on `main`. Every goal of the spec needs a proof in the plan.
- Every file that the change touches, not only its name. Also read its tests, and
  whatever else uses it.
- `conventions/pull-requests.md` for the size of a pull request.

Change no code while you plan. You may run something to learn a fact, such as whether a
tool accepts a setup. Do it outside the repository, and say in the pull request what you
ran.

## Order the work

1. Find what depends on what. Work that others need comes first.
2. Among the rest, put the riskiest part first. If it fails, the least work is lost.
3. Cut the work into pull requests. Each one gives a result that someone can use or
   check, leaves everything working, and passes the checks that exist when it merges.
4. Prefer a thin piece that works from end to end over one finished layer.

If the spec depends on something that nobody has tried, make trying it the first step.
Say what happens if it fails.

## What the person usually decides

Most of a plan is yours, because the spec already holds the decisions. Ask only about:

- a step that spends money or needs the person's time,
- a step that is hard to undo, such as moving data, and
- an order in which users see something half finished.

If you find a decision that the spec should have made, stop. Propose a change to the
spec, and do not decide it in the plan.

## A good plan

- Each file has one line that says what changes in it, and not only that it changes.
- Each goal of the spec has a proof: a command or a check, and the result to expect.
- A new check has an example that must fail. Otherwise nobody knows that it works.
- Each risk belongs to this change. A risk that fits any project says nothing.
- It names the steps that need a person, and what the person has to do.
