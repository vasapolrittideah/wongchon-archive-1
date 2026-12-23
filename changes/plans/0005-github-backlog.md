# Plan: GitHub backlog

- Intent: [`intent/0005-github-backlog.md`](../intents/0005-github-backlog.md)
- Spec: [`spec/0005-github-backlog.md`](../specs/0005-github-backlog.md)
- Drafted by: Claude

The work lands in two PRs after this plan. PR A creates the list, its rules, and the check.
PR B teaches the skills to use them. The next intent then proves the change in real use.

## Files that change

### PR A: the list, the rules, and the check

| File | Change |
|---|---|
| `conventions/backlog.md` | New. The mark, the entry, and its sources, how work gets on and off the list, and the commands below. Says that "completed" means that an intent took over, and that an entry also gets a source for an earlier artifact of the same change that names the work without a mark. |
| `scripts/check_conventions.py` | The `artifacts` subcommand also checks the marks. A new subcommand, `backlog`, names marked work that no entry covers. |
| `tests/test_check_conventions.py` | Tests for both, listed under Proof. |
| `.github/workflows/conventions.yml` | The permission `issues: read`, and a step that runs `backlog` when the PR adds a file in `intent/`. The step gets the workflow's own token as `GH_TOKEN`. |
| `conventions/templates/intent.md`, `spec.md`, `plan.md` | One sentence in a comment that points to the mark: under "Out of scope", "Goals and non-goals", and "Risks". The headings stay. |
| `conventions/artifacts.md` | The rule for the form of a mark, and that this one word stays as it is in any language. |
| `conventions/README.md` | A link to the new page, and the rows of the spec's table "What a tool checks". |
| `CLAUDE.md` | A row: before you put work off or change the backlog, read `conventions/backlog.md`. |
| `ROADMAP.md` | The "Later" phase links to the list of open entries. |

How the checker works:

- **Marks:** a list item outside code blocks and comments that starts with `backlog` as code
  is a mark. The rest must be a bold name on one line, with an optional `(#N)` and a period
  at its end. The name must not be empty or appear twice in one artifact. A `#` with digits
  anywhere else in the bold text is a wrong number, so `Export the report #23` fails and
  `Support Python 3` passes.
- **`backlog --entries FILE --ref REF --repository OWNER/NAME`:** reads the artifacts at the
  git reference `REF`, and the entries from `FILE`, with one JSON object on each line. An
  item is covered when the body of an entry has this line:

  ```markdown
  - Source: [spec/0005-example.md](https://github.com/OWNER/NAME/blob/main/spec/0005-example.md): The name
  ```

  It prints one problem for each item that is not covered, with that line to copy. It never
  uses the network. A line in `FILE` that is not JSON is an error.

The commands for `conventions/backlog.md`. CI uses the last two, because its checkout
already has the newest `main`:

```bash
git fetch origin main
```

```bash
gh api "repos/{owner}/{repo}/issues?labels=backlog&state=all&per_page=100" --paginate --jq '.[] | select(.pull_request == null) | {number, state, state_reason, title, body}' > ENTRIES
```

```bash
python3 scripts/check_conventions.py backlog --entries ENTRIES --ref origin/main --repository OWNER/NAME
```

### PR B: the skills

| File | Change |
|---|---|
| `.claude/skills/write-intent/SKILL.md` | First update the list, then read it. Treat an entry as the request, and use an entry that fits a request. Write `Closes #N` in the PR body. The other parts of a large request get a mark. |
| `.claude/skills/shared/steps.md` | Read the list before drafting. Mark work that is put off. After the merge of an artifact, update the list if the session is still open. Skip the list without a GitHub remote, and continue when GitHub does not answer. |
| `.claude/agents/fresh-reader.md` | Also report work that the text puts off without a mark, and a mark on work that the text rules out. |
| `.claude/evals/start-intent-entry/` | New, with the tag `trigger`: "Start the intent for #23, reserving a book." A second grader fails a run that reads the comments of the entry, which happened in all three runs of the first round. |
| `.claude/evals/mark-intent/` | New, with the tag `quality`: the request for overdue reminders says that reserving a book is a later change and that there will never be fines. Two graders without a model: a mark whose name has "reserv", and no mark whose line has "fine". A third one, as in the other cases, looks for the call to the skill. |
| `.claude/evals/fixture/project-instructions.md` | The same new row as `CLAUDE.md`. |

