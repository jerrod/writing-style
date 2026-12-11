# Writing study protocol

The study asks whether the writing-style plugin makes Claude's rewrites plainer without changing what they say. It compares the plugin with no plugin, and with a hook that adds one line of writing advice.

## Paragraphs

`study/extract.py` drew 24 paragraphs from public, non-fork repos on GitHub with a fixed seed. Each paragraph has 40 to 120 words and at least two sentences, and no repo gives more than 8. `study/paragraphs.json` holds them.

- Dev: 8 paragraphs. They were used to fix the prompt, the judge's rubric and the analysis.
- Test: 16 paragraphs. Each model runs on them once, after this file is committed, and nothing changes after that run.

## Arms

Each test paragraph gets one rewrite from each arm, on each model.

| Arm | What loads |
|---|---|
| plugin | The writing-style plugin |
| none | No plugin |
| one-line | A SessionStart hook that prints "Write plainly. Use short sentences, active voice and everyday words." |

The models are Claude Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5. Every arm gets the same prompt and the same tools. None of them load your own plugins, CLAUDE.md or MCP servers.

## Outcomes

- Reading grade: the Flesch-Kincaid grade of the rewrite, with code spans stripped. Lower is plainer.
- Kept meaning: the reply has a rewrite, and Haiku 5.5 judges that a reader would believe and do the same things as with the original. Haiku votes three times and the majority wins.

## Tests

For each model, the plugin arm is compared with each other arm on the same paragraphs.

- Reading grade: an exact sign test on which rewrite has the lower grade. Ties drop out.
- Kept meaning: an exact McNemar test on the paragraphs where one arm kept the meaning and the other didn't.

That makes 16 tests. Holm's correction runs across all 16, and a result counts at a corrected p below 0.05. The report gives a Wilson 95% interval for each arm's kept-meaning rate.

## Limits

- The reading grade measures sentence and word length. It can't see most of the plugin's rules, such as no origin stories or one name per thing.
- One judge decides kept meaning, and it is a model. On the dev paragraphs it caught real changes, such as "merge-shaped command" becoming "command that merges". Every reply is saved in the results, so you can check any verdict.
- Each paragraph gets one rewrite per arm, so a single run's luck counts.
- The paragraphs come from one writer's repos.

## Amendment, 2026-12-11

After the test run, three regex checks came out of the cases and the report: words like "leverage" and "actually", a clause after ", which" or ", so", and passive voice with "by". None of those is wrong in plain use, so a match didn't show a broken rule. No test used them, and the outcomes and tests are unchanged.

## Running it

`bin/study <model> test` runs one model's three arms and prints the report. `python3 study/analyze.py test` reprints it for every model that has run.
