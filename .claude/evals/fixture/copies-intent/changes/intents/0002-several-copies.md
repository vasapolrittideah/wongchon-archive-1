# Intent: Several copies

- Author: Mali (office manager)
- Drafted by: Claude, from Mali's request

## Problem

The office bought more copies of the books that people ask for most. Shelf knows only
single books, so Mali typed the same title once for each copy. Now 7 titles are in the
list 2 to 4 times each, 19 entries in all.

People look at the first entry, see that somebody has it, and go away. Last month five
colleagues asked Mali for a book while another copy stood on the shelf.

## Proposed outcome

A title is in the list once and shows how many copies are on the shelf.

Done when:

1. each title is in the list once, with the number of copies on the shelf and the names
   of the people who have one,
2. someone can borrow a title as long as a copy is on the shelf, and
3. nobody's loan is lost when the 19 entries become 7.

## Out of scope

- **Telling copies of the same title apart,** such as a damaged one. Nobody needs it.
- **Reservations and due dates.** Earlier changes left them out too.

## Affected users and systems

- **Borrowers:** see at once whether a copy is free.
- **Mali:** adds a copy without typing the title again.
- **Systems:** `shelf.json` and the programs that read it.

## Constraints

- Shelf stays a command-line tool without a server.
- The loans that are already in `shelf.json` must keep their borrower and date.

## Open questions

1. What happens to the numbers of the entries that become one?
2. How does Mali add a copy?
