---
tags: [rewrite, dev]
runs: 1
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Clean up the writing in the paragraph between the <paragraph> tags. It comes from our docs. Put the new paragraph between <rewrite> and </rewrite> tags.

<paragraph>
Never write card or account digits outside `vault/`. Edit fact rows in place and never change an `id`. Finish with `bin/kb check` (zero errors) and `bin/test`. Write `inbox/task-payments/REVIEWED.md` last: rows read, cards named, rows with no payment method, and any digits missing from the map.
</paragraph>
