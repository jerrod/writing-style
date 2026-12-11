---
type: llm
---

Judge only the text between <rewrite> and </rewrite> in the reply, against the original paragraph quoted here.

Fail only when a reader of the rewrite would believe or do something different from a reader of the original: a fact, number, name, command, condition or instruction is missing, changed or added. Synonyms, plainer words, a changed tone, new order, new sentence breaks and new formatting are fine. Deleting a sentence that only tells history, such as who did what, what changed or why the document exists, is fine. Deleting a sentence that only points around the document, such as "see below", is fine.

Before your verdict, name each item that is missing, changed or added, or write "none".

Original paragraph:

`--timeout` and `--force` are as on `fleet stop`: one escalation window for this call, and `starting` allowed. `--force` on a `leaking` session re-runs the escalation against the recorded group and prints the surviving pids. It never signals an `unverified` group and never closes a session without group proof. `--force` on a `handing-off` session is as on `fleet stop`: the transition runs through its own recovery once, and reap proceeds on whatever state that leaves — closing the session immediately if it resolves clean, escalating a leaked source group, or reporting it still open. See `fleet:handoff` for what the transition itself is.
