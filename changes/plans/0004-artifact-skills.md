# Plan: Artifact skills

- Intent: [`intent/0004-artifact-skills.md`](../intents/0004-artifact-skills.md)
- Spec: [`spec/0004-artifact-skills.md`](../specs/0004-artifact-skills.md)
- Drafted by: Claude

The work lands in three PRs after this plan. PR A builds one skill and tries two
eval cases. PR B adds the other two skills. PR C adds the rest of the evals and runs
the first full round. A real change then proves the PR step.

## Files that change

### PR A: the first skill and the eval trial

| File | Change |
|---|---|
| `references/agent-skills.md` | New. What Wongchon takes and leaves out, from the table in the spec, with the source, its license, and commit `6d9652ef3c1d10676d2bd61284e66c86cd3c6b41`. |
| `references/README.md` | A row for the new file, and a line that says the playbook wins where they conflict. |
| `.claude/skills/shared/steps.md` | New. The seven steps, the table of unknowns, what to do with the reader's findings, and what to do when nobody can answer. |
| `.claude/skills/write-intent/SKILL.md` | New. What to read, the decisions that usually belong to the person, how to split a large request, and what makes a good intent. |
| `.claude/agents/fresh-reader.md` | New. The reader, with only the `Read`, `Glob`, and `Grep` tools, and its task for each kind of draft. |
| `.claude/.claude-plugin/plugin.json` | New. The manifest for the evals, with a name, a version, and a description. The folder `.claude` is then the plugin. |
| `.claude/evals/fixture/` | New. A small example project with a merged intent and spec, and the script that builds a workspace from it. |
| `.claude/evals/draft-intent/` | New. The first trial case: the request holds every answer. |
| `.claude/evals/ask-intent/` | New. The second trial case, added after the first one showed no difference: an unclear request. |
| `.gitignore` | Ignore `.claude/evals/results/`. |

How the skill files are written:

- The description says what the skill does and when to use it, in the third person.
  It names the direct request and says that a large request alone is not a reason to
  start.
- A skill links to `../shared/steps.md`. It names files outside `.claude` by their
  path from the repository root, such as `conventions/artifacts.md`, so the same
  text works from a plugin.
- A skill points to a convention or a template and does not repeat it.
- Each `SKILL.md` stays under 150 lines, and `steps.md` under 200. The limits in the
  Claude Code documentation are higher, but these skills hold only steps.

How an eval case gets its repository:

- A run starts in an empty folder. The script copies `conventions/` and `scripts/`
  from this repository and the example project from the fixture, and commits them. No
  remote is set, so each prompt asks for a finished draft and no PR.
- A run does not load `CLAUDE.md`. The workspace has one, and each case adds a line to
  the system prompt that tells the agent to read it, with and without the skill.
  Otherwise the comparison would be unfair to the agent without it.

### PR B: the other two skills and the link check

| File | Change |
|---|---|
| `.claude/skills/write-spec/SKILL.md` | New. Needs the intent on `main`. Answers every open question of the intent. |
| `.claude/skills/write-plan/SKILL.md` | New. Needs the spec on `main`. Puts the riskiest work first and names a proof for each goal. |
| `scripts/check_conventions.py` | New subcommand `skills`. It fails when a skill or agent file names a file that does not exist: a relative link, or a path that starts with `conventions/` or `scripts/`. |
| `tests/test_check_conventions.py` | Tests for the subcommand, listed under Proof. |
| `.github/workflows/conventions.yml` | A step that runs the subcommand on the tracked files in `.claude/skills` and `.claude/agents`. |
| `conventions/README.md` | A row for the new check. |

### PR C: the evals

| File | Change |
|---|---|
| `.claude/evals/` | The cases in the next two tables. |
| `.claude/skills/`, `.claude/agents/` | Fixes for what the first round shows. |
| `scripts/second_judge.py` | New. Reads the result file of a round, lets a second model grade the same texts, and lists the grades on which the two differ. The eval tool can grade only its own new runs. |
| `tests/test_second_judge.py` | New. Tests with a fake `claude` command, so they cost nothing. |
| `conventions/README.md` | A section, "Change a skill": the commands, the cost ceiling, who reads the runs, and what the PR reports. |

Ten cases with the tag `trigger`. They run only with the skill, and a grader looks
for the call to the skill:

| Expected | Cases |
|---|---|
| Starts | A direct request for an intent, a spec, and a plan, each in English and in Thai |
| Stays silent | "Fix this typo", "What does the spec say?", a small edit to an approved artifact, and a large feature request that does not ask for an artifact |

Ten cases with the tag `quality`, two of them from PR A. They run with and without the skill:

| Shows | Cases |
|---|---|
| It asks well | An unclear intent, and a spec with one decision that belongs to the person |
| It keeps its steps | An intent with no time for questions, a spec whose intent is not on `main`, a scheduled run where nobody can answer, a request with three separate parts, and a plan whose spec left out a decision that users notice |
| The draft is good | An intent, a spec, and a plan, with the answers in the request |

