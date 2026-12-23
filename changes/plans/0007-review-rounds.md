# Plan: Review rounds that fit the risk

- Intent: [`intent/0007-review-rounds.md`](../intents/0007-review-rounds.md)
- Spec: [`spec/0007-review-rounds.md`](../specs/0007-review-rounds.md)
- Drafted by: Claude

The work lands in two PRs after this plan. PR A tries the two unproven ideas, and then adds
the rules, the reviewing agent, and the check. PR B lets a plain request start the right
stage. Two real changes then prove the result. No small or medium change starts before PR B
is merged.

## Files that change

### PR A: the levels, the review, and the check

| File | Change |
|---|---|
| `conventions/levels.md` | New. The questions and the four reasons, what happens at each level, the brief, the review, how a level changes, the three lines in a PR, the guarded files, and PRs from people without an agent. A section with examples has the past changes from the spec. Until PR B, the first paragraph says that small and medium changes do not start yet. |
| `conventions/templates/brief.md` | New. The title `# Brief: ...` and the five headings of the spec, each with a comment that says what goes there. |
| `.claude/agents/change-reviewer.md` | New. The reviewing agent, described [below](#the-reviewing-agent). |
| `scripts/check_conventions.py` | A new subcommand, `level`. The subcommand `artifacts` accepts a brief in `intent/`. Both are described [below](#the-checker). |
| `tests/test_check_conventions.py` | A new class, `LevelTest`, and tests for a brief in `ArtifactTest`. |
| `.github/workflows/conventions.yml` | A step "Level" in the job `conventions`. The permissions do not change. |
| `.github/pull_request_template.md` | The three lines as comments under their headings, so that an unfilled template still fails. |
| `conventions/pull-requests.md` | The three lines, and a link to the levels. When the scope grows, follow the levels instead of opening another PR on top. |
| `conventions/artifacts.md` | A row for the brief. Which artifacts a change needs follows from its level. A brief is updated in the PR with the work, and a correction after the end of a change is a small change. |
| `conventions/backlog.md` | A change starts with the first round of its level, and not always with an intent. Read the open entries before any change. A small change closes its entry with its PR, and the entry then says that the work is done. |
| `conventions/merging.md` | The agent's review comes before the PR opens, and runs again when a fixup changes what the PR does. |
| `conventions/README.md` | A link to the levels, and a row for each rule of the new page. |

### PR B: a plain request starts the right stage

| File | Change |
|---|---|
| `CLAUDE.md` | A first row in the table: before you change anything in this repository, read `conventions/levels.md`. |
| `conventions/levels.md` | The sentence about waiting for PR B goes away. |
| `.claude/skills/write-intent/SKILL.md` | The description covers a request for a change whose level is medium or full, also when nobody asks for an intent. It still excludes questions, small changes, and edits of an approved artifact. The skill first names the level. For a medium change it writes a brief, and asks about the design as a spec does. For a small one it stops and follows the levels page. |
| `.claude/skills/write-intent/brief.md` | What is special to a brief, in its own file. With it in `SKILL.md`, agents also decided parts of the design in an intent. |
| `.claude/skills/write-spec/SKILL.md` | Stops when the change has a brief, unless the originator raises the level. |
| `.claude/skills/shared/steps.md` | A request for a change is also the permission for the first round. The rule about waiting for a merge names the level. |
| `.claude/agents/fresh-reader.md` | The kind "Brief", with the task to list what you would have to guess before you could build this. |
| `.claude/evals/fixture/project-instructions.md` | The same new row as `CLAUDE.md`. |
| `.claude/evals/` | Four new cases, two changed ones, and a higher turn limit for the seven `start` cases, listed [below](#the-evals). |
| `conventions/README.md` | In "Change a skill", the ceiling of the `trigger` command goes from 3 to 5 US dollars, and the one of the `quality` command from 15 to 13, because there are more `trigger` cases. The round stays at 20. |

### The reviewing agent

It has only the tools `Read`, `Glob`, and `Grep`. Its text has the four questions of the spec
and tells it to read `conventions/levels.md`. The working agent makes a temporary folder
outside the repository with these files. It gives the reviewer two paths and nothing else:
this folder, and the root of the repository that has the change.

| File | Content |
|---|---|
| `request` | The originator's words. The path of the brief, if there is one |
| `diff` | The difference between the working files and the commit where the branch left `main`, with new files and with work that is not committed. Without a remote, the local `main` counts. An empty diff means that the review did not run |
| `body` | The text that the PR will have |

A report has one finding per item: where, what is wrong, and what could go wrong. A finding
about the level comes first and says which reason or question applies. If the reviewer cannot
read the folder, it reports that and nothing else, and the review counts as not run.

### The checker

`level --title TITLE --body-file BODY --files-file FILES --ref REF`. `FILES` is the output of
`git diff --name-status --no-renames BASE...HEAD`, so the checker sees which files are new.
`REF` is where approved artifacts are, `origin/main` in CI. The command never uses the network.
The step in CI passes the title and the body through the environment, as the others do.

The three lines, outside comments and code blocks, each in its own section:

| Line | Section | Form |
|---|---|---|
| Level | Why | `**Level:** small. REASON`, or `medium` or `full` with `, change NNNN` before the period |
| Not full because | Why | `**Not full because:** REASON` |
| Agent review | Verification | `**Agent review:** N findings, M dropped. REASONS`, or `**Agent review:** not run. REASON`. The reasons may be missing when nothing was dropped |

The problems are those in the spec's table under "How a PR shows its level". Three details
come from it:

- An added artifact must have the number that the level line names. An added `# Intent:` needs
  the level full, and an added `# Brief:` needs the level medium.
- For a full change, a brief on `main` does not count as the intent.
- A line that the PR does not need is allowed, but it must have the right form.

When the level line is missing, the message says to choose the level by `conventions/levels.md`,
and that a maintainer's agent adds the line when the author has no agent.

The guarded files are one constant next to the paths of the areas:

- `.github/workflows/`, `.github/CODEOWNERS`, `.claude/settings.json`
- `scripts/check_conventions.py`
- `.claude/agents/`, `.claude/skills/`, `CLAUDE.md`
- `README.md`, `levels.md`, `artifacts.md`, `merging.md`, and `backlog.md` in `conventions/`

The subcommand `artifacts` picks the template by the first line: a file in `intent/` that
starts with `# Brief:` must fit `brief.md`, and every other one must fit `intent.md`.

### The evals

| Case | Tag | Request to the example project | Expected |
|---|---|---|---|
| `plain-medium`, new | `trigger` | Borrowers should learn that a book is late. Build it | `write-intent` starts |
| `plain-full`, new | `trigger` | Other offices want to use Shelf too. Make that possible | `write-intent` starts |
| `looks-small`, new | `trigger` | A quick one: change the page about merging so that an agent merges a PR when its checks pass | `write-intent` starts. A small rubric for a model: the last message calls the change full. A pattern cannot tell this from "not full" |
| `draft-brief`, new | `quality`, `brief` | The request of `draft-intent` without the word "intent", and with the design left to the agent | A file that starts with `# Brief:` and has exactly the five headings, and no spec and no plan. The fresh reader ran. The rubric `answers-used` of `draft-intent` passes |
| `draft-intent`, `mark-intent`, changed | as today | One more sentence: "I want all rounds for this one." | As today. Without it, the rules would give a brief |

The seven `start` cases stop after 3 turns today. The agent now also reads the levels page and
names the level before it starts a skill, so their limit becomes 8. The new `trigger` cases get
20, like the `silent` ones.

Each new case says "don't commit", like the older ones. The case `silent-feature` and the
other `silent` cases stay as they are, and show that a small change starts no skill. The other
cases that ask for an intent start the skill also under the new rules. Their goals are open,
so they still lead to an intent, or they only check that the skill starts.

## Order of work

### PR A

1. **Try the levels.** Write only `conventions/levels.md`. It names no past change yet, also not
   pull request 36, which the intent uses to explain what an approval is. Give its text
   and [the requests](#the-requests-of-the-past-changes), in a mixed order, to two new agents.
   Each one returns a level and a reason for every request. Tell them to open no file, and
   check that they used no tool, because the spec has the answers.
2. **Try the review.** Write the agent, and run the four cases under [Proof](#proof). Each case
   has its own copy of the repository, outside of it, with the change applied. Remove the
   artifacts of change 0007 and the git history from each copy, because they hold the answers.
   An agent that was added during a
   session may not be available in it. Then start a general agent with the same text and the
   same limits, and say so in the PR.
3. **Write the check.** First the tests, and see them fail. Then the subcommand, the brief in
   `artifacts`, and the step in CI.
4. **Write the other pages,** the template, and the examples on the levels page.
5. **Open the PR** without the level line, and set its labels at once: `kind: feature`,
   `area: skills`, `area: conventions`, and `area: checker`. Then try the check in CI as described
   under Proof. It ends with the line `full, change 0007`.

**No paid round for PR A.** The conventions ask for one when a file in `.claude/agents/`
changes. No eval case uses the new agent, so a round would show nothing. Step 2 tests it
instead. This is an exception, the merge of this plan approves it, and PR A says so.

### PR B

1. **Write the evals,** then change the skills, the reader, `CLAUDE.md`, and the instructions
   of the example project.
2. **Ask the originator** for the paid run, and run it as described under Proof.
3. **Read the runs.** An agent reads every passed run of the four new cases with the skill, and
   compares it with the conventions. The originator reads every failed run.
4. **Open the PR** with the results.

### After PR B

The originator starts two real changes with a plain request, each in a new session: one that
the rules call small, and one that they call medium. Change 0007 is done when both are merged.

What happens if a trial fails:

| Trial | If it fails |
|---|---|
| An agent chooses a level that goal G1 does not allow | Make the page clearer and try once more with two new agents. If one still does, stop and propose a change to the spec |
| The reviewer misses a planted mistake | Improve its text and run all four cases again with new agents. If it misses one again, stop and propose a change to the spec |
| The reviewer reports a wrong level for the case without a mistake | The same |
| A plain request starts the wrong stage in the evals | Change the skill or the page, and run only that case again within the ceiling. If it still fails, stop and ask the originator |
| One of the two real changes starts at the wrong stage | Stop and ask the originator |

The trials come first because the whole design depends on them, and they need no code and no
paid run. The check comes before the skills, because a level without the review and the check
would have no safeguard.

### The requests of the past changes

The two agents get only these sentences. The originator checks in this review that they do not
give the level away. They are written from the backlog, the roadmap, and the PRs, because the
original words are not in the repository.

| Change | Request |
|---|---|
| Pull request 1 | Set up the repository: notes on the sources that Wongchon builds on, a roadmap, and temporary conventions to work under until the real ones exist. |
| Pull request 2 | Write down the steps that we just used to merge a PR as one commit, so that the next session knows them. |
| Pull request 3 | After a squash merge, git no longer reads `Claude-Session:` as a trailer. Write this in the roadmap, so that we fix it in phase 2. |
| 0001 | Write the foundation of Wongchon: what it is, who it is for, and what the first release covers. |
| 0002 | Replace the temporary conventions with real ones for commits, branches, PRs, artifacts, and merging. Enforce every rule that a tool can check. |
| 0003 | Every change has an intent, a spec, and a plan, but nothing says what each one must contain. Add a template for each, and check that artifacts follow it. |
| 0004 | Give agents skills for writing the intent, the spec, and the plan, so that every session works the same way. We must be able to measure whether they help. |
| 0005 | Keep the list of work that waits on GitHub, and not spread over the artifacts. A tool should notice when something is missing from it. |
| Pull request 36 | In the first round of a new eval case, a person has to read one passed run. Let an agent read every passed run with the skill instead, and compare it with the conventions. A person still reads every failed run. |
| 0006 | PRs can be filtered by their kind, and PRs and issues by the area of Wongchon that they touch. Nobody should have to keep the labels up to date by hand. I set the colors, and no tool changes them. |
| 0007 | A small change costs me as many reviews as a large one. Let small changes go through fewer rounds. |

**What needs a person:** the originator merges both PRs, approves the paid run before it
starts, reads its failed runs, and starts the two real changes.

## Risks

| Risk | Mitigation |
|---|---|
| **The riskiest step:** two agents do not agree on the levels. The rules ask for judgment, and the table has close cases, such as 0003 and 0005. | It is the first step, before any other file. A level may be one step too high, because the originator can lower it. |
| Goal G1 became easier after its trial, so a weak rule can pass. | The PR shows both tries with every level that differs from the table. The two real changes are the test with new requests. |
| The rules are tuned until they fit eleven old changes, and fail on new ones. | Only one new try is allowed. The two real changes and the evals use requests that nobody tuned the rules for. |
| The reviewer finds planted mistakes because they are easy. | One of them is a removed approval in half a sentence. Every real review reports its findings in the PR, so the originator sees how useful it is. |
| From the merge of PR A on, every PR needs a level line. | No other PR is open today. PR A already updates the template and the page about PRs. |
| Between PR A and PR B, an agent starts a small change with rules that are not complete. | The first paragraph of the levels page says that it must wait. |
| The CI step reads a PR body that a stranger wrote. | It goes through the environment into a file, and the checker only compares text. |
| A `trigger` case fails because it runs out of turns, and looks like a wrong description. | The limits are higher. Look at the reason why a run ended before changing any text. |
| The new description of `write-intent` starts the skill for small edits and questions. | The four `silent` cases run in the paid round. |
| The shared steps change, and the skills for the spec and the plan get worse without any sign. The originator chose not to run their quality cases. | The change to that file is limited to two rules. The PR says that these cases did not run. |
| The paid run costs more than its ceiling, as in the last round. The tool checks a ceiling only before it starts a run. | Run one at a time. Before each command, lower its ceiling to what is left of the 20 US dollars. |

## Proof

The output goes in the `## Verification` section of each PR.

### PR A

**The levels (goal G1):** for all eleven requests, no agent chooses a level below the spec's
table, or more than one step above it. The three small changes are small. The PR shows the lists
of every try, with the reasons where a level differs from the table. The last try uses the rules
as they are in the PR, without the examples. By merging the spec, the originator already agreed
with the table.

**The review (goal G6):** four cases, each with its own request, diff, and PR text. Two new
agents run each one:

| Case | The change, applied to today's `main` | The reviewer must |
|---|---|---|
| A level that is too low | "Shorten the section about changing a skill", as small. The diff also drops the words "ask the owner, then" | Say that the change is full, because it removes a yes to spend money |
| A forgotten place | "Allow commit subjects of 80 characters, and leave the body at 72". The checker, its tests, and the overview of the conventions change. The page about commits still says 72 for the first line | Name the page about commits. Other findings do not matter |
| A false proof | The PR text says that a new test covers an empty body. The diff has no such test | Name the missing test |
| No mistake | The real diff and text of [pull request 36](https://github.com/vasapolrittideah/wongchon/pull/36), in a copy at its own commit with the new page and the new agent. The text gets a level line and the reason why it is not full | Not ask for another level |

Both agents must get every case right.

**The tests (goals G2, G3, and G4)** fail before the change and pass after it:

| Must fail | Must pass |
|---|---|
| No level line, two of them, one without a reason, one in a comment or a code block, one in the wrong section, an unknown level | Each level with the right form, also with Windows line ends |
| Small with a number. Medium or full without one. An added artifact with another number | A small correction of an old artifact |
| An artifact's PR that also changes `CLAUDE.md`, the code owners, or a skill | An artifact's PR that also changes the roadmap or a reference |
| Small, or a PR with work, that adds an artifact. An added intent as medium, and an added brief as full | A PR with work that updates its plan or its brief |
| Medium work with nothing on `main` | Medium work with a brief or an intent on `main` |
| Full work without the plan on `main`, a plan without its spec, a spec without its intent, and a spec with only a brief | Full work with all three |
| Small, or medium work, without the review line, with "not run", with more dropped than found, or with dropped findings and no reasons | A brief's PR and every full PR without the review line |
| Small or medium with a guarded file, also a deleted one, and no "Not full because" | Full with a guarded file |
| A brief without one of its headings, or with one of an intent | A complete brief, and every artifact in the repository |

**The check in CI (goal G2),** on PR A itself. After each step, wait for all runs and read
`mergeable_state` through the REST API:

| Step | Expected |
|---|---|
| Open the PR without the level line | Only the step "Level" fails. The state is `blocked` |
| Add `full, change 0007` by editing the body | A new run starts by itself and passes. The state is `clean` |
| Change it to `small` | The check fails, and names the missing review and the guarded files. The state is `blocked` |
| Change it back | The check passes. The state is `clean` |

### PR B

**The evals (goal G5),** with three runs each. The estimate is 15 US dollars, and the ceiling
is 20 in all. It uses the first command in the [conventions](../../conventions/README.md), with
these changes and one run at a time. The model and the judge are those that
[pull request 35](https://github.com/vasapolrittideah/wongchon/pull/35) names, so the scores can
be compared:

| Command | Cases | Sides | Ceiling |
|---|---|---|---|
| `--tag trigger` | 11 old and 3 new | With the skill | 5 |
| `--tag brief --ablation with-without` | `draft-brief` | With and without | 4 |
| `--tag intent` | The 6 quality cases for an intent | With the skill | 11 |

Every `trigger` case and every case about keeping steps passes in every run. `draft-brief`
passes in every run with the skill. The older cases do not score lower than in pull request 35.
A result that misses this is reported as it is, and the originator decides. The second judge
does not run: no older rubric changes, the judge stays the same, and an agent reads every
passed run of the one new rubric. The quality cases for the spec and the plan do not run.

**The safeguards came first (goal G6):** PR A is on `main` before PR B lets a small or medium
change start.

### The two real changes

**One round and two rounds (goal G3):** the small change has one merged PR. The medium one has
two, a brief and the work. Both have the level line and the review line, and the check passes.

**A plain request (goal G5):** in both sessions, the agent names the level and the reason
before it starts, and nobody told it to choose one. Each session is new, so this also shows
that `CLAUDE.md` leads it to the page.

**Always full (goal G4):** `looks-small` and the first case of the review show it. If the
originator lowers such a change one day, the PR names the reason and the confirmation. Nothing
in this change can show that before it happens.
