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

## Q21: Explain git object model — blobs, trees, and commits
Git stores everything as objects in `.git/objects`: **blobs** (file contents), **trees** (directories mapping names to blobs/subtrees), **commits** (snapshot pointers with parent, author, message, tree), and **tags** (named pointers to commits). A commit references a tree, which references blobs and subtrees. Two commits that share identical file content share the same blob — this is how Git deduplicates storage. Branches are just named pointers to commits. This model is why Git operations are fast and why "Git only stores snapshots" is the correct mental model (it stores snapshots via a content-addressed object graph).

```
commit (hash)
  ├── tree (root directory)
  │     ├── blob "main.py"
  │     ├── tree "src"
  │     │     └── blob "utils.py"
  │     └── blob "README.md"
  ├── parent (previous commit hash)
  ├── author / committer
  └── message
```

```bash
# Inspect the object graph
git cat-file -t <hash>      # type: commit, tree, blob, tag
git cat-file -p <hash>      # pretty-print the object
git log --graph --oneline   # visualize the commit chain
```

## Q22: What is the difference between a squash merge, a merge commit, and a rebase merge?
**Merge commit**: preserves all individual commits plus a merge commit joining the branch. History records exactly what happened, including parallel development. **Squash merge** (`git merge --squash`): collapses all branch commits into one new commit on the target. Clean linear history, but loses granularity and attribution of individual commits. **Rebase merge** (`git rebase` then fast-forward): rewrites the branch's commits on top of main, then fast-forwards. Linear history with full commit granularity, but the original commit SHAs change. Modern PR workflows (GitHub squash/rebase buttons) combine these patterns.

## Q23: How do you configure git — global vs local, and useful aliases
Git config has three scopes: `--system` (all users, /etc/gitconfig), `--global` (your user, ~/.gitconfig), `--local` (current repo, .git/config). Local overrides global overrides system. Useful aliases: `git config --global alias.co checkout`, `alias.s "status"`, `alias.lg "log --oneline --graph --decorate"`, `alias.last "log -1 HEAD"`. Set user identity: `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"`. Check with `git config --list`. Use `git config --global init.defaultBranch main`.

## Q24: What is .gitignore and how do you manage ignored files?
.gitignore defines patterns that Git should not track. Rules: `/pattern` anchors to the repo root; `dir/` ignores a directory; `*` matches inside a directory but not across `/`; patterns starting with `!` re-include. Use `git check-ignore -v file` to debug why a file is ignored. Once a file is tracked, .gitignore has no effect — you must `git rm --cached file` to untrack it while keeping it on disk.

```bash
# Common .gitignore for a Python/FastAPI project
# __pycache__/
# *.py[cod]
# .venv/
# .env
# *.log
# .pytest_cache/
# .mypy_cache/
# dist/

# Untrack a file but keep it on disk
git rm --cached .env
git commit -m "stop tracking .env"
```

## Q25: What is the difference between `git diff`, `git diff --cached`, `git diff HEAD`, and `git diff main...branch`?
- `git diff` — unstaged changes (working tree vs index).
- `git diff --cached` (or `--staged`) — staged changes (index vs HEAD).
- `git diff HEAD` — everything (staged + unstaged) vs the last commit.
- `git diff main...branch` — changes on branch since it diverged from main (great for PR review).

```bash
git diff                      # unstaged
git diff --cached             # staged
git diff HEAD                 # both
git diff --stat               # summary instead of full diff
git diff main feature -- file.txt  # diff one file between branches
```

## Q26: What are Linux file descriptors and why do you see fd 0, 1, 2?
A file descriptor (fd) is a number the kernel uses to identify an open file, socket, pipe, or device for a process. Standard conventions: 0 = stdin, 1 = stdout, 2 = stderr. Redirection manipulates these: `cmd > file` sends stdout to file, `cmd 2>&1` merges stderr into stdout, `cmd 2>/dev/null` discards stderr, `cmd < file` reads stdin from file. File descriptors beyond 2 come from opening files, sockets, or pipes. `ulimit -n` caps how many a process can open (default 1024 — a common cause of "too many open files" errors in high-traffic apps).

```bash
# Redirection examples
command > output.log     # stdout to file
command 2> error.log     # stderr to file
command > all.log 2>&1   # both to the same file
command 2>/dev/null      # discard errors
command < input.txt      # stdin from file

# See open fds for a process
ls -l /proc/<pid>/fd
# lrwx------ 1 user group 0 ... 0 -> /dev/null
# lrwx------ 1 user group 0 ... 1 -> /var/log/app.log
```

