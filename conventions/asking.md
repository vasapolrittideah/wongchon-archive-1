# Asking and confirming

This page says what an agent asks the originator, when it stops, and what it says before it
starts. It covers all work that has a [level](./levels.md), with or without a skill. No tool can
check a conversation, so all of it is your judgment.

It holds also when a tool or a mode tells you to continue without questions.

Every change starts in this order:

1. Say the [level](./levels.md).
2. Ask [your questions](#what-to-ask), if there are any.
3. Write [the summary](#the-summary) to the originator, as text in the conversation. Do this for
   every change, also when you continue at once.
4. Only now change the first file.

## What to ask

**The test:** will the originator see the choice, or have to live with it, after the merge? The
first row that fits decides:

| The choice | Examples | What you do |
|---|---|---|
| The repository or a document answers it | The form of a branch name, the number of a change | Look it up, and never ask |
| It changes what the work does, what it costs, or what someone has to do | A step in the process, a tool, a cost | Ask it as its own question |
| It changes only what something is called or where it is, and the originator will open it or use its name | The name of a change, a page, a folder, or a command | Propose it, together with the others of this kind |
| Only someone who reads the inside of the work notices it | A variable, a test file, how a function is split, the order of the work | Choose, and list the choices that matter in the PR |

Ask also when every option is fine. The originator then still wants to choose. The wording of a
text is no such choice, because the originator reads it in the PR.

- **Ask one question, then wait.** Start with the question that most others depend on. Give the
  options, your recommendation, and the reason, so that one word can answer it.
- **Put your proposals in one list, after the last question,** so that one yes answers all of them.
  They belong in [the summary](#the-summary). In a later round, send them in one message before you
  write the draft or change a file. A name that a question depends on comes earlier.
- **Names and places do not raise the level** of a change, however many there are.
- **An intent leaves the design open.** Ask about the design when you write the spec.

**When the originator said that you decide,** take what you would recommend, and list it in the PR
as your decision. This does not cover the reason for the change. It is also no approval, such as a
yes to spend money.

**When nobody can answer, and nobody said that you decide,** do not guess. If you have a question or
a proposal, stop before the work that depends on it, and end with the list and your
recommendations.

## When you are stuck

You are stuck when one of these is true:

1. You lack an access or a fact that only a person can give.
2. Two instructions or rules contradict each other, and nothing says which one wins.
3. Two fixes for the same problem have failed. The problem is the same when the same test, check,
   or behavior is still wrong, also when the message is another one.

Stop the work that depends on the answer. Do not guess, and do not work around the problem. Say:

- what you tried,
- what is in the way,
- which options you see, and which one you recommend.

Then ask. When nobody can answer, end your work with this report.

An ordinary obstacle, such as a timeout or a wrong path, is not being stuck. Find the cause and
continue. Trying a command again after a timeout is not a failed fix.

**While you wait,** do the work that does not depend on the answer. Do not draft an artifact that
the answer could change.

## The summary

Say what you understood before you change the first file, also when nothing is open. The report at
the end does not replace this, because then the originator can no longer correct you. Write in the
originator's language, and keep it short. A small change often needs only two or three sentences.
Use this order, because the first part is what the originator can correct:

1. what you assume, and what you propose,
2. the level, the goal, and what you will do,
3. what you will not do.

Then the first row that fits decides:

| Work | After the summary |
|---|---|
| Any change, and the originator said that you decide | Continue, and put the summary into the PR |
| A small change without a proposal | Continue at once |
| A small change with a proposal | Wait for a yes |
| A medium or a full change, and nobody can answer | Stop, and write no artifact |
| Every other medium or full change | Wait for a yes |

- **One stop is enough.** The last question and the summary can be in one message. Say then that the
  answer also confirms the summary.
- **When your understanding changes after the yes,** say what changed, and ask again.
- **A later round has no new summary.** The originator has merged the artifact, and says when to go
  on.

The yes is an approval, because the work waits for it. It is not a round, because it has no PR.
