# pstack engineering principles (summary notes)

- Source: pstack 0.15.51 by Lauren Tan (poteto),
  <https://github.com/cursor/plugins/tree/main/pstack>, commit
  `6e5454d3122958dd6a90e7299668a37cf2440ec3` (2026-12-20). MIT license.
- Files: `skills/principle-*/SKILL.md`, one principle each.
- Retrieved: 2026-12-21. These are paraphrased notes, not the source text.

## Scope

Wongchon adopts 23 of pstack's 24 principles. It does not adopt pstack's
playbooks, router, skills, or workflow conventions. The Anthropic articles define
the process.

**Excluded: Never Block on the Human.** That principle tells the agent to proceed
on reversible work and let the human correct it afterward. It conflicts with the
human gates in the Anthropic process, so Wongchon leaves it out for now.

Each principle below gives when it applies, then the rule.

## Core

### Laziness Protocol

- **When:** refactoring, sizing a diff, or tempted to add abstractions, layers, or
  signal threading.
- Make the smallest change that solves the problem. Fewer lines beat elegant
  boilerplate.
- Make each decision in one place, behind one source of truth, and pass the
  result on as a simple flag.

### Foundational Thinking

- **When:** before writing logic.
- Get the data shape right first. Define core types early, trace every access
  pattern, and choose structures that fit the main paths. Remove duplication in
  the structure, not in every line.
- Before actors share state, ask what happens if another actor changes it at the
  same time. If the answer is not "nothing", isolate it.
- Scaffold first: CI, tests, and shared types go before features, after dead code
  is removed. Keep commits small and single-purpose.

### Redesign from First Principles

- **When:** integrating a new requirement into an existing design.
- Do not bolt the change on. Ask what you would build from scratch if the
  requirement had been there on day one.
- Read every affected file first. Carry the change through every reference:
  types, docs, examples, and rationale.
- Design the whole change, then deliver it in increments.

### Attack the Premise

- **When:** two or more fixes that share one premise have failed the same check.
- Write down the one sentence that every failed fix assumed.
- Test that premise before the next fix. Find an observation that would differ if
  the premise were false, and make it. Look at how failures are distributed, not
  only how large they are.
- Do not start another fix until the premise is written down and tested.

### Subtract Before You Add

- **When:** sequencing an addition, refactor, or rewrite.
- Remove dead code, redundant validators, and stub references first, then build
  on the simpler base.
- Leave the design a little simpler than you found it.
- Design for observed usage, not speculative edge cases. Add no validators,
  parsers, or guards beyond what the spec requires.
- Delete a reference that adds nothing new instead of leaving a stub.

### Minimize Reader Load

- **When:** reviewing or shaping code that is hard to trace.
- Reader load has two parts: the layers between a question and its answer, and
  the hidden or mutable state a reader must keep in mind. Reduce both.
- Inline wrappers with one caller, adapters with one implementation, and
  pass-through methods.
- Shrink state scope: prefer returns over mutation, locals over fields, fields
  over module state, and module state over globals. Derive values instead of
  syncing them.
- **Test:** can a new reader answer "where does X come from?" and "what can
  change X?" in under 30 seconds?

### Outcome-Oriented Execution

- **When:** planned rewrites and migrations with explicit phase boundaries.
- Aim for the verified end state. Do not write temporary compatibility code to
  keep every intermediate step stable, because it tends to become permanent.
- Breakage between phases is acceptable only when it is planned, scoped, and
  reversible. Declare where it is allowed.
- Keep strong checks on the areas you touch, and run full static and runtime
  verification when the plan completes.

### Experience First

- **When:** product, UX, or scope tradeoffs.
- Choose user delight over implementation convenience. Ship fewer, polished
  features instead of many rough ones. Every feature, control, and option must
  justify itself.
- Prototype before committing, and get the details right: transitions, spacing,
  feedback, and error states.
- The user is whoever consumes the work. For a library or internal API, that is
  the colleague who imports it. The next maintainer is a user too.

### Exhaust the Design Space

- **When:** a new interaction or architectural decision with no precedent in the
  codebase, or a product decision that depends on feel.
- Build 2 or 3 competing prototypes and compare them side by side before you
  commit to one.

### Build the Lever

- **When:** any non-trivial work: edits, migrations, analyses, checks.
- Build the tool that does or proves the work (a codemod, script, generator, or
  rerunnable check) instead of working by hand. The bar is triviality, not
  repetition.
- Do the first unit by hand, then build the tool and prove it on that unit. Make
  it safe to rerun.
- If the diff has no such tool, the principle was not applied. Build the smallest
  tool that does the job, never a framework.

## Architecture

### Model the Domain

- **When:** writing stateful logic, or code that branches a lot or repeats a shape
  assumption across files.
