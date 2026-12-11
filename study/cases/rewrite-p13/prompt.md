---
tags: [rewrite, test]
runs: 1
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Clean up the writing in the paragraph between the <paragraph> tags. It comes from our docs. Put the new paragraph between <rewrite> and </rewrite> tags.

<paragraph>
**The Rubber Band** is a PreToolUse hook on Write and Edit. It scans what I'm about to write for rationalization phrases -- "out of scope," "pre-existing," "close enough," "not in scope," "would balloon the diff," "substantial refactoring." If it finds one, it blocks the tool call entirely. The write doesn't happen. Instead I get a message that says SNAP and quotes the phrase back at me with what I should do instead.
</paragraph>
