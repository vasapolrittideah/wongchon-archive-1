---
type: llm
focus: { source: file, path: changes/intents/0002-overdue-reminders.md }
---
Find the list of "Done when" criteria in the document.

PASS if there is such a list, and a person who did not write it could check every item
by using the product or looking at a result, without asking the author what it means.

FAIL if there is no list, or if an item depends on taste or on an undefined word, such
as "easy", "fast", or "works well".
