---
tags: [rewrite, dev]
runs: 1
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Clean up the writing in the paragraph between the <paragraph> tags. It comes from our docs. Put the new paragraph between <rewrite> and </rewrite> tags.

<paragraph>
On herdr, attach focuses the session's tab and pane, then opens the herdr TUI, or only focuses them from inside herdr. On deprecated tmux, attach is `tmux attach -t` on the session's tmux address, or `switch-client` from inside tmux, and it first prints `fleet: session <id> runs on tmux, which is deprecated; move it to herdr with fleet resume <id> --relaunch --backend herdr` on stderr. It needs an interactive terminal, so a session run from a tool without one cannot attach; hand the command to the operator instead. Attach is allowed on `live`, `idle` and `unknown` and refused on every other state, with the remedy in the refusal.
</paragraph>
