# Git & Linux — Interview Q&A

## Q1: What's the difference between merge and rebase?
**A**: Merge creates a new commit joining two branch histories, preserving the exact timeline. Rebase rewrites commit history by replaying one branch's commits onto another, creating a linear history. Use merge for public branches, rebase for local cleanup before pushing.

## Q2: How do you resolve a merge conflict?
**A**: Git marks conflicting files with `<<<<<<<`, `=======`, and `>>>>>>>` sections. Edit the files to keep the desired changes, remove the conflict markers, then `git add` the resolved files and commit or continue the rebase with `git rebase --continue`.

## Q3: Explain a typical Git workflow for a team.
**A**: Developers create feature branches from `main`, commit changes, push to remote, then open a pull request. After code review and CI passes, they squash-merge to `main` and delete the feature branch. Main deployments trigger from release tags.

## Q4: What's the difference between `git pull` and `git fetch`?
**A**: `git fetch` downloads remote commits and refs without updating your working branch—it's a safe way to see what's new. `git pull` is `fetch` followed by `merge` (or `rebase` with `--rebase`), updating your current branch directly.

## Q5: How do you find a commit that introduced a bug?
**A**: Use `git bisect` with a binary search: mark a known-good commit and a known-bad commit, then `git bisect` checks out commits in between. Run your test at each step, mark `good` or `bad`, and Git narrows down the exact faulty commit.

## Q6: What is the `grep` command and give a useful example?
**A**: `grep` searches files for lines matching a regex pattern. For example, `grep -rn "TODO" --include="*.py" .` recursively finds all TODO comments in Python files, showing line numbers and file paths.

## Q7: Explain file permissions in Linux (chmod).
**A**: Each file has read (r=4), write (w=2), and execute (x=1) permissions for owner, group, and others. `chmod 755 file` sets rwx for owner and rx for group/others. `chmod +x script.sh` adds execute permission.

## Q8: What do `ps`, `top`, and `kill` do?
**A**: `ps` lists running processes with their PIDs. `top` shows real-time process stats (CPU, memory). `kill PID` sends SIGTERM to gracefully terminate a process; `kill -9 PID` sends SIGKILL to force-kill it.

## Q9: How would you find the largest files in a directory?
**A**: Use `du -sh * | sort -rh | head -10` to show the top 10 largest items by size. Or `find . -type f -exec du -h {} + | sort -rh | head -10` for individual files including subdirectories.

## Q10: What is the difference between `git reset`, `git revert`, and `git restore`?
**A**: `git reset` moves the branch pointer and optionally changes the working tree (dangerous for shared history). `git revert` creates a new commit that undoes a previous commit (safe for public branches). `git restore` unstages or discards changes in the working tree.
