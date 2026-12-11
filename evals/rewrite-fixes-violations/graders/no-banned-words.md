---
type: regex
pattern: '<rewrite>(?:(?!</rewrite>)[\s\S])*?\b(this page|revamp\w*|leverag\w*|absorb\w*|utiliz\w*|actually|in practice|below|above)\b'
flags: i
match: not_contains
---

The rewritten paragraph uses none of the words the rules ban.