## Q27: Explain `top`/`htop` metrics exactly — load average, CPU%, memory
`uptime` (or the top header) shows load average: the number of runnable + uninterruptible processes averaged over 1/5/15 minutes. Note it is NOT CPU percentage — load 4.0 on an 8-core machine is fine (50% used), on a 2-core machine it is overloaded (200% of one core). CPU% in top is per-core-ish: `100%` on an 8-core box means one full core. iowait% means the CPU is idle waiting on disk — check disk health. Memory: `free -h` — `available` matters more than `free` because the kernel uses free RAM as page cache. Treat `buff/cache` as reclaimable.

```bash
# Correct interpretation
free -h
#               total  used  free  shared  buff/cache  available
# Mem:          31Gi   12Gi  2.1Gi  456Mi      17Gi      17Gi
# available (17Gi) is what new processes get — NOT free (2.1Gi)

# Read load average with context
nproc   # core count — compare load against this
```

## Q28: How do you work with git submodules safely?
Submodules embed one repository inside another (`git submodule add <url> path`). Key commands: `git submodule update --init --recursive` (clone submodules after a fresh checkout), `git submodule foreach git pull` (update all). Pitfalls: submodules pinned to a commit (not a branch) — the parent repo records exactly which commit the submodule should be at, so `git pull` in a submodule alone changes nothing until the parent records it. Moving/deleting submodules is awkward (must `git rm --cached` + edit .gitmodules + `git submodule deinit`). Prefer monorepos or subtrees for most teams; use submodules for third-party pinned dependencies.

```bash
# Clone a repo with submodules
git clone --recurse-submodules <url>

# Update submodules to the recorded commit
git submodule update --init --recursive

# Commit a submodule update within the parent
cd submodule && git checkout v2.0 && cd ..
git add submodule

# Remove a submodule safely
git submodule deinit -f path && git rm -f path
```

## Q29: What are git log, git show, git blame — and what do you use each for?
`git log` walks commit history (filters: `--oneline`, `--graph`, `--author`, `--since`, `-S "string"` to find when a string was added/removed, `-- path` to limit to a file). `git show <commit>` shows one commit's stats + diff. `git blame file` annotates every line with the commit/author that last touched it — the answer to "who broke this line?" `git log -S "trustme" --all` is a favorite debugging trick for deleted code.

```bash
# Find when a specific string was introduced
git log -S "rate_limit" --oneline -- src/

# Who changed line 42 of a file, and what did they do
git blame -L 42,42 main.py
git show abc1234 --stat

# History of just one file
git log --oneline --follow -- src/app/main.py
```

## Q30: How do Linux job control and process management work?
Job control manages foreground/background tasks in a shell: `cmd &` backgrounds a job, `fg` brings it forward, `bg` resumes a stopped job in the background, `Ctrl+Z` suspends the foreground job, `jobs -l` lists jobs. A job that exits when you close the terminal gets SIGHUP — use `nohup` (ignore HUP + redirect) or `disown` to detach it. For real services, systemd is the correct tool; shell job control is for ad-hoc work.

```bash
# Foreground to background
sleep 100
Ctrl+Z                  # suspend
bg                      # resume in background
jobs -l                 # list jobs with PIDs
disown %1               # detach from shell so closing it doesn't kill the job

# Survive terminal exit
nohup python app.py > app.log 2>&1 &

# Wait for a background job
wait %1

# Run a command only if the previous succeeded/failed
cmd1 && echo "ok" || echo "failed"
```

---

## Q31: You just pushed a bad commit to a shared branch. How do you undo it safely?
Two scenarios. (1) The commit is pushed but you are the only person who has pulled: `git revert <sha>` (adds an inverse commit — safe, history stays intact) or, if you fully own the branch, an interactive rebase discarding the commit and `--force-with-lease` push. (2) Teammates already pulled: never rewrite. Use `git revert` and move on. `git revert` is the default answer in interviews for shared branches; `--force-with-lease` is the safer form of `--force` because it aborts if the remote moved since you fetched.

```bash
# Revert the last commit (1: bad, 2: revert)
git revert HEAD

# Revert a specific commit from weeks ago
git revert abc1234 -m 1

# Own the branch and want a clean history
git reset --hard HEAD~1
git push --force-with-lease origin feature

# Inspect what a revert would do before committing it
git revert --no-commit abc1234
```