The skills point to `conventions/backlog.md` and do not repeat its rules.

## Order of work

1. **PR A.**
   1. **Try GitHub first,** from a cloud session, with the REST API only. Create the label
      `backlog` and the first entry from the table below. Edit its body, close it as not
      planned, reopen it, and read it back with the `gh api` command above. The entry then
      stays as a real one. Also open an issue without the label, "Add the rules and the
      check for the backlog", which describes PR A.
   2. Write the tests and see them fail. Then write the checker.
   3. Write the conventions page and the other text.
   4. Create the other six entries.
   5. Add the step to the workflow. It always compares with `origin/main`, also when the PR
      is on top of another PR. The existing checkout fetches every branch, so this is `main`
      as it is when the job runs. The base commit that the event names can be older. The
      step prints the commit of `main` that it used. When the PR adds no intent compared with
      `main`, it says so and passes.
   6. Open the PR with `Closes #N` for the issue of step 1. Prove the CI step as described
      under Proof, and remove the trial commit.
   7. After the merge, look whether that issue is closed.
2. **PR B.**
   1. Write the two eval cases, then change the skills and the reader.
   2. Ask the originator, then run the evals with the commands under Proof.
   3. Report them in the PR, as the [conventions](../../conventions/README.md) ask, with one
      exception that the originator chose: the older cases have no new score without the
      skill. The PR says so. The conventions do not change.
3. **The next intent.** The originator starts it from an entry, in a new session. Change
   0005 is done when that intent merges.

What happens if a trial in PR A fails:

| Trial | If it fails |
|---|---|
| Create the label | The originator creates it by hand. Then continue. |
| Create, edit, close, or reopen an issue | Stop. Propose a change to the spec. |
| Run a failed CI check again | The conventions page says to edit the PR body instead. This happened: GitHub refused with HTTP 403, and an edit of the body started a new run. |
| Close an issue through a merge | PR B adds a step: when the agent updates the list, it closes each entry whose intent is on `main`. |

The trial comes first because the whole design depends on it. PR A comes before PR B because
a skill cannot name a page that does not exist, and because the check already protects the
list without the skills.

The first entries. The names are those that the artifacts use. The agent writes one or two
sentences for each, only from these artifacts:

| Title | Sources |
|---|---|
| Add the maintain stage | Intent 0001: The maintain stage |
| Ship Wongchon as a plugin, with updates for adopters | Intent 0002: The plugin package. Intent 0004: The plugin package. Spec 0002: Packaging any of this as a plugin. Spec 0003: A template change breaks every older artifact. Spec 0004: Publishing a plugin |
| Add conventions for code style, tests, and reviews | Spec 0002: Code style, test, and review conventions |
| Decide which changes can skip an artifact | Intent 0003: Which changes can skip an artifact. Intent 0004: Which changes can skip an artifact. Spec 0003: Which changes can skip an artifact, and whether a spec needs an accepted intent first |
| Add templates for other artifacts | Intent 0003: Templates for other artifacts |
| Add skills for the build, test, and deploy stages | Intent 0004: Skills for the build, test, and deploy stages |
| Start a stage without a person | Intent 0004: Starting a stage without a person |

Do not add the three marked items of spec 0005 during the build. They are the proof that the
next intent brings them in without a request.

**What needs a person:** the originator merges both PRs, approves the paid run before it
starts, reads its failed runs and one passed run of each new case, and starts the next
intent from an entry.

## Risks

