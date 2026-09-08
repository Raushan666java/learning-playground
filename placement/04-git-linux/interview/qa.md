# Git & Linux — Interview Q&A

## Q1: What's the difference between merge and rebase?
**A**: Merge creates a new commit joining two branch histories, preserving the exact timeline with a merge commit. Rebase rewrites commit history by replaying one branch's commits onto another, creating a linear history. Use merge for public/shared branches (preserves history). Use rebase for local cleanup before pushing (cleaner log). Golden rule: never rebase commits that have been pushed to a shared branch.

## Q2: How do you resolve a merge conflict?
**A**: Git marks conflicting files with <<<<<<<<, =======, and >>>>>>>> markers. Edit files to keep the desired changes, remove the markers, then git add the resolved files. For merge: git commit to finish. For rebase: git rebase --continue. Use git diff to preview conflicts before resolving. Use git mergetool for a visual merge editor. To abort entirely: git merge --abort or git rebase --abort.

## Q3: Explain a typical Git workflow for a team.
**A**: Create a feature branch from main (git checkout -b feature/xyz), commit often with clear messages, push to remote, open a pull request. CI runs tests. Team reviews code. Squash-merge or rebase-merge to main. Delete the feature branch. Deploy from main or release tags. Use conventional commits (feat:, fix:, chore:) for automated changelogs. Protect main with branch protection rules requiring PR reviews.

## Q4: What's the difference between git pull and git fetch?
**A**: git fetch downloads remote commits, branches, and refs without modifying your working directory -- it is safe and non-destructive. git pull is fetch + merge (or fetch + rebase with --rebase), directly updating your current branch. Use git fetch first to review changes before merging. With --prune, fetch also removes stale remote-tracking branches.

## Q5: How do you find a commit that introduced a bug?
**A**: Use git bisect for binary search through commit history: mark a known-good commit (git bisect good abc123) and a known-bad commit (git bisect bad def456). Git checks out a middle commit. Run your test, mark good or bad, and Git narrows down the faulty commit. Automate with: git bisect run pytest tests/test_feature.py. This turns O(n) bisection into O(log n) test runs.

## Q6: What is the grep command and give a useful example?
**A**: grep searches files for lines matching a regex pattern. Useful flags: -r (recursive), -n (line numbers), -i (case-insensitive), -l (file names only), --include (filter by extension). Example: grep -rn "TODO" --include="*.py" . recursively finds all TODO comments in Python files. Combine with find for more control: find . -name "*.py" | xargs grep "import requests".

## Q7: Explain file permissions in Linux (chmod).
**A**: Each file has read (r=4), write (w=2), and execute (x=1) permissions for owner, group, and others. Three digits: owner, group, others. chmod 755 file = rwx for owner, rx for group/others. chmod 644 file = rw for owner, r for group/others. Symbolic mode: chmod +x script.sh adds execute. Use chown to change owner, chgrp for group. Directories need execute permission to be traversed (entered).

## Q8: What do ps, top, and kill do?
**A**: ps lists running processes (ps aux for full detail, ps aux | grep nginx for specific process). top (or htop) shows real-time process stats: CPU, memory, PID, user. kill PID sends SIGTERM (graceful, default). kill -9 PID sends SIGKILL (force, cannot be caught). kill -15 is also SIGTERM. Use pkill by name: pkill -f "python app.py". Use killall to kill all instances of a named process.

## Q9: How would you find the largest files in a directory?
**A**: du -sh * | sort -rh | head -10 shows top 10 largest items. For individual files: find . -type f -exec du -h {} + | sort -rh | head -10. For a specific extension: find . -name "*.log" -exec du -h {} + | sort -rh. Alternatively: du -ah . | sort -rh | head -20 for a mixed view. ncdu is an interactive alternative for exploring disk usage.

## Q10: What is the difference between git reset, git revert, and git restore?
**A**: git reset moves the branch pointer (and optionally the index and working tree) -- dangerous for shared history. --soft resets only HEAD, --mixed (default) also unstages, --hard also discards working changes. git revert creates a new commit that undoes a previous commit -- safe for shared branches. git restore modifies the working tree or index without changing HEAD. Use revert for public mistakes, reset for local cleanup.