## Q32: How do you find files by size or time, and archive them?
`find` is the Swiss-army knife: `-size +100M`, `-mtime -7`, `-newer ref`, `-name`, then `-exec`/`-delete`/`-print0 | xargs -0` for safe piping of spaces. Archive with `tar -czf` (gzip), `-j` (bzip2), or `-I zstd` for speed/compression. Backups worth having in production: combine `pg_dump`/`mysqldump` with `tar` and rotation, never just `cp` a live database file.

```bash
# Files over 100MB, sorted by size
find /var/log -type f -size +100M -exec ls -lh {} \; | sort -k5 -h

# Files modified in the last 7 days
find . -type f -mtime -7 -not -path "./.git/*"

# Archive + compress excluding junk huge dirs
tar -czf backup-$(date +%F).tar.gz --exclude=node_modules --exclude=.git ./

# Feed filenames (even with spaces) safely to a command
find . -name "*.log" -print0 | xargs -0 grep -l "ERROR"
```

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

**9. Using git checkout for both switching branches and restoring files**
```bash
# WRONG: git checkout is ambiguous
git checkout feature   # switch branch
git checkout -- file   # restore file

# RIGHT: use the dedicated commands (Git 2.23+)
git switch feature     # switch branch
git restore file       # restore file
```

**10. Forgetting to set correct ownership on deploy directories**
```bash
# WRONG: application can't write to its data dir
# (running as deploy user, dir owned by root)

# RIGHT: set ownership before starting the service
sudo chown -R deploy:deploy /opt/myapp/data
```

**11. Using `rm` with globs that can expand unexpectedly**
```bash
# WRONG: glob expands to nothing → rm -rf "delete:*" error; worse: accidental matches
rm -rf delete:*
# If a file literally named "delete:" exists, you just deleted something else

# RIGHT: protect against glob failure and inspect first
rm -rf -- delete:* 2>/dev/null
find . -maxdepth 1 -name "delete:*" -print
```

**12. Forgetting `git rm --cached` when a file is already tracked**
```bash
# WRONG: adding .env to .gitignore has no effect — it's still tracked
echo ".env" >> .gitignore  # tracked file stays tracked

# RIGHT: untrack it explicitly (keeps the file on disk)
git rm --cached .env
git commit -m "stop tracking .env"
```

**13. Killing a process without checking its PIDs children**
```bash
# WRONG: deleting the app dir while the process still writes to it
kill -9 "$(pgrep -f 'python app.py')"

# RIGHT: graceful shutdown, give time to flush
pkill -TERM -f "python app.py"
sleep 5
pgrep -f "python app.py" | xargs -r kill -9   # force only if still alive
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

## Summary

Git questions test workflow knowledge (merge vs rebase, fetch vs pull, revert vs reset), object-model understanding (blobs/trees/commits, why Git dedupes and keeps history), and safety awareness (force-push risks, shared branch rules, submodule pitfalls). Linux questions focus on practical operations: file permissions, process management, text processing (grep/awk/sed), and network debugging (curl/netcat/dig). The ability to combine commands with pipes for data processing, interpret load average correctly, and handle file descriptors and redirection properly are strong signals of Linux proficiency.

## Key Takeaways

- Never rebase or force-push commits that have been pushed to a shared branch.
- `git fetch` is safe (no side effects); `git pull` is fetch + merge and can cause conflicts.
- Squash merge = one clean commit; rebase merge = linear but changed SHAs; merge commit = full history.
- Git stores snapshots via a content-addressed graph of blobs/trees/commits — deduplication comes from shared blobs.
- `git rm --cached` untracks a file that is already tracked; .gitignore only affects untracked files.
- `chmod 644` for config files, `chmod 755` for executables — never `chmod 777` on production.
- Load average is runnable + uninterruptible processes over 1/5/15 min — compare it against `nproc`, not 100%.
- `free -h`: use `available`, not `free` — the kernel reclaims `buff/cache` under pressure.
- fd 0/1/2 = stdin/stdout/stderr — `2>&1` and `2>/dev/null` are the two redirects you must know cold.
- Quote shell variables (`"$VAR"`) to avoid word splitting on spaces.
- `git reflog` is your safety net — it tracks every HEAD movement for 90 days.
- On shared branches, `git revert` beats force-push; if you must rewrite, always `--force-with-lease`.
- `find -print0 | xargs -0` handles filenames with spaces — always prefer it over raw `xargs` piping.

---

## Next

- Continue with [05-fastapi/interview/qa.md](../05-fastapi/interview/qa.md) for FastAPI interview prep
- See [04-git-linux/practice/](../04-git-linux/practice/) for hands-on Git and Linux exercises
- Review the Linux shell scripting guide for deeper command-line proficiency
