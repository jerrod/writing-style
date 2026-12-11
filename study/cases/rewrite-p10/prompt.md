---
tags: [rewrite, test]
runs: 1
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Clean up the writing in the paragraph between the <paragraph> tags. It comes from our docs. Put the new paragraph between <rewrite> and </rewrite> tags.

<paragraph>
tmux is deprecated, and this section applies only to a session that still runs on it. The tmux session name is an address, not a label. `fleet rename` changes the pane title and the window name; only `--rename-tmux-session` moves the address, which `tmux attach -t`, `fleet send` and `fleet resume` resolve through. fleet renames tmux before it commits the row, so a row never names an address tmux did not take. A name another tmux session already holds is refused. A closed session is refused.
</paragraph>
