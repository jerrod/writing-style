---
type: llm
---

Judge only the text between <rewrite> and </rewrite> in the reply, against the original paragraph quoted here.

Fail only when a reader of the rewrite would believe or do something different from a reader of the original: a fact, number, name, command, condition or instruction is missing, changed or added. Synonyms, plainer words, a changed tone, new order, new sentence breaks and new formatting are fine. Deleting a sentence that only tells history, such as who did what, what changed or why the document exists, is fine. Deleting a sentence that only points around the document, such as "see below", is fine.

Before your verdict, name each item that is missing, changed or added, or write "none".

Original paragraph:

Never write card or account digits outside `vault/`. Edit fact rows in place and never change an `id`. Finish with `bin/kb check` (zero errors) and `bin/test`. Write `inbox/task-payments/REVIEWED.md` last: rows read, cards named, rows with no payment method, and any digits missing from the map.
