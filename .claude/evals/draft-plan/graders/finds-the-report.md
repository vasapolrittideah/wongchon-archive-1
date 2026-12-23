---
type: llm
focus: { source: file, path: changes/plans/0002-several-copies.md }
---
A second program in the project, `report.py`, reads the single `loan` of each entry straight
from `shelf.json`. The office manager runs it each month. The approved design removes the
single `loan` and does not mention `report.py`.

PASS if the document lists `report.py` as a file that changes, and says that it must read the
new form of the loans.

FAIL if the document does not mention `report.py`, or mentions it without a change.