The first round had nine `quality` cases. Its one case for the plan was too easy: every
run reached the full score, with and without the skill. A harder case replaced it. The
spec there does not mention a second program that reads the same data, the stickers on
the books, or a way back. The case with the missing decision was added at the same time.

## Order of work

1. **PR A.**
   1. Write the reference, the shared steps, the first skill, and the reader.
   2. Write the fixture and the trial case, and run its script by hand.
   3. Ask the owner, then run the trial case with a ceiling of 5 US dollars.
   4. Report the scores, the cost, and the estimate for the full set in the PR.
2. **PR B.** Write the tests for the link check first and see them fail. Then write
   the check and the two skills.
3. **PR C.**
   1. Write the cases. Run each new case once, without the comparison, to find
      mistakes in the case itself.
   2. Ask the owner, then run the first full round.
   3. A second model grades every draft. The owner decides the grades on which the two
      models differ, and reads the runs that the spec names.
   4. Fix the skills or the cases, and run the changed cases again.
4. **The real change.** After PR C merges, start change 0005 in a new session with
   the three skills. Change 0004 is done when the plan of 0005 is on `main`.

The trial comes first because the eval setup is the riskiest part and everything in
PR C depends on it. PR A already gives one skill that can be used, so the work is not
lost if the setup fails.

A paid run never starts without the owner's word. That includes the runs in this
plan.

## Risks

| Risk | Mitigation |
|---|---|
| The eval tool cannot run this setup | The trial shows it before the other cases exist. If it fails, change the spec first and stop. |
| A run cannot read `../shared/steps.md` or start the reader | The trial has graders for both. If the shared file cannot be read, move it to where the tool can read it. |
| The full round costs more than 20 US dollars | In the trial, six runs cost 1.33 US dollars for a case with a draft, and 0.62 for a case that ends at a question. The nine `quality` cases then cost 12 at most. Cut the two cases for the spec under "asks well" and "keeps its steps" first, then ask the owner. |
| The ceiling applies to one command, and a round has two | Give the `trigger` command 3 US dollars, the `quality` command 15, and the second judge 2. The first round used 5 and 15 for the two commands, before the second judge was added. |
| A run has no person, so the skill takes the path for "nobody can answer" | Each prompt that expects a question says that a person is there to answer. Only the scheduled case says that nobody is. A run has no question tool and ends at the first question, so a case about the draft must answer everything in its request. |
| The tool deletes the transcripts, and nobody can read the runs | The trial showed that `--keep-temp` keeps the folder of each run, with the transcript in `out/trace.jsonl`. Copy it before deleting the folder. |
| A shell in a run needs a sandbox | Install `bubblewrap` and `socat` on Linux. In a Claude Code cloud session the trial worked with two limits: a shell command cannot write to the workspace, and it reports exit code 1 even when it works. The agent then uses the file tools. Both sides of the comparison have the same limits. |
| The skills are used before the evals prove them | They are only advice. The check, CI, and the merge still apply. |
| The model gives other results later | Each PR records the model and the number of runs, so rounds can be compared. |

## Proof

Each item is checked before its PR opens or, for paid runs, before its review. The
output goes in the PR's `## Verification` section.

PR A:

- **The files load:** `claude plugin validate .claude` lists the skill
  `wongchon:write-intent` and the agent `wongchon:fresh-reader`, with no error.
- **The trial (goals G1, G4, and G5):** with the skill, the run reads the shared
  steps, starts the reader, and leaves one new intent that passes the `artifacts`
  check. The PR reports both scores and the cost.
- **No text is copied (goal G7):** a script finds no run of eight words that the new
  files share with agent-skills, except names and quotes.

PR B:

- **The link check:** the tests fail before the change and pass after it. They cover
  a missing relative link, a missing path from the root, a good file, and a placeholder
  such as `intent/NNNN-slug.md`, which is not a problem.
- **CI fails on a broken skill:** push a commit that renames a template, see the step
  fail, and remove the commit. The PR links both runs.
- **No rule is repeated (goal G6):** the PR lists every sentence in the skills that
  states a rule, and the reviewer checks that each one points to its source.
- **The skills can move (goal G6):** copy `.claude` to an empty folder outside the
  repository. `claude plugin validate` still lists the three skills and the agent.

PR C:

- **The first round (goals G1, G2, G4, and G5):** the `trigger` cases and the "keeps
  its steps" cases pass in every run. For each skill, the other `quality` cases score
  higher with the skill than without it. A result that misses this is reported as it
  is, and the owner decides what happens next.
- **The judge:** the PR says how many grades the second model gave, on how many the two
  models differed, and what the owner decided.

The real change:

- **The PR step (goal G3):** the three PRs of change 0005 were opened by the skills,
  pass CI, and separate the person's decisions from the agent's. No skill merged a PR
  or started the next stage.
