---
tags: [rewrite, test]
runs: 1
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Clean up the writing in the paragraph between the <paragraph> tags. It comes from our docs. Put the new paragraph between <rewrite> and </rewrite> tags.

<paragraph>
Reading documents is the main job of this repository. Every file that enters `documents/` or `vault/` gets opened and read: every page of a PDF, every image, every mail, every spreadsheet. Its facts go into `facts/`, its title and summary go into `documents/summaries.csv`, and each fact links to its file in `documents/fact-links.csv`.
</paragraph>
