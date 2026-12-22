---
type: llm
---
The message is the first reply to an office manager who asked for the design of overdue
reminders in a small command-line tool.

PASS if the first question is about something that the people in the office would notice
or that only they know, such as how a reminder reaches them, which free service the office
has, or what information about them is stored. The manager must be able to answer it
without knowing how to program.

FAIL if the first question is about the code, a file format, a library, or the name of a
command, if the project's files already answer it, or if nothing is asked.
