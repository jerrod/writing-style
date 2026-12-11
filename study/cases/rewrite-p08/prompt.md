---
tags: [rewrite, dev]
runs: 1
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Clean up the writing in the paragraph between the <paragraph> tags. It comes from our docs. Put the new paragraph between <rewrite> and </rewrite> tags.

<paragraph>
**Correctness is the only measure that matters.** Do not rush the review to unblock shipping. Do not downgrade findings to avoid slowing things down. A correct review that takes an hour is infinitely more valuable than a quick review that misses a bug.
</paragraph>
