---
description: Review changes, commit them with the given message, then rebase on main
---

Review the current project diff first. Then stage all project changes, including
untracked files, and commit them using `$ARGUMENTS` as the commit message.

After the commit succeeds, run `git pull --rebase origin main`.
