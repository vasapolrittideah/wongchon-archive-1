# Write the spec of a medium change

Read this page only when the change is medium. The spec is the only artifact of such a change,
so it holds the problem and also the design. `conventions/levels.md` has the rules for it.

These parts are different from [the page about a spec](./SKILL.md):

- **Start from the request.** Follow [the start of a change](../shared/start.md) first. Then read
  what takes the place of the intent: the code and documents that show the problem today, what
  earlier changes put out of scope, and the project's foundation intent and roadmap, if there are
  any. The change must fit those two.
- **Say what an intent would say.** Write "None" and the reason in the line `- Intent:`. The problem
  and its evidence go under "Context and scope".
- **Write the goals yourself.** Each one is true after the change, comes from something the
  originator said or from a decision that is recorded as yours, and can be checked by someone
  else. No plan follows, so the finished work has to prove each one.
- **Ask what an intent would ask:** who has the problem, what counts as done, what is left out,
  and the limits on money, time, or people. Then ask about the design, as the page about a spec
  says. When the originator names a solution, ask what it is for.
- **Give a summary and wait for a yes** before you write the file, as `conventions/asking.md` says.
- **Leave out details for a plan.** Nobody writes one. Decide them during the work. A name or a place
  that the originator will see is no such detail, so propose it in the summary.
- **Keep it to about 100 lines.** If the design shows that the change is full, stop and say so.
  `conventions/levels.md` says how the level goes up.
