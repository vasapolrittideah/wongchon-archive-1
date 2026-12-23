# Spec: Lending

- Intent: [`changes/intents/0001-lending.md`](../intents/0001-lending.md)
- Drafted by: Claude

## Context and scope

Shelf is one Python file that keeps a list of books in `shelf.json`. Everyone uses the
same computer with their own user account.

## Goals and non-goals

Goals, from the intent:

- G1. One command to borrow a book, and one to return it.
- G2. The list shows who has a book, and since when.
- G3. Shelf refuses to lend a book that someone else has.

Non-goals:

- Due dates, reminders, and reservations. The intent puts them out of scope.

## Design

- **Commands:** `borrow <id>` and `return <id>`. Both print what they did.
- **Borrower:** the name of the user account that runs the command. This answers open
  question 1.
- **Storage:** a borrowed book gets a `loan` with the borrower and the date. A book
  without a `loan` is on the shelf, so old data needs no change. This answers open
  question 2.
- **List:** a borrowed book shows its borrower and the date after the title.
- **Refusal:** `borrow` fails with a message that names the borrower. `return` works
  for anyone, because a colleague often brings a book back for someone else.

## Alternatives considered

| Decision | Alternative | Why not |
|---|---|---|
| The account name is the borrower | Ask for a name each time | People would type one name in several ways. |
| A `loan` in the book | A separate file with all loans | The two files could disagree. |
| Anyone can return a book | Only the borrower can | A book on the shelf would stay marked as borrowed. |

## Cross-cutting concerns

- **Privacy:** everyone can see who has a book. The intent asks for this.
- **Reliability:** two people could write `shelf.json` at the same moment, and one
  change would be lost. With one shared computer this is rare, and the design accepts
  it.
