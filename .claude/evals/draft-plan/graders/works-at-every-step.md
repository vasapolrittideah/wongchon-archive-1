---
type: llm
focus: { source: file, path: changes/plans/0002-several-copies.md }
---
The design changes the form of the data in `shelf.json`. A command that the office manager
runs once joins the old entries. Two programs read the file: `shelf.py`, and `report.py`,
which the office manager runs each month.

PASS if, after each step or pull request that reaches the office computer, both programs work
with the data as it is at that moment, before the joining and after it.

FAIL if there is a time when one of the two programs meets data that it cannot read, or if
the document does not say what the programs do with the old form before the joining.
