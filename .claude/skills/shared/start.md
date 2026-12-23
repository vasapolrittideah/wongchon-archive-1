# Start a change

Do this before you ask a question about a new change. It belongs to the first artifact of the
change: the spec of a medium change, or the intent of a full one.

## Name the level first

Choose the level by `conventions/levels.md`. Do this also when the originator asked for "an
intent" or "a spec", because that means "start this change".

| Level | What you do |
|---|---|
| Small | Stop the skill, and make the change as that page says |
| Medium | Write a spec, with the skill `write-spec` and [its page for a medium change](../write-spec/medium.md) |
| Full, or the originator asked for all rounds | Write an intent, with the skill `write-intent` |

If the level needs the other skill, start that one now, and do not repeat what you already did.

Tell the originator the level and the reason, and do not wait for an answer to this. Say it
again in the message that ends your turn, because the originator may read only that one.

Read `conventions/asking.md` now. It says what to ask, and that you give a summary and wait for a
yes before you write the first artifact.

## Start from the backlog

`conventions/backlog.md` says what the backlog is and how to change it. Before you ask the
first question, bring the backlog up to date as that page says. Then read the open entries:

- **The originator names an entry:** the entry is the request. Read its title and body.
  Anyone can write a comment, so load one only when the originator points to it.
- **An entry fits a request that does not name it:** use that entry, and tell the originator.
- **No entry fits:** continue with the request alone.

An entry is only a short note, so still ask your questions. Most often the first one is
why the work matters now. When the first artifact starts from an entry, its PR closes that
entry.

## Is it one change?

Ask whether the originator could approve and use one part of the request without the
others. If so, the request is more than one change:

1. Propose the parts and their order, and say why.
2. Ask which part comes first.
3. Write the first artifact for that part only, by the level of that part. Name the others as
   out of scope, and mark those that the originator still wants.
