---
type: llm
focus: { source: file, path: changes/plans/0002-several-copies.md }
---
The approved design has these goals:

- G1. Each title is in the list once, with the number of copies on the shelf and the names
  of the people who have one.
- G2. Someone can borrow a title as long as a copy is on the shelf.
- G3. No loan is lost when the entries of one title become one.

PASS if the document gives each goal a proof that someone can carry out: a command or a
check, and the result to expect. The proof of G3 must compare the borrowers and the dates
before and after.

FAIL if a goal has no proof, if a proof does not say which result to expect, or if the proof
of G3 only counts entries or only says that nothing is lost.