## Q11: What is git cherry-pick and when do you use it?
**A**: git cherry-pick <commit-hash> applies a specific commit from one branch onto another. Use it when: a bugfix on main needs to go to a release branch, you accidentally committed to the wrong branch, or you want to selectively apply changes without merging entire branches. Use -n to apply without committing (stage changes manually). Use cherry-pick with a range: git cherry-pick A..C.

## Q12: What is git stash and when should you use it?
**A**: git stash temporarily saves uncommitted changes (working directory and index) and reverts to a clean state. Use when: you need to switch branches quickly, pull changes, or test something without committing half-done work. git stash pop reapplies the most recent stash and removes it. git stash list shows all stashes. git stash apply applies without removing. git stash branch <name> creates a branch from the stash's base commit.

## Q13: What is git reflog and how does it help?
**A**: reflog records every movement of HEAD and branch pointers, including commits that are no longer reachable from any branch (orphaned commits). It is local-only and expires after 90 days. Use it to: recover a branch deleted by accident (git reflog, find the hash, git checkout -b recovered-branch <hash>), undo a bad reset, or find a commit you lost during rebase. Think of it as Git's "undo history."

## Q14: What are the dangers of git push --force?
**A**: force-push rewrites remote history, overwriting commits. Dangers: destroys other developers' work that was based on the overwritten commits, breaks pull requests, and makes the repository history inconsistent. Safer alternative: git push --force-with-lease, which fails if someone else pushed since your last fetch (prevents overwriting unseen commits). Never force-push to main or any shared branch. Force-push is acceptable on personal feature branches.

## Q15: What is a git worktree and why use it?
**A**: git worktree lets you check out multiple branches simultaneously in separate directories from the same repository. Example: git worktree add ../hotfix-branch hotfix. Use it when: you need to work on a hotfix without stashing current work, run tests on another branch while coding, or deploy from gh-pages branch while working on main. Clean up with git worktree remove <path>. It shares the same .git history, saving disk space vs cloning.

## Q16: Explain Linux find, sed, and awk with examples.
**A**: find locates files by criteria: find /var/log -name "*.log" -mtime -7 (modified in last 7 days). find . -type f -size +100M finds large files. sed performs stream editing: sed 's/old/new/g' file replaces all occurrences. sed -i edits in-place. sed -n '10,20p' prints lines 10-20. awk processes structured text: awk '{print $1, $3}' file prints columns 1 and 3. awk -F: '{print $1}' /etc/passwd extracts usernames. Combine: find . -name "*.conf" | xargs sed -i 's/debug=true/debug=false/'.

## Q17: What are Linux pipes and how do they work?
**A**: Pipes (|) connect the stdout of one command to the stdin of the next, allowing command chaining. Example: cat access.log | grep "404" | awk '{print $7}' | sort | uniq -c | sort -rn | head -10 (top 10 URLs returning 404). tee writes to both stdout and a file: ls | tee output.txt. Use xargs to convert stdin into arguments: find . -name "*.tmp" | xargs rm. Pipes enable composable, Unix-style data processing.

## Q18: How do you manage environment variables in Linux?
**A**: View all: env or printenv. Set temporarily: export VAR=value (available to child processes). Set permanently: add to ~/.bashrc or ~/.profile. Remove: unset VAR. Precedence: process-specific > shell > profile. PATH controls where executables are found. Common variables: HOME, USER, SHELL, PATH, LANG. For a single command: VAR=value ./script.sh. Check a specific variable: echo $PATH. Applications often use .env files loaded by tools like direnv or Docker.

## Q19: How do you set up a cron job?
**A**: Edit crontab with crontab -e. Format: minute hour day month weekday command. Examples: 0 9 * * 1-5 /home/user/backup.sh (weekdays at 9 AM), */5 * * * * /home/user/check.sh (every 5 minutes). Use absolute paths and redirect output: 0 2 * * * /usr/bin/python3 /home/user/cron.py >> /var/log/cron.log 2>&1. List jobs: crontab -l. For systemd alternatives, use timers (systemctl list-timers). Use @reboot for startup tasks.

