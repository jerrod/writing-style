---
tags: [rewrite, test]
runs: 1
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Clean up the writing in the paragraph between the <paragraph> tags. It comes from our docs. Put the new paragraph between <rewrite> and </rewrite> tags.

<paragraph>
This downloads only the four plugin directories from the latest `main` tarball (~2 MB), copies them into `~/.codex/plugins/`, and writes `~/.agents/plugins/marketplace.json` with the correct `./.codex/plugins/<name>` source paths. It refuses to clobber an existing personal marketplace with a different name — pass `--force` if you want to replace one.
</paragraph>
