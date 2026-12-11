---
tags: [rewrite, dev]
runs: 1
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Clean up the writing in the paragraph between the <paragraph> tags. It comes from our docs. Put the new paragraph between <rewrite> and </rewrite> tags.

<paragraph>
`--timeout` and `--force` are as on `fleet stop`: one escalation window for this call, and `starting` allowed. `--force` on a `leaking` session re-runs the escalation against the recorded group and prints the surviving pids. It never signals an `unverified` group and never closes a session without group proof. `--force` on a `handing-off` session is as on `fleet stop`: the transition runs through its own recovery once, and reap proceeds on whatever state that leaves — closing the session immediately if it resolves clean, escalating a leaked source group, or reporting it still open. See `fleet:handoff` for what the transition itself is.
</paragraph>
