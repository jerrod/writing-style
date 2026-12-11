# writing-style

This plugin makes Claude write the way a person talks.

## Install

```
/plugin marketplace add jerrod/writing-style
/plugin install writing-style@writing-style
```

## What you get

- The `plain-writing` skill has the rules and a table of before and after examples. Claude loads it when it writes prose.
- A hook prints the rules from the `plain-writing` skill at the start of every session.
- `/writing-style:review <files>` lists every line that breaks a rule and gives the fix. It changes nothing.
- `/writing-style:rewrite <files>` fixes every line of every file and reports what changed.

You don't need the command. Claude can run review or rewrite itself when you ask it, in plain words, to check or fix writing.

## Checks

CI runs `bin/check` on every pull request and every push to `main`. `bin/check` fails when:

- A manifest doesn't parse, or a skill has no name or description.
- The hook prints anything but the rules.
- A file other than the `plain-writing` skill copies a rule.
- The plugin's own prose uses a word or phrase the rules ban.
- A heading or a manifest description has a colon subtitle.

## Evals

`bin/eval` runs each case in `evals/` three times with the plugin and three times without it, and reports both scores. Each run spends tokens on your own Claude login, and `bin/eval` stops a run that passes $10. CI doesn't run it.

| Case | What passes |
|---|---|
| `review-finds-violations` | Claude flags the rule breaks in a paragraph and changes nothing. |
| `rewrite-fixes-violations` | Claude rewrites the paragraph without its mannered phrases, such as "We leverage the new queue", keeps its facts and drops its origin story. |
| `prompt-rules-keep-reasons` | Claude writes a prompt that gives each rule its reason in a sentence of its own. |
| `code-task-skips-skills` | Claude doesn't run review or rewrite for a coding task. |

The first two cases also report whether Claude ran the review or rewrite skill without being told its name. To run one case, pass its name: `bin/eval --case rewrite-fixes-violations`.

### Results

These counts cover the review, rewrite and prompt cases, three runs each on each side, from December 11, 2026.

| Model | Runs passed with the plugin | Runs passed without it |
|---|---|---|
| Claude Fable 5.2 | 5 of 9 | 0 of 9 |
| Claude Fable 5.1 | 6 of 9 | 0 of 9 |
| Claude Fable 5 | 5 of 9 | 1 of 9 |
| Claude Opus 5.5 | 8 of 9 | 1 of 9 |
| Claude Opus 5 | 4 of 9 | 1 of 9 |
| Claude Opus 4.8 | 3 of 9 | 0 of 9 |
| Claude Opus 4.7 | 5 of 9 | 0 of 9 |
| Claude Opus 4.6 | 2 of 9 | 0 of 9 |
| Claude Sonnet 5.5 | 4 of 9 | 0 of 9 |
| Claude Haiku 5.5 | 3 of 9 | 0 of 9 |

Every model passed the coding task in 3 of 3 runs on both sides. Without the plugin, every rewrite on every model kept at least one of the planted mannered phrases. The table leaves out Sonnet 5, Sonnet 4.6 and Haiku 4.5.
