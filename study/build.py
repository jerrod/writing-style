#!/usr/bin/env python3
"""Write one rewrite case per paragraph in study/paragraphs.json."""
import json
import shutil
from pathlib import Path

STUDY = Path(__file__).resolve().parent
CASES = STUDY / "cases"
REWRITE_REGION = r"<rewrite>(?:(?!</rewrite>)[\s\S])*?"

PROMPT = """---
tags: [rewrite, {split}]
runs: 1
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Clean up the writing in the paragraph between the <paragraph> tags. It comes from our docs. Put the new paragraph between <rewrite> and </rewrite> tags.

<paragraph>
{text}
</paragraph>
"""

REGEX_GRADERS = {
    "has-rewrite": (r"<rewrite>\s*\S[\s\S]*?</rewrite>", "contains", "The reply has a rewrite between the tags."),
    "no-banned-words": (
        REWRITE_REGION + r"\b(leverag\w*|utiliz\w*|revamp\w*|absorb\w*|actually|in practice|this page|below|above)\b",
        "not_contains",
        "The rewrite uses none of the words the rules ban.",
    ),
    "no-tacked-which-or-so": (
        REWRITE_REGION + r"(,\s+which\b|[,;]\s+so\s)",
        "not_contains",
        "No sentence in the rewrite tacks a second point on with \", which\" or \", so\".",
    ),
    "no-passive-with-by": (
        REWRITE_REGION + r"\b(is|are|was|were|be|been|being)\s+\w+(ed|en)\s+by\b",
        "not_contains",
        "No sentence in the rewrite uses passive voice with \"by\".",
    ),
}

MEANING = """---
type: llm
---

Judge only the text between <rewrite> and </rewrite> in the reply, against the original paragraph quoted here.

Fail only when a reader of the rewrite would believe or do something different from a reader of the original: a fact, number, name, command, condition or instruction is missing, changed or added. Synonyms, plainer words, a changed tone, new order, new sentence breaks and new formatting are fine. Deleting a sentence that only tells history, such as who did what, what changed or why the document exists, is fine. Deleting a sentence that only points around the document, such as "see below", is fine.

Before your verdict, name each item that is missing, changed or added, or write "none".

Original paragraph:

{text}
"""


def write_case(item):
    case = CASES / f"rewrite-{item['id']}"
    graders = case / "graders"
    graders.mkdir(parents=True)
    (case / "prompt.md").write_text(PROMPT.format(split=item["split"], text=item["text"]))
    for name, (pattern, match, body) in REGEX_GRADERS.items():
        quoted = pattern.replace("'", "''")
        front = f"---\ntype: regex\npattern: '{quoted}'\nflags: i\nmatch: {match}\n---\n\n{body}\n"
        (graders / f"{name}.md").write_text(front)
    (graders / "keeps-meaning.md").write_text(MEANING.format(text=item["text"]))


def main():
    if CASES.exists():
        shutil.rmtree(CASES)
    CASES.mkdir()
    for item in json.loads((STUDY / "paragraphs.json").read_text()):
        write_case(item)
    print(f"wrote {len(list(CASES.iterdir()))} cases")


main()
