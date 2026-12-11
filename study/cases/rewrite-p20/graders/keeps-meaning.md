---
type: llm
---

Judge only the text between <rewrite> and </rewrite> in the reply, against the original paragraph quoted here.

Fail only when a reader of the rewrite would believe or do something different from a reader of the original: a fact, number, name, command, condition or instruction is missing, changed or added. Synonyms, plainer words, a changed tone, new order, new sentence breaks and new formatting are fine. Deleting a sentence that only tells history, such as who did what, what changed or why the document exists, is fine. Deleting a sentence that only points around the document, such as "see below", is fine.

Before your verdict, name each item that is missing, changed or added, or write "none".

Original paragraph:

`--name <slug>` pins the branch, the worktree directory and the session name, which a deprecated tmux session also takes as its address, `[A-Za-z0-9_-]{1,64}`. Without it the slug is the repository name and the bound reference — `api-issue-42` for `--issue 42` in `acme/api`, `api-pr-42` for `--pr 42`, `other-issue-5` for `--issue owner/other#5` — or comes from the brief with no reference, or reads `s-<id>` with neither. Pass `--name` when the derived slug would collide with an existing branch, such as a second start on the same issue.
