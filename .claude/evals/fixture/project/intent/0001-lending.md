# Intent: Lending

- Author: Mali (office manager)
- Drafted by: Claude, from Mali's request

## Problem

Shelf knows which books exist, but not who has them. In November, four of the 60
books were missing, and nobody could say who had them. Mali asked everyone by email,
and it took a week.

## Proposed outcome

A person records that they take a book and that they bring it back. Anyone can see
who has a book.

Done when:

1. a person can borrow a book and return it with one command each,
2. the list shows who has each borrowed book, and since when, and
3. Shelf refuses to lend a book that someone else has.

## Out of scope

- **Due dates and reminders.** Mali wants to see first whether a visible name is
  enough.
- **Reserving a book** that someone else has. Nobody asked for it.

## Affected users and systems

- **Everyone in the office:** borrows and returns books.
- **Mali:** sees where the books are.
- **Systems:** `shelf.py` and `shelf.json`.

## Constraints

- Shelf stays a command-line tool without a server.
- The books that are already in `shelf.json` must keep working.

## Open questions

1. How does Shelf know who the borrower is?
2. How is the loan stored, so that old data keeps working?