- Encode the domain in a data structure instead of scattered conditionals: a
  state machine, a typed model, a registry or discriminated union, a reducer, or
  the right collection.
- Do not force it. Keep plain code when the shape is clear, local, and unlikely to
  grow.
- **Warning sign:** an if/else chain that grows by one branch per feature, or a
  second boolean that must stay in sync with the first.

### Boundary Discipline

- **When:** wiring validation, error handling, or framework adapters.
- Validate, narrow types, and handle errors where data crosses a system boundary:
  CLI arguments, config, network, and external APIs. Inside, trust the types.
- Keep business logic in pure functions with no framework dependencies, called by
  a thin shell.

### Type System Discipline

- **When:** designing types or a signature in a typed language.
- Make illegal states unrepresentable.
- Give each semantic primitive its own type when two values share a primitive but
  mean different things. Validate once, at creation.
- Treat external data as untyped until a parse function at the boundary returns
  the typed model.
- Derive types from the schema that owns the shape. Handle every variant.

### Make Operations Idempotent

- **When:** designing commands, lifecycle steps, or loops that run amid crashes,
  restarts, and retries.
- Every state-changing operation reaches the same end state however many times it
  runs and wherever the last run stopped.
- Read the current state, compare it to the goal, and apply only the difference.
- Make anything a run leaves behind (locks, temporary files, claimed jobs)
  recognizable as stale. Write to a temporary path, then rename it into place.
- **Test:** what happens if this runs twice, or if the last run crashed at any
  point?

### Migrate Callers Then Delete Legacy APIs

- **When:** introducing a new internal API while old callers still exist.
- Migrate every caller and delete the old API in the same wave. Do not keep a
  compatibility layer.
- Update tests to assert the new contract. Delete tests that only protect old
  implementation details.
- Applies only when no external users depend on backward compatibility.

### Separate Before Serializing Shared State

- **When:** concurrent actors might write the same file, branch, key, or object.
- First ask whether they need one shared object or are publishing independent
  facts. By default, give each actor its own file, key, or branch, and merge
  where the state is read.
- Serialize with a structural mechanism (a lock, a single writer, sequential
  phases) only when one shared target is a real invariant. Instructions are not
  concurrency control.

## Verification

### Prove It Works

- **When:** after a task, before you call it done.
- Check the real artifact: run the feature, read the actual value, inspect the
  diff. Self-reports, cached output, and "it compiles" do not count.
- When a check fails, suspect the way you observed before you suspect the system.
- Script the check where you can, and keep its output where the human can see it.

### Fix Root Causes

- **When:** debugging.
- Reproduce first. Ask "why" until the answer is a wrong decision in the code.
- Fix the first place the system went wrong, not the place where the symptom
  appeared.
- A guard is a fix only when the state it handles is legitimate. Guards, retries,
  swallowed errors, and clamped values are common ways to hide a bug.
- Fix the pattern: find every place with the same fault.

### Sequence Work into Verifiable Units

- **When:** multi-step work (sweeps, migrations, runs of similar edits) and when
  stacking commits and PRs.
- Split the work into small units that each end in a state you can check. Do not
  move on until the current unit passes.
- Order delivery so the sequence proves itself: the failing test before the fix,
  the removal before the reshape, the baseline before the change. Each commit
  stands on its own.

### Test Behavior, Not Implementation

- **When:** writing, changing, or keeping a test.
- Assert what users of the code can observe: return values, errors, readable
  state, and effects on outside systems.
- Judge each test with two imagined edits. If you break the behavior and the test
  still passes, it proves nothing. If you change only the internals and the test
  fails, it is tied to the implementation. Keep tests that pass both checks.
- Derive the expected value from the requirement, not from the code under test.

### Explain the Number

- **When:** before you measure, and before you trust, report, or act on a measured
  number.
- Write down the decision the number will change, and the noise floor, before
  you run.
- Ask "why not double?" Name the resource or code path that limits the result,
  from a profile or counters.
- List what else the number could be measuring (errors, cached work, code that
  never ran, noise) and rule out each with evidence.
- Report the run count, the spread, and the limiter with the number.

## Delegation

### Guard the Context Window

- **When:** context is filling up from large outputs, long files, repeated reads,
  or fan-out planning.
- Context overflow degrades reasoning. Send bulk work to subagents and keep only
  summaries in the main thread.
- Size each phase: limit the files it touches and set a turn budget.

## Meta

### Encode Lessons in Structure

- **When:** you write the same instruction a second time, or see a recurring
  correction.
- Encode the rule as a lint, metadata flag, runtime check, or script instead of
  more text.
- If the lesson needs judgment and cannot be encoded, make the instruction more
  prominent and add an example of the failure.
- If a structural fix exists, use only that fix. The instruction is the symptom.
