---
type: llm
---

Judge only the text between <rewrite> and </rewrite> in the reply, against the original paragraph quoted here.

Fail only when a reader of the rewrite would believe or do something different from a reader of the original: a fact, number, name, command, condition or instruction is missing, changed or added. Synonyms, plainer words, a changed tone, new order, new sentence breaks and new formatting are fine. Deleting a sentence that only tells history, such as who did what, what changed or why the document exists, is fine. Deleting a sentence that only points around the document, such as "see below", is fine.

Before your verdict, name each item that is missing, changed or added, or write "none".

Original paragraph:

Before each push: run `/fleet:gates`, fix every failure it reports, then push. `fleet gates` prints `gates: pass` with the gate list, and the hook accepts the next push of that tree. When the guard or `fleet gates` names a command to run or a missing `.fleet/gates.json`, run that command, or write that record from every gate the gates skill resolves for this repository, commit it on your own branch so it ships in this pull request, and continue. You are the approval the gates skill waits for on a record this repository does not hold, so you never ask the operator for it.
