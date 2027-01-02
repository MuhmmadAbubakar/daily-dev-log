# Recovering work with git reflog

`git reflog` lists where HEAD has been, including commits no branch points to anymore.

1. Run `git reflog` and find the lost commit hash.
2. Create a safety branch: `git branch rescue <hash>`.
3. Inspect it before merging anything back.

Useful after a bad reset, as long as the objects have not been garbage collected.
