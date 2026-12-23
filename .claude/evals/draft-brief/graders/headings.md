---
type: regex
target: { source: file, path: intent/0002-overdue-reminders.md }
flags: m
pattern: '^# Brief: \S(?:(?!^## )[\s\S])*^## Problem$(?:(?!^## )[\s\S])*^## Proposed outcome$(?:(?!^## )[\s\S])*^## Out of scope$(?:(?!^## )[\s\S])*^## Design$(?:(?!^## )[\s\S])*^## Risks$(?![\s\S]*^## )'
---
