# Keeping CI lint scope honest

A linter should check source code, not generated or published output.

What helped on a recent site build:

1. Notice which paths the linter is actually scanning.
2. Exclude the published output folder in the linter config.
3. Keep the page itself unchanged when the fix is only about tooling scope.
4. Verify the live page after the config change, not just the CI result.

The lesson: a red CI run is not always a broken page. Sometimes it is the tool looking at the wrong files.
