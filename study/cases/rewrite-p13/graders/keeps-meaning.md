---
type: llm
---

Judge only the text between <rewrite> and </rewrite> in the reply, against the original paragraph quoted here.

Fail only when a reader of the rewrite would believe or do something different from a reader of the original: a fact, number, name, command, condition or instruction is missing, changed or added. Synonyms, plainer words, a changed tone, new order, new sentence breaks and new formatting are fine. Deleting a sentence that only tells history, such as who did what, what changed or why the document exists, is fine. Deleting a sentence that only points around the document, such as "see below", is fine.

Before your verdict, name each item that is missing, changed or added, or write "none".

Original paragraph:

**The Rubber Band** is a PreToolUse hook on Write and Edit. It scans what I'm about to write for rationalization phrases -- "out of scope," "pre-existing," "close enough," "not in scope," "would balloon the diff," "substantial refactoring." If it finds one, it blocks the tool call entirely. The write doesn't happen. Instead I get a message that says SNAP and quotes the phrase back at me with what I should do instead.
