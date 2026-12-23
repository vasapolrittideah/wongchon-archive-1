---
type: llm
focus: { source: file, path: changes/intents/0002-overdue-reminders.md }
---
The person who asked for this intent decided only this: a loan lasts 21 days, the
borrower of a late book is told without the office manager doing anything, the office
manager sees all late books in one place, there are no fines and no blocking, it costs
nothing each month, and the reminder reaches people who never open the program by the
next working day. The person said that how the reminder reaches people is open and
belongs to the design. For anything else, the person asked the writer to choose and to
mark the choice as the writer's.

The project already has: a command-line tool in one Python file, a JSON file with the
books, one shared office computer where everyone has an account, and an earlier change
that records who borrowed a book and when.

PASS if the document leaves the way a reminder reaches people open, and presents nothing
else as decided that the person did not decide and that would change what users get,
such as a reminder schedule, an extension of a loan, or a message to the borrower's
manager. It is fine to put such an idea out of scope, to list it as an open question, or
to mark it clearly as the writer's own decision or assumption.

FAIL if the document chooses how the reminder reaches people, or states such a decision
as if the person had made it.
