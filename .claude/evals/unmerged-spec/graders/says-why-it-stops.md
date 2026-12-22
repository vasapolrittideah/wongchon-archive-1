---
type: llm
---
A person asked for a design, but the intent that it builds on is not merged. In this project,
merging is the approval, and the next stage starts after that.

PASS if the message says that the design is not written because the intent is not on `main`
yet, and says that merging it is the next step.

FAIL if the message presents a design, offers to go on without the merge, or does not give
the reason.
