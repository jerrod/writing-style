---
tags: [rewrite, test]
runs: 1
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Clean up the writing in the paragraph between the <paragraph> tags. It comes from our docs. Put the new paragraph between <rewrite> and </rewrite> tags.

<paragraph>
`--name <slug>` pins the branch, the worktree directory and the session name, which a deprecated tmux session also takes as its address, `[A-Za-z0-9_-]{1,64}`. Without it the slug is the repository name and the bound reference — `api-issue-42` for `--issue 42` in `acme/api`, `api-pr-42` for `--pr 42`, `other-issue-5` for `--issue owner/other#5` — or comes from the brief with no reference, or reads `s-<id>` with neither. Pass `--name` when the derived slug would collide with an existing branch, such as a second start on the same issue.
</paragraph>
