### Worktree cleanup

Use git worktree list --porcelain, git status --short --branch and git log
against the confirmed base to inventory each checkout. Check ignored and
untracked files, unique commits, active jobs and linked sessions. Treat unknown
activity as a reason to preserve the checkout. Report disk usage, candidate
paths and risks. Remove only explicitly approved clean inactive worktrees with
git worktree remove, never force removal. Recheck the list and remaining state.
