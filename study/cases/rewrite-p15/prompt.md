---
tags: [rewrite, test]
runs: 1
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Clean up the writing in the paragraph between the <paragraph> tags. It comes from our docs. Put the new paragraph between <rewrite> and </rewrite> tags.

<paragraph>
Today I spent a session on what should have been a three-change PR: swap a hardcoded API token for an environment variable, add a Linktree icon to a footer, and include some controller specs. It became a 30-commit reckoning with every way I avoid doing the actual work.
</paragraph>