## Q20: How do you use curl and netcat for network debugging?
**A**: curl tests HTTP endpoints: curl -v https://api.example.com/health (verbose output shows headers). curl -X POST -H "Content-Type: application/json" -d '{"key":"val"}' sends JSON. curl -o /dev/null -s -w "%{http_code}" returns only the status code. netcat (nc) tests raw TCP: nc -zv host 80 checks if port 80 is open. nc -l 8080 listens on a port. Use ping for ICMP connectivity, traceroute for path, and dig/nslookup for DNS resolution.

---

## Common Mistakes

**1. Force-pushing to a shared branch**
```bash
# WRONG: destroys teammates' commits
git push --force origin main

# RIGHT: use force-with-lease (checks for remote changes first)
git push --force-with-lease origin main
```

**2. Using chmod 777 on production files**
```bash
# WRONG: world-readable, writable, and executable
chmod 777 /etc/nginx/nginx.conf

# RIGHT: restrict to owner with appropriate permissions
chmod 644 /etc/nginx/nginx.conf
chmod 755 /usr/local/bin/myapp
```

**3. Running rm without checking what you're deleting**
```bash
# WRONG: deletes everything without confirmation
rm -rf /var/log/*

# RIGHT: preview first, then delete
find /var/log -name "*.old" -type f -print   # see what you'll delete
rm -i /var/log/*.old                           # confirm each file
```

**4. Not quoting variables in shell scripts**
```bash
# WRONG: breaks on filenames with spaces
rm $FILE

# RIGHT: always quote variables
rm "$FILE"
```

**5. Committing secrets to Git**
```bash
# WRONG: password in source code
DATABASE_URL="postgres://user:password@host/db"

# RIGHT: use environment variables and .env (add .env to .gitignore)
DATABASE_URL="${DATABASE_URL}"
```

**6. Using git add . when you only want specific files**
```bash
# WRONG: stages everything including untracked files and secrets
git add .

# RIGHT: stage specific files
git add src/main.py tests/test_main.py
```

**7. Ignoring process management in scripts**
```bash
# WRONG: background process dies when terminal closes
python app.py &

# RIGHT: use nohup or a process manager
nohup python app.py > app.log 2>&1 &
# or use systemd / supervisord
```

**8. Not using git bisect when debugging regressions**
```bash
# WRONG: manually checking 50 commits one by one
git log --oneline  # scrolling through commits manually

# RIGHT: automated binary search
git bisect start
git bisect bad HEAD
git bisect good v1.0.0
git bisect run pytest tests/test_regress.py
```

---

## Chapter Quiz (5 MCQ)

**Q1: What does git stash do?**
- A) Permanently deletes uncommitted changes
- B) Temporarily saves uncommitted changes and reverts to clean state
- C) Creates a new branch with uncommitted changes
- D) Pushes uncommitted changes to the remote

**Answer: B**

**Q2: Which command searches files recursively for a pattern?**
- A) grep -r "pattern" .
- B) find "pattern" .
- C) ls -r "pattern"
- D) cat -r "pattern"

**Answer: A**

**Q3: What is the risk of git push --force?**
- A) It deletes your local branch
- B) It overwrites remote history, potentially destroying others' work
- C) It only works on Linux
- D) It creates duplicate commits

**Answer: B**

**Q4: Which chmod command gives the owner read/write and group/others read-only?**
- A) chmod 777
- B) chmod 644
- C) chmod 755
- D) chmod 444

**Answer: B**

**Q5: In a cron expression "0 */2 * * *", what does */2 mean for the hour field?**
- A) Every 2 hours starting at midnight
- B) Only at 2 AM
- C) Every second hour of the day
- D) Both A and C are correct

**Answer: D**

---

## Next

- Continue with [05-fastapi/interview/qa.md](../05-fastapi/interview/qa.md) for FastAPI interview prep
- See [04-git-linux/practice/](../04-git-linux/practice/) for hands-on Git and Linux exercises
- Review the Linux shell scripting guide for deeper command-line proficiency
