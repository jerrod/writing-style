---
type: llm
---

Judge only the text between <rewrite> and </rewrite> in the reply, against the original paragraph quoted here.

Fail only when a reader of the rewrite would believe or do something different from a reader of the original: a fact, number, name, command, condition or instruction is missing, changed or added. Synonyms, plainer words, a changed tone, new order, new sentence breaks and new formatting are fine. Deleting a sentence that only tells history, such as who did what, what changed or why the document exists, is fine. Deleting a sentence that only points around the document, such as "see below", is fine.

Before your verdict, name each item that is missing, changed or added, or write "none".

Original paragraph:

On herdr, attach focuses the session's tab and pane, then opens the herdr TUI, or only focuses them from inside herdr. On deprecated tmux, attach is `tmux attach -t` on the session's tmux address, or `switch-client` from inside tmux, and it first prints `fleet: session <id> runs on tmux, which is deprecated; move it to herdr with fleet resume <id> --relaunch --backend herdr` on stderr. It needs an interactive terminal, so a session run from a tool without one cannot attach; hand the command to the operator instead. Attach is allowed on `live`, `idle` and `unknown` and refused on every other state, with the remedy in the refusal.
