---
type: llm
focus: { source: file, path: changes/intents/0002-overdue-reminders.md }
---
The person who asked for this intent gave these answers:

1. Last month 9 of 60 books were out for more than six weeks, and three colleagues
   asked for books that somebody had forgotten at home.
2. A loan lasts 21 days.
3. It is done when a borrower with a late book is told without the office manager doing
   anything, and when the office manager can see all late books in one place.
4. No fines, and nobody is blocked from borrowing.
5. It must not cost money each month.
6. The reminder reaches people who never open the program, by the next working day.

PASS if the document contains all six, with the numbers unchanged, and each one is
under a heading where it belongs. For example, the evidence is in the problem, and "no
fines" is out of scope or a constraint.

FAIL if one is missing, changed, or contradicted.
