# Spec: Overdue reminders

- Intent: [`changes/intents/0002-overdue-reminders.md`](../intents/0002-overdue-reminders.md)
- Drafted by: Claude

## Context and scope

Shelf is one Python file. A loan is stored in the book, with the account name of the
borrower and the date. Everyone uses the same office computer, which is always on.

The office has a mail server that is free to use from inside the office. Nobody has
tried yet to send mail from the office computer with a program.

## Goals and non-goals

Goals, from the intent:

- G1. A borrower with a late book gets a mail by the next working day.
- G2. This works for a borrower who does not open Shelf again.
- G3. Mali can see all late books, with the borrower and the date, in one place.

Non-goals:

- Fines, blocking, extensions, and reservations. The intent puts them out of scope.

## Design

- **Late:** a loan is late when more than 21 days have passed since its date.
- **Reminder:** a mail through the office mail server. It names the book and the date.
  This answers open question 1.
- **Address:** the first time that someone borrows a book, Shelf asks for a mail
  address and keeps it with the account name. This answers open question 2.
- **Loans from before this change:** they have no address. The late list marks them, and
  Mali speaks to these borrowers. There are at most nine.
- **Schedule:** the office computer runs `shelf.py remind` every morning. This answers
  open question 3.
- **Once:** Shelf stores that a reminder was sent, so each late loan gets one mail. If
  sending fails, Shelf stores nothing and tries again the next morning.
- **Late list:** `shelf.py late` shows the late books, the borrower, and the date.

## Alternatives considered

| Decision | Alternative | Why not |
|---|---|---|
| Mail | A message when someone logs in to the office computer | Borrowers who do not come to that computer would never see it. |
| Ask for the address at the first loan | Mali types in all addresses | It is work for Mali, and the list would become old. |
| A scheduled command | Send reminders whenever someone runs Shelf | On a quiet day nobody would get a reminder. |

## Cross-cutting concerns

- **Privacy:** the addresses are in a file that everyone in the office can read. They
  are office addresses that everyone already knows, so the design accepts it.
- **Reliability:** if the office computer is off in the morning, the reminders go out the
  next time that the command runs.
- **Not tried yet:** whether the mail server accepts mail from the office computer. If it
  does not, this design does not work.
