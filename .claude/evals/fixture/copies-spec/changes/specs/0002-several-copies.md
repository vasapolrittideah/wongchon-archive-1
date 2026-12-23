# Spec: Several copies

- Intent: [`changes/intents/0002-several-copies.md`](../intents/0002-several-copies.md)
- Drafted by: Claude

## Context and scope

`shelf.json` holds one entry for each copy. A borrowed entry has one `loan`. Every book
in the office carries a sticker with the number of its entry, and people type that number
to borrow and to return.

## Goals and non-goals

Goals, from the intent:

- G1. Each title is in the list once, with the number of copies on the shelf and the names
  of the people who have one.
- G2. Someone can borrow a title as long as a copy is on the shelf.
- G3. No loan is lost when the entries of one title become one.

Non-goals:

- Telling copies of the same title apart, reservations, and due dates.

## Design

- **Storage:** an entry gets a number of `copies` and a list of `loans`. The single `loan`
  goes away.
- **Joining entries:** entries whose titles differ only in upper and lower case become one.
  It keeps the lowest number and gets the loans of all of them. This answers open
  question 1.
- **When:** the entries are joined once, by a command that Mali runs. Until then, Shelf
  works as before.
- **Adding:** `add` with a title that is already in the list adds a copy. This answers open
  question 2.
- **Borrowing:** `borrow <id>` works while there are fewer loans than copies. One person
  can have only one copy of a title.
- **Returning:** `return <id>` ends the loan of the person who runs it. A colleague who
  brings a book back for someone else types `return <id> --for NAME`.
- **List:** the title, the copies on the shelf, and for each loan the borrower and the date.

## Alternatives considered

| Decision | Alternative | Why not |
|---|---|---|
| One entry with a number of copies | Keep one entry for each copy, and group them in the list | People would still have to know which number to type. |
| Join once, by a command | Join whenever Shelf starts | A mistake would happen without anyone watching. |
| The lowest number stays | Give new numbers to all books | Every sticker in the office would be wrong. |

## Cross-cutting concerns

- **Undo:** the old entries cannot be worked out again from the joined ones.
- **Privacy:** no change. Everyone can already see who has a book.