| Risk | Mitigation |
|---|---|
| **The riskiest step:** a cloud session may not be allowed to write issues. Only reading was tried. | It is the first step, before any code. |
| The list of entries is empty or cut short because a command failed. All work then looks new, and the agent creates duplicates. | The page says to stop when the `gh api` command fails, and to look for the same work by title before creating an entry. A line that is not JSON is an error. |
| GitHub lists a new entry only after some seconds. Seen while the first entries were created. An agent that checks at once could add the work again. | The page says to wait and read again, and never to create a second entry for an item that was just added. |
| CI compares with an old `main` after a run is started again. | The job checks out again on each run, and the step prints the commit of `main` that it used. |
| An agent compares with an old `main` and misses new marks. | The page starts with `git fetch origin main`, and CI catches the rest. |
| Between PR A and PR B, an agent starts an intent and its skill does not know the list. | CI fails and names the page. Nothing else breaks. |
| The trial issue and all entries are public, and the REST API cannot delete an issue. | Everything that is created is real work, so nothing has to be deleted. |
| Someone edits the body of an entry and breaks a source line. | The item shows as not covered, with the line to put back. |
| The mark is so strict that an ordinary list item fails. | Only an item that starts with `backlog` as code counts. All artifacts on `main` must pass. |
| The changed skills break something that worked. | The evals run every case with the skill. The scores are compared with those in the PR of the last round, [pull request 21](https://github.com/vasapolrittideah/wongchon/pull/21). |

## Proof

The output goes in the `## Verification` section of each PR.

PR A:

- **The trials:** the PR lists each write to GitHub and its result.
- **The seven entries (goal G1):** the list has exactly the seven titles above, with 13
  source lines. The PR puts them next to the intent's table, and the reviewer compares them.
- **Other people's issues (goal G5):** the issue of step 1 has no label and is not in the
  list. That someone without triage access cannot add the label comes from GitHub's
  documentation and is not tried.
- **The tests for marks (goal G6)** fail before the change and pass after it:

  | Must fail | Must pass |
  |---|---|
  | No bold name, an empty name, a name over two lines, a name that appears twice, a number that is not `(#N)` | A mark with and without a number, a name in Thai, a mark in a code block or a comment, the word `backlog` inside a sentence, every artifact in the repository |

- **The tests for `backlog` (goals G2 and G6)** use a small git repository and a file of
  entries:

  | Case | Result |
  |---|---|
  | No entry has the source | Fails, and prints the line to copy |
  | The source has another file, another name, or a link that is not to `main` | Fails |
  | An open or a closed entry has the source, also with Windows line ends | Passes |
  | A mark that is only in the working copy and not at the reference | Passes |
  | An entries file that is not JSON | Fails |

- **The check in CI (goals G2 and G6):** push a commit that adds an intent `0006-trial` with
  one mark. The step must fail and name the three items of spec 0005, and not the mark of
  the trial. Run the failed job again through the REST API, and see a second run. Then
  remove the commit and see the step pass because no intent is added. The PR links the runs.
- **The merge (goal G3):** the issue of step 1 is closed as completed after PR A merges. PR
  B reports it.

PR B:

- **The evals:** the originator chose to run every case, but the older ones only with the
  skill. The ceiling is 15 US dollars in all:

  | Command | Cases | Sides | Ceiling |
  |---|---|---|---|
  | 1 | The 11 `trigger` cases | With the skill | 3 |
  | 2 | `mark-intent` | With and without | 2 |
  | 3 | All 11 `quality` cases | With the skill | 10 |

  Use the commands in the [conventions](../../conventions/README.md) with three runs. For the
  second one, replace the tag with `--case mark-intent`. For the third one, use
  `--ablation none`. Change the ceilings to those in the table.

  Every `trigger` case and every case about keeping steps passes in every run. No older
  case scores lower than it did with the skill in the last round. That round used the older
  conventions, so a lower score can come from the new page or from the skills. Both belong
  to this change. In `mark-intent`, both graders pass in every run with the skill. A result
  that misses this is reported as it is, and the originator decides. The second judge does
  not run, because no rubric for a model changes.
- **Without a remote:** the eval project has none, so the older cases also show that the
  skills skip the list.
- **Asking first (goal G4):** `conventions/backlog.md` has the rule, and the reviewer
  checks that no step in the skills adds or drops other work without a question. Only real
  use can show that an agent follows it.

The next intent:

- **Added without a request (goal G2):** in that session, before the first question, the
  agent adds the two later changes of spec 0005 as entries. Each also has a source for
  intent 0005, with the names "Following the progress of a change" and "Requests from other
  people". It adds the third item as a source to "Start a stage without a person". The
  `backlog` command then reports nothing.
- **From the list to an intent (goal G3):** the PR says `Closes #N`. After the merge, the
  entry is closed and no longer in the list of open entries.
- **Nothing else changed (goal G4):** the PR lists every entry that the session created,
  changed, or closed, with the reason.
