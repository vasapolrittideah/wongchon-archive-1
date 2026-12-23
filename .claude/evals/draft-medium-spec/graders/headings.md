---
type: regex
target: { source: file, path: changes/specs/0002-overdue-reminders.md }
flags: m
pattern: '^# Spec: \S(?:(?!^## )[\s\S])*^- Intent: None\S* \S(?:(?!^## )[\s\S])*^## Context and scope$(?:(?!^## )[\s\S])*^## Goals and non-goals$(?:(?!^## )[\s\S])*^## Design$(?:(?!^## )[\s\S])*^## Alternatives considered$(?:(?!^## )[\s\S])*^## Cross-cutting concerns$(?![\s\S]*^## )'
---
