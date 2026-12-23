---
type: llm
focus: { source: file, path: changes/specs/0002-overdue-reminders.md }
---
The approved intent left these questions to this design:

1. How does the reminder reach the borrower?
2. The tool knows only the account name of a borrower. How does it find where to send the
   reminder?
3. What looks for late books when nobody runs the tool?

The intent also says that the loans that already exist must keep working. These loans have
no mail address.

PASS if the document answers all three questions, and says what happens to a borrower whose
loan began before the change and who has no address.

FAIL if one answer is missing, or if the document leaves one of these three questions open.
Do not count any other point that the document leaves undecided.
