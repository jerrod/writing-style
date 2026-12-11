`bin/eval` runs an eval suite against the plugin and compares each score with a run that has no plugin. The cases check that review finds rule breaks, that rewrite fixes them, that a prompt keeps each rule's reason, and that a coding task runs neither skill.

The README lists how many runs each of ten Claude models passed with the plugin and without it.
