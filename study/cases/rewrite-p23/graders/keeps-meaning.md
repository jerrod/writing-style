---
type: llm
---

Judge only the text between <rewrite> and </rewrite> in the reply, against the original paragraph quoted here.

Fail only when a reader of the rewrite would believe or do something different from a reader of the original: a fact, number, name, command, condition or instruction is missing, changed or added. Synonyms, plainer words, a changed tone, new order, new sentence breaks and new formatting are fine. Deleting a sentence that only tells history, such as who did what, what changed or why the document exists, is fine. Deleting a sentence that only points around the document, such as "see below", is fine.

Before your verdict, name each item that is missing, changed or added, or write "none".

Original paragraph:

This downloads only the four plugin directories from the latest `main` tarball (~2 MB), copies them into `~/.codex/plugins/`, and writes `~/.agents/plugins/marketplace.json` with the correct `./.codex/plugins/<name>` source paths. It refuses to clobber an existing personal marketplace with a different name — pass `--force` if you want to replace one.
