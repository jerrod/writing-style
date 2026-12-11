---
type: regex
pattern: '<rewrite>(?:(?!</rewrite>)[\s\S])*?\b(is|are|was|were|be|been|being)\s+\w+(ed|en)\s+by\b'
flags: i
match: not_contains
---

No sentence in the rewrite uses passive voice with "by".
