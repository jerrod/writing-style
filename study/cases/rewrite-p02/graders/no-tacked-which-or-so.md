---
type: regex
pattern: '<rewrite>(?:(?!</rewrite>)[\s\S])*?(,\s+which\b|[,;]\s+so\s)'
flags: i
match: not_contains
---

No sentence in the rewrite tacks a second point on with ", which" or ", so".
