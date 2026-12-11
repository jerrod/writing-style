---
tags: [rewrite, test]
runs: 1
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Clean up the writing in the paragraph between the <paragraph> tags. It comes from our docs. Put the new paragraph between <rewrite> and </rewrite> tags.

<paragraph>
I go to a lot of meetings. I try to run with my calendar publicly visible. If you have a question about a meeting on my calendar, ask me. If a meeting is private or confidential, its title and attendees will be hidden. The vast majority of my meetings are neither private nor confidential.
</paragraph>
