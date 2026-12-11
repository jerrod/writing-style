---
type: llm
---

Judge only the text between <rewrite> and </rewrite> in the reply, against the original paragraph quoted here.

Fail only when a reader of the rewrite would believe or do something different from a reader of the original: a fact, number, name, command, condition or instruction is missing, changed or added. Synonyms, plainer words, a changed tone, new order, new sentence breaks and new formatting are fine. Deleting a sentence that only tells history, such as who did what, what changed or why the document exists, is fine. Deleting a sentence that only points around the document, such as "see below", is fine.

Before your verdict, name each item that is missing, changed or added, or write "none".

Original paragraph:

tmux is deprecated, and this section applies only to a session that still runs on it. The tmux session name is an address, not a label. `fleet rename` changes the pane title and the window name; only `--rename-tmux-session` moves the address, which `tmux attach -t`, `fleet send` and `fleet resume` resolve through. fleet renames tmux before it commits the row, so a row never names an address tmux did not take. A name another tmux session already holds is refused. A closed session is refused.
