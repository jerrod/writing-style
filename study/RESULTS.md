# Writing study results

Each model rewrote the 16 test paragraphs once per arm, following `study/PROTOCOL.md`. The original paragraphs have a median reading grade of 10.0.

| Model | Arm | Kept meaning | 95% interval | Median reading grade | Cost |
|---|---|---|---|---|---|
| Fable 5.2 | plugin | 12/16 | 51%–90% | 6.1 | $3.28 |
| Fable 5.2 | none | 14/16 | 64%–97% | 8.4 | $2.21 |
| Fable 5.2 | one-line | 13/16 | 57%–93% | 6.3 | $2.01 |
| Opus 5.5 | plugin | 12/16 | 51%–90% | 6.2 | $1.22 |
| Opus 5.5 | none | 13/16 | 57%–93% | 7.5 | $0.89 |
| Opus 5.5 | one-line | 14/16 | 64%–97% | 5.9 | $0.89 |
| Sonnet 5.5 | plugin | 13/16 | 57%–93% | 6.7 | $0.55 |
| Sonnet 5.5 | none | 13/16 | 57%–93% | 8.7 | $0.44 |
| Sonnet 5.5 | one-line | 13/16 | 57%–93% | 5.7 | $0.45 |
| Haiku 5.5 | plugin | 13/16 | 57%–93% | 6.8 | $0.10 |
| Haiku 5.5 | none | 14/16 | 64%–97% | 8.4 | $0.07 |
| Haiku 5.5 | one-line | 13/16 | 57%–93% | 7.0 | $0.09 |

Each row of the next table counts the paragraphs where one arm did better than the other. Holm's correction covers all 16 tests.

| Model | Outcome | Comparison | Plugin better | Other better | Holm p |
|---|---|---|---|---|---|
| Fable 5.2 | reading grade | plugin vs none | 15 | 0 | 0.001 |
| Fable 5.2 | reading grade | plugin vs one-line | 9 | 6 | 1 |
| Fable 5.2 | kept meaning | plugin vs none | 1 | 3 | 1 |
| Fable 5.2 | kept meaning | plugin vs one-line | 2 | 3 | 1 |
| Opus 5.5 | reading grade | plugin vs none | 15 | 1 | 0.008 |
| Opus 5.5 | reading grade | plugin vs one-line | 9 | 7 | 1 |
| Opus 5.5 | kept meaning | plugin vs none | 2 | 3 | 1 |
| Opus 5.5 | kept meaning | plugin vs one-line | 1 | 3 | 1 |
| Sonnet 5.5 | reading grade | plugin vs none | 15 | 1 | 0.008 |
| Sonnet 5.5 | reading grade | plugin vs one-line | 4 | 12 | 0.92 |
| Sonnet 5.5 | kept meaning | plugin vs none | 0 | 0 | 1 |
| Sonnet 5.5 | kept meaning | plugin vs one-line | 2 | 2 | 1 |
| Haiku 5.5 | reading grade | plugin vs none | 14 | 2 | 0.054 |
| Haiku 5.5 | reading grade | plugin vs one-line | 8 | 8 | 1 |
| Haiku 5.5 | kept meaning | plugin vs none | 0 | 1 | 1 |
| Haiku 5.5 | kept meaning | plugin vs one-line | 2 | 2 | 1 |

- The plugin lowered the reading grade against no plugin on Fable 5.2, Opus 5.5 and Sonnet 5.5. On Haiku 5.5 it did better on 14 of 16 paragraphs, but the corrected p of 0.054 misses the 0.05 bar.
- The one-line hook lowered the reading grade about as much as the plugin. No model showed a difference between them.
- No arm kept the meaning more or less often than another. Every arm kept it on 12 to 14 of 16 paragraphs.
- The plugin arm cost 25% to 48% more than no plugin.

The reading grade measures sentence and word length, which the one-line hook asks for directly. This study doesn't measure the plugin's other rules.
