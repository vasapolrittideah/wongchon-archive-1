# Intent: Overdue reminders

- Author: Mali (office manager)
- Drafted by: Claude, from Mali's request

## Problem

Since Shelf records who has a book, people keep books too long. Last month 9 of the 60
books were out for more than six weeks, and three colleagues asked Mali for books that
somebody had forgotten at home.

A loan has no end. `list` shows since when a book is out, but nothing says that it is
late, and a borrower who does not open Shelf again never sees the list.

## Proposed outcome

A loan lasts 21 days. After that, the borrower learns that the book is late, and Mali
can see all late books in one place.

Done when:

1. a borrower with a late book is told by the next working day, without anyone doing
   something for it,
2. this reaches a borrower who does not open Shelf again, and
3. Mali can see all late books, with the borrower and the date, in one place.

## Out of scope

- **Fines and blocking.** Mali does not want this to feel like a punishment.
- **Extending a loan.** Nobody asked for it.
- **Reserving a book** that someone else has. Lending left it out too.

## Affected users and systems

- **Borrowers:** are told when a book is late.
- **Mali:** sees the late books and stops asking around.
- **Systems:** `shelf.py`, `shelf.json`, and whatever carries the reminder.

## Constraints

- It costs nothing each month.
- Shelf stays a command-line tool without a server.
- The loans that are already in `shelf.json` must keep working.

## Open questions

1. How does the reminder reach the borrower?
2. Shelf knows only the account name of a borrower. How does it find where to send the
   reminder?
3. What looks for late books when nobody runs Shelf?
