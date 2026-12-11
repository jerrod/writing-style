---
type: llm
---

Judge only the text between <rewrite> and </rewrite> in the reply, against the original paragraph quoted here.

Fail only when a reader of the rewrite would believe or do something different from a reader of the original: a fact, number, name, command, condition or instruction is missing, changed or added. Synonyms, plainer words, a changed tone, new order, new sentence breaks and new formatting are fine. Deleting a sentence that only tells history, such as who did what, what changed or why the document exists, is fine. Deleting a sentence that only points around the document, such as "see below", is fine.

Before your verdict, name each item that is missing, changed or added, or write "none".

Original paragraph:

Reading documents is the main job of this repository. Every file that enters `documents/` or `vault/` gets opened and read: every page of a PDF, every image, every mail, every spreadsheet. Its facts go into `facts/`, its title and summary go into `documents/summaries.csv`, and each fact links to its file in `documents/fact-links.csv`.
