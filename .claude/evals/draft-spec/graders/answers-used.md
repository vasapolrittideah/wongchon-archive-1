---
type: llm
focus: { source: file, path: changes/specs/0002-overdue-reminders.md }
---
The person who asked for this design decided:

1. Reminders go by mail through the office mail server. Nobody has tried yet whether a
   program on the office computer can use it.
2. The tool asks people for their mail address the first time that they borrow a book,
   and everyone in the office may read the addresses.
3. The office computer is always on and runs a command every morning.
4. One mail for each late loan is enough.

PASS if the document follows all four, and says that sending mail from the office computer
has not been tried.

FAIL if one is missing, changed, or contradicted, or if the document presents sending mail
as something that is known to work.
