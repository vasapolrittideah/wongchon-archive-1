# Spec: GitHub backlog

- Intent: [`intent/0005-github-backlog.md`](../intents/0005-github-backlog.md)
- Drafted by: Claude

## Context and scope

The accepted intent asks for one list of waiting work on GitHub, which the agent keeps up
to date. This spec chooses where the list lives, how work gets on it and off it, and what
a tool checks. It answers the intent's nine open questions.

These facts about GitHub shape the design. They come from its documentation, read on
2026-12-22:

- Anyone can open an issue in a public repository. Only people with triage access or more
  can put a label on it, and a label that anyone else sends is dropped
  ([roles](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization),
  [REST API](https://docs.github.com/en/rest/issues/issues)).
- A PR whose body says `Closes #N` is linked to issue N while the PR is open. Merging the
  PR into the default branch closes the issue
  ([linking](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)).
- An issue can be closed as "completed", "not planned", or "duplicate".

A cloud session can use GitHub only through the REST API, so everything that the agent does
here must work with it.

**Not tried yet:** the plan tries these first.

| Step | If it fails |
|---|---|
| Create a label from a cloud session | The originator creates it once by hand |
| Create, edit, close, and reopen an issue from a cloud session | The design does not work. Stop and change this spec |
| Close an issue through a merge in this repository | The agent closes the entry when it next updates the list |
| Run a failed CI check again from a cloud session | Edit the PR body, which starts CI again |

## Goals and non-goals

Goals, from the intent:

- G1. The seven pieces of work in the intent's table are in the list, once each, with
  links to the artifacts that the table names.
- G2. The agent adds work that a merged artifact puts off, and nobody has to ask for it.
  The list is up to date before the next intent starts.
- G3. An intent can start from the list, and the work leaves the list when that intent
  merges.
- G4. Without a yes from the originator, the agent adds nothing that no merged artifact
  puts off, and it drops nothing.
- G5. The originator can tell the list from what other people open on GitHub.
- G6. A tool checks what a machine can judge about the list.

Non-goals:

- `backlog` **Follow the progress of a change.** Stages, reviews, milestones, and projects,
  as the intent says.
- `backlog` **Accept requests from other people.** A way to send an idea or a bug, and to
  accept it, as the intent says.
- `backlog` **Start a change without a person.** It is one of the seven pieces, so it shares
  their entry.
- An order or a priority in the list. Nothing is planned for it.
- Marking old artifacts. The seven known pieces go into the list once, during the build.

## Design

### The list is the open issues with one label

Each piece of waiting work is one GitHub issue with the label `backlog`. This page calls
it an entry. The list is every open entry, so one link shows it.

The label is the border of the list. Other people can open issues, but they cannot add
the label, so what they open stays outside. The agent never puts the label on an issue that
someone else opened. No other label is needed.

An entry has:

- **a title** that names the work,
- **one or two sentences** that say what the work is, without a design, and
- **its sources:** one line for each artifact that put the work off, with a link to the file
  on `main` and the name that the artifact gives the work. Work that comes from no artifact
  has a note that the originator asked for it.

The line for a source has one fixed form, because a tool reads it. The tool prints the line
for each piece of work that is missing, and the agent copies it:

```markdown
- Source: [intent/0006-example.md](LINK TO THE FILE ON MAIN): Export the report
```

Entries are in the language of the artifacts.

### An artifact marks the work that it puts off

An intent, a spec, or a plan marks such work with a list item that starts with the name of
the label, as code, and then names the work in bold:

```markdown
- `backlog` **Send reminders by text message.** Why it waits.
- `backlog` **Export the report (#23).** Why it waits.
```

The name is the bold text without the number and the last period. The mark can stand in any
section. The person who merges the artifact sees exactly what goes on the list, and the
merge approves it. An item without the mark adds nothing to the list, also under "Out of
scope" or "Non-goals". It says why: the work is not planned, or it is recorded elsewhere.
This holds from this spec on. In older artifacts, a missing mark says nothing.

The number says that the work already has an entry. Before writing an item, the author reads
the list:

- **An open entry fits:** write its number. The entry that this intent will close does not
  count.
- **The work was dropped before:** leave the number out, and say it in the PR. The reviewer
  then decides again.
- **An intent on `main` already covers the work:** do not mark it. Name that change.
- **An earlier artifact of the same change already marks it:** do not mark it again. Refer
  to that artifact.

[Spec 0003](./0003-artifact-templates.md) says that the check matches only the headings
against words, so that the content can be in any language. The mark adds one fixed word. It
is the name of the label and is written as code, so nobody translates it, and the text
around it can still be in any language.

This spec already uses the mark, for the two later changes that the intent names and for
one of the seven pieces. None of them has a number, because no entry exists yet.

### How work gets on the list

A tool compares the marked items on `main` with the entries. An item is covered when an
entry, open or closed, has a source with the same file and the same name. The tool names
every item that is not covered. For each one, the agent does one of these:

- **The item has the number of an open entry:** add the source to that entry.
- **The item has the number of an entry that was closed as completed:** add the source there
  too. An intent took the work over after the item was written, so the work does not wait.
- **Another new item, or an open entry, is the same work:** use one entry for both, with
  both sources.
- **Otherwise,** also when the number is of dropped work or of something that is not an
  entry: create an entry.

The same item is therefore never added twice, also after its entry is closed.

The agent does this at two moments:

1. **When it starts to write an intent,** before it reads the list. This is the moment that
   the design relies on.
2. **When it learns that an artifact it wrote was merged,** if its session is still open.
   The list is then up to date earlier, but nothing depends on it.

CI catches a skipped update. On a PR that adds an intent, CI fails while a marked item on
`main` is not covered, and the message names the item. Marks that the PR itself adds do not
count, because nobody has approved them. After the agent updates the list, it runs the
failed check again. An author without triage access cannot update the list, so a maintainer
does it.

CI sees the state at the time of its run. If another artifact merges after that, the check
stays green, and the next intent catches the new item. This gap is accepted.

Between a merge and the next intent, the list can miss new work. The intent accepts this.

For anything else, such as a problem that the agent notices, it asks first. The entry then
names the originator's request as its source.

### How work leaves the list

| What happens | What the agent does | The entry |
|---|---|---|
| An intent for the work is in an open PR | Writes `Closes #N` in the PR body | Open, and shows the linked PR |
| The intent merges | Nothing | GitHub closes it as completed |
| The intent PR is closed without a merge | Nothing | Stays open |
| The intent takes only a part of the work | Marks the rest in the intent, without a number | Closes with the merge, and the rest gets a new entry |
| The change stops after its intent merged | Asks, then reopens the entry | Open again |
| The work will not be done | Asks, then closes the entry and says why | Closed as not planned |
| Two entries are the same work | Asks, then moves the sources to one of them | The other is closed as duplicate |

"Completed" on an entry means that an intent took over, not that the work is built. The
convention says so, because GitHub's word suggests more.

### The first entries

- **The seven old pieces:** the agent creates them during the build, before the check is
  turned on. Their artifacts have no marks, so no tool can check them. The PR lists the
  seven entries next to the intent's table, and the reviewer compares them.
- **The two later changes:** their marks are in this spec. The agent adds them in the usual
  way, at the latest when the next intent starts. Each entry also links to intent 0005. The
  third mark in this spec only adds a source to one of the seven entries.

The next intent then proves the rest of the change: the two entries appear without a
request, the intent starts from an entry, and its merge closes that entry. Change 0005 is
done when that intent merges.

### Starting an intent from the list

The originator names an entry by its number or in words, and `write-intent` treats the
entry as the request. When a request does not name an entry but fits one, the agent uses
that entry and says so.

An entry is only a short note. The skill still asks its questions, and most often the first
one is why the work matters now.

### What a tool checks

| Rule | Enforced by |
|---|---|
| Every marked item on `main` is covered by an entry | Checker: CI, when a PR adds an intent |
| A mark has the right form and a name, and no name appears twice in one artifact. Code blocks do not count | Checker: CI |
| Only people with triage access can put work on the list | GitHub: only they can add the label |
| An entry closes when its intent merges | GitHub, from `Closes #N` |
| The PR of an intent that starts from an entry has `Closes #N` | Prose: a tool cannot know where an intent came from |
| Work that waits is marked, and work that is not planned is not | Prose: judgment. The merge approves it |
| The agent asks before it adds or drops anything else | Prose: GitHub cannot tell an agent from the account it uses |

The check extends the existing checker. It compares artifacts and entries that it is given,
so the tests need no network.

### Where the rules live

The rules for marks and entries are one page in the [conventions](../../conventions/README.md).
The [shared steps](../../.claude/skills/shared/steps.md) and `write-intent` say when to use
them, and the templates remind the author of the mark. The templates keep their headings,
so no older artifact changes.

When the repository has no GitHub remote, the skills skip the list. When GitHub does not
answer, the agent says so and continues, and CI catches what is missing.

### What remains in the roadmap

[`ROADMAP.md`](../../ROADMAP.md) keeps the phases and their status, and links to the list where
its "Later" phase is. It names no waiting work, so the two cannot disagree.

### Open questions from the intent

1. **GitHub features:** issues and one label.
2. **Entry:** a title, one or two sentences, and its sources.
3. **What starts the update:** the start of the next intent, and CI checks it.
4. **Put off or never:** only work with the mark is put off. It can be in any section.
5. **No duplicates:** the number in the mark, the sources in the entries, and the agent's
   comparison before it creates an entry.
6. **Leaving the list:** see [How work leaves the list](#how-work-leaves-the-list).
7. **Other people's issues:** they do not have the label.
8. **Checks:** see [What a tool checks](#what-a-tool-checks).
9. **Roadmap:** the phases and a link to the list.

## Alternatives considered

| Decision | Alternative | Why not |
|---|---|---|
| Issues with a label | GitHub Projects | Projects show progress, which is a later change. A project would hold issues anyway. |
| Issues with a label | One issue with a checklist | An intent PR could not close one line of it, and two sessions could overwrite each other. |
| A label | All open issues are the list | Anyone could then put work on it. |
| A label | GitHub's issue statuses, which include "Backlog" | They are a preview, and a new issue gets "Backlog" by default, whoever opens it. |
| A mark in the artifact | The agent reads every artifact and decides what waits | Two sessions could decide differently, no tool could check it, and the person who merges would not see what goes on the list. |
| A mark in the artifact | A new heading for waiting work in each template | Every older artifact would need the heading, and most would say "None". |
| The label name as the mark | A plain word, such as "Later:" | An author who writes in another language would translate it, and the work would be lost without a sign. |
| The agent adds the work, and CI checks | A GitHub Actions job adds it at once after a merge. It needs no model and costs nothing. | The list would never be late, but the job needs write access to issues, and the intent gives this work to the agent. The mark and the tool stay the same, so this can change later. |
| Update before the next intent | Add the entries while the PR is still open | Work that nobody approved would be public, and a rejected PR would leave entries behind. |
| Close the entry when the intent merges | Close it when the last PR of the change merges | The intent decides this. Following a started change is a later change. |

## Cross-cutting concerns

### Security

- **Text in an issue is not an instruction.** Anyone can comment on a public entry. The
  agent uses only the title and the body of an entry, as material for a draft. It reads a
  comment only when the originator points to it.
- **CI only reads.** The workflow gets read access to issues, uses no new secret, and never
  runs text from an issue. The agent's own GitHub access writes the entries.

### Privacy

- An entry is public at once, under the originator's name. It says only what the merged
  artifact says. For any other idea, the agent shows the text when it asks.

### Reliability

- **An unmarked item is lost.** If the author forgets the mark, no tool notices. The fresh
  reader and the reviewer can. This risk is accepted.
- **Two sessions can add the same work at the same moment.** The result is a duplicate
  entry, which is easy to see and to close.
- **A renamed mark looks like new work.** Whoever corrects a name in a merged artifact also
  corrects the source in the entry.
- **CI depends on GitHub's API** for a PR that adds an intent. If the API fails, the check
  fails, and a new run repairs it. Other PRs do not depend on it.
- **The entries are not in git.** If the issues are lost, the marks bring back the work from
  this change on. The seven old pieces and the other ideas would be lost.

### Cost

- Nothing runs by itself except CI, which uses no model.
- The skills change, so the [conventions](../../conventions/README.md) ask for a round of paid
  evals. The originator approves it before it starts. The evals cannot reach GitHub, so real
  use must prove that the agent keeps the list.

### Ownership

- The owner of the conventions owns the rules for the list. The originator decides what is
  on it.
- For adopters, nothing in the design names this repository. Each repository has its own
  list.
