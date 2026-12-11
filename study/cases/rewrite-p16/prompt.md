---
tags: [rewrite, test]
runs: 1
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Clean up the writing in the paragraph between the <paragraph> tags. It comes from our docs. Put the new paragraph between <rewrite> and </rewrite> tags.

<paragraph>
Finish with `bin/kb check` (zero errors) and `bin/test`. Write `inbox/task-health/REVIEWED.md` last: one line per path in `files.txt` with the number of facts it gave, facts added per person, and every file you could not read. The number of lines must equal the number of paths.
</paragraph>
