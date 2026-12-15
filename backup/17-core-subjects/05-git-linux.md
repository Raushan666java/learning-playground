# Git & Linux — Complete Guide

---

## Learning Objectives
- Master Git commands
- Learn Linux basics
- Understand version control
- Master interview questions

---

## 1. Git Basics

### What is Git?
```
Distributed version control system
Tracks changes in code
Collaboration tool
```

### Git Commands
```bash
# Initialize repository
git init

# Clone repository
git clone <url>

# Check status
git status

# Add files
git add <file>
git add .

# Commit
git commit -m "message"

# Push
git push origin main

# Pull
git pull origin main
```

---

## 2. Branching

```bash
# Create branch
git branch <branch-name>

# Switch branch
git checkout <branch-name>
git switch <branch-name>

# Create and switch
git checkout -b <branch-name>

# List branches
git branch

# Delete branch
git branch -d <branch-name>

# Merge branch
git merge <branch-name>
```

---

## 3. Stashing

```bash
# Stash changes
git stash

# List stashes
git stash list

# Apply stash
git stash apply

# Drop stash
git stash drop
```

---

## 4. History

```bash
# View history
git log

# View history (compact)
git log --oneline

# View changes
git diff

# View specific commit
git show <commit-hash>

# Undo changes
git revert <commit-hash>

# Reset to commit
git reset <commit-hash>
```

---

## 5. Remote

```bash
# Add remote
git remote add origin <url>

# List remotes
git remote -v

# Remove remote
git remote remove origin

# Fetch
git fetch origin

# Pull
git pull origin main

# Push
git push origin main
```

---

## 6. Linux Basics

### File Commands
```bash
# List files
ls
ls -la

# Change directory
cd <directory>

# Print working directory
pwd

# Create directory
mkdir <directory>

# Remove file
rm <file>

# Remove directory
rm -r <directory>

# Copy
cp <source> <destination>

# Move
mv <source> <destination>

# Touch (create file)
touch <file>
```

### Text Commands
```bash
# View file
cat <file>

# View first 10 lines
head <file>

# View last 10 lines
tail <file>

# Search in file
grep "pattern" <file>

# Count lines
wc -l <file>
```

### Permission Commands
```bash
# Change permissions
chmod 755 <file>

# Change owner
chown user:group <file>

# View permissions
ls -la
```

### Process Commands
```bash
# List processes
ps aux

# Kill process
kill <pid>

# Force kill
kill -9 <pid>

# Background process
<command> &

# Top processes
top
```

### Network Commands
```bash
# Check network
ifconfig

# Ping
ping <host>

# Curl
curl <url>

# SSH
ssh user@host
```

---

## 7. Git Workflow

```
Working Directory → Staging Area → Repository
     (git add)         (git commit)
```

### Standard Workflow
```
1. Make changes
2. git add .
3. git commit -m "message"
4. git push origin main
```

### Feature Branch Workflow
```
1. git checkout -b feature
2. Make changes
3. git add .
4. git commit -m "feature"
5. git push origin feature
6. Create Pull Request
7. Merge to main
```

---

## 8. Gitignore

```
# Ignore files
*.log
*.tmp
node_modules/
.env
```

---

## 9. Git Rebase vs Merge

Both integrate a feature branch into main, but they produce different histories.

### Merge (before → after)
```
Before:                     After (merge):
    A---B---C (feature)         A---B---C---M (feature)
   /                           /         /
D---E---F (main)             D---E---F---

M is a merge commit that preserves both histories.
```

### Rebase (before → after)
```
Before:                     After (rebase):
    A---B---C (feature)         D---E---F---A'---B'---C' (feature)
   /                                    (rewritten, linear)
D---E---F (main)

feature is replayed on top of main; history is linear but commits are rewritten
(A→A', B→B', C→C' have new hashes).
```

Which to use:
- **Merge**: preserves true history, safe on shared branches, produces merge commits.
- **Rebase**: clean linear history, but rewrites commits — never rebase a branch others have
  based work on, or you will create confusing duplicates and conflicts.

### Rebase Workflow
```bash
git checkout feature
git rebase main          # replay feature commits on top of latest main
git checkout main
git merge feature        # now a fast-forward
```

---

## 10. Cherry-Pick, Stash, Reflog

### Cherry-Pick
Apply a single commit from one branch onto another without merging the whole branch:
```bash
git cherry-pick abc1234      # copy commit abc1234 onto current HEAD
```
Useful to hotfix a single change across branches.

### Stash & Pop
Temporarily set aside uncommitted work:
```bash
git stash                  # save working directory changes
git stash list
git stash pop              # reapply and drop
git stash apply            # reapply but keep in the stash list
git stash drop stash@{0}   # delete a specific stash
```
Useful when you must switch branches but cannot commit yet.

### Reflog Recovery
If you accidentally reset or lost a commit, `git reflog` tracks every movement of HEAD:
```bash
git reflog                 # show history of HEAD moves
# 098f6b4 HEAD@{0}: reset: moving to 1234
# abc1234 HEAD@{1}: commit: fixed bug
git reset --hard abc1234   # recover to the lost commit
```
Reflog is local-only and does not survive a fresh clone, but it is a lifesaver for accidental
`reset --hard` or deleted branches.

---

## 11. Force-Push Dangers

```bash
git push --force origin feature      # overwrite remote branch
git push --force-with-lease origin feature  # only overwrite if remote is as expected
```

`--force` blindly overwrites the remote, discarding any commits others pushed. Use
`--force-with-lease`: it aborts if the remote has moved since you last fetched, so you never
clobber someone else's work. Never force-push a shared/main branch.

---

## 12. Git Worktrees

Git lets you check out multiple working directories of the same repo simultaneously:
```bash
git worktree add ../hotfix hotfix-branch
git worktree list
git worktree remove ../hotfix
```
Great for working on a hotfix in a clean directory while your main checkout stays untouched,
and it is the recommended pattern for building a `gh-pages` site (per the project's deploy
notes). It avoids `git stash` ping-ponging.

---

## 13. Linux File Permissions (chmod octal)

Permissions are read(4) write(2) execute(1), summed per user class:
```
rwx = 7, rw- = 6, r-x = 5, r-- = 4, --x = 1, --- = 0
```

```
chmod 755 script.sh
  7 (owner):   rwx
  5 (group):   r-x
  5 (others):  r-x

chmod 644 file.txt
  6 (owner):   rw-
  4 (group):   r--
  4 (others):  r--
```

Special bits:
```
setuid (4xxx)   Runs with the file owner's privileges (e.g. /usr/bin/passwd)
setgid (2xxx)   Runs with the group's privileges; new files inherit the dir's group
sticky  (1xxx)  Only the owner can delete files in the dir (e.g. /tmp)
```

Check with `ls -l`:
```
-rwxr-xr-x  1 user group  4096 Jan 1 12:00 script.sh
│└┬┘└┬┘└┬┘
│type (d=dir, -=file)  owner  group  other
```

---

## 14. find / grep / sed / awk One-Liners

```bash
# Find files by name
find . -name "*.py"

# Find files modified in the last day
find /var/log -mtime -1 -type f

# Find and delete
find . -name "*.tmp" -delete

# Search recursively (case-insensitive)
grep -ri "error" src/

# Show only filenames with matches
grep -rl "TODO" .

# In-place string replacement
sed -i 's/old/new/g' file.txt

# Print lines 5-10
sed -n '5,10p' file.txt

# Sum a column of numbers (awk)
cat sales.txt | awk '{sum += $2} END {print sum}'

# Print column 1 and 3 of a CSV
awk -F, '{print $1, $3}' data.csv
```

Grep finds lines, sed edits streams, awk is a mini language for column/pattern processing.

---

## 15. Pipes, Redirection & Environment Variables

```bash
# Pipes: feed one command's output into the next
ps aux | grep python | wc -l

# Redirect stdout / stderr
ls > out.txt         # stdout to file
ls 2> err.txt        # stderr to file
ls >> out.txt        # append
cmd > /dev/null      # discard output

# Environment variables
export PATH="$PATH:/opt/mybin"
echo $HOME
env                   # show all environment variables
```

### PATH
`PATH` is a `:`-separated list of directories the shell searches for executables when you type a
command without a full path. Security note: a malicious or corrupted directory earlier in PATH
can shadow system binaries, so validate PATH and avoid `.` (current dir) in PATH for root.

### Shell Scripting Mini-Examples

```bash
#!/bin/bash
# Loop over files
for f in *.log; do
  echo "Processing $f"
  grep -c "ERROR" "$f"
done

# Condition
if [ -f "config.ini" ]; then
  echo "config exists"
else
  echo "missing"
fi

# Capture output of a command
count=$(wc -l < data.txt)
echo "lines: $count"
```

Make it executable and run it: `chmod +x run.sh && ./run.sh`.

---

## 16. Process Management

```bash
ps aux                    # snapshot of all processes
top                       # live view, q to quit
kill 1234                 # graceful SIGTERM
kill -9 1234              # force SIGKILL
pkill nginx               # kill by name
jobs                      # list background jobs of this shell
fg                        # bring a background job to foreground
bg                        # resume a stopped job in background
sleep 30 &                # run in background
nohup longtask &          # immune to hangup, keeps running after logout
```

---

## 17. Common Mistakes

- **`git pull` vs `git fetch`**: many think pull just downloads; it downloads and merges/rebases.
- **Force-push without `--force-with-lease`**: risking someone else's commits.
- **Rebasing shared branches**: rewriting history others depend on.
- **Using `git reset --hard` and losing work**: check `git stash` / `git reflog` first.
- **`rm -rf` in the wrong directory**: especially `/` or the worktree root glob that deletes the
  hidden `.git` file (per the project's own deploy warning).
- **Forgetting `-r` on `rm`/`cp` for directories**, or using `-f` that suppresses prompts.
- **Not quoting file names with spaces** in shell scripts.
- **Confusing `>` (overwrite) with `>>` (append)** when redirecting.

---

## Interview Questions

### Q1: What is Git?
**Answer:** Distributed version control system for tracking changes in code.

### Q2: What is the difference between git pull and git fetch?
**Answer:** fetch downloads changes, pull downloads and merges changes.

### Q3: What is a branch?
**Answer:** Independent line of development. Allows parallel work.

### Q4: What is a merge conflict?
**Answer:** When Git can't automatically merge changes. Manual resolution needed.

### Q5: What is git stash?
**Answer:** Temporarily saves changes for later use.

### Q6: What is the difference between git merge and git rebase?
**Answer:** merge creates merge commit, rebase rewrites history for linear graph.

### Q7: What is a Pull Request?
**Answer:** Request to merge changes. Used for code review.

### Q8: What is git cherry-pick?
**Answer:** Apply specific commit from one branch to another.

### Q9: What is git reflog?
**Answer:** Reference log. Shows all changes to HEAD.

### Q10: What is the difference between git reset and git revert?
**Answer:** reset undoes changes, revert creates new commit undoing changes.

### Q11: When should you use git rebase instead of git merge?
**Answer:** Use rebase when you want a clean, linear history and the branch is local (not shared).
Never rebase a branch others have based work on. Merge preserves true history and is safe on
shared branches but produces merge commits.

### Q12: What is git reflog and how do you use it to recover lost commits?
**Answer:** Reflog records every move of HEAD (commits, resets, checkouts). If you accidentally
reset or delete a branch, run `git reflog`, find the commit hash, and `git reset --hard <hash>`
to restore it. It is local-only.

### Q13: What do the octal permissions 755 and 644 mean?
**Answer:** 755 = rwxr-xr-x: owner read/write/execute, group and others read/execute. Used for
scripts/binaries. 644 = rw-r--r--: owner read/write, group and others read-only. Used for
regular files.

### Q14: How do pipes and redirection differ?
**Answer:** Pipes (`|`) connect the stdout of one command to the stdin of the next command.
Redirection (`>`, `>>`, `2>`) sends output to or from files. You can combine them, e.g.
`grep error app.log | wc -l`.

### Q15: What is the difference between `kill`, `kill -9`, and `pkill`?
**Answer:** `kill <pid>` sends SIGTERM (graceful, the process may clean up). `kill -9 <pid>`
sends SIGKILL (immediate, cannot be caught). `pkill <name>` kills by process name rather than PID.

---

## Exercises

1. Given two branches where main has commits D→E→F and feature has A→B→C from base E, draw the
   resulting history after (a) `git merge feature` and (b) rebasing feature onto main. Note the
   difference in merge commits and commit hashes.
2. A teammate accidentally ran `git reset --hard HEAD~3` and lost three commits. Write the exact
   commands to recover them using reflog.
3. Create a `.gitignore` that ignores `node_modules/`, `*.log`, `.env`, and `dist/`, then explain
   why you would not commit `.env`.
4. Use `find`, `grep`, and `sed` to locate every file containing `FIXME` under `src/`, list them,
   then replace `FIXME` with `TODO` in place.
5. Write a shell script that prints the count of lines, words, and error lines of `/var/log/app.log`
   and exits with a nonzero code if there are errors.
6. Explain why `git push --force-with-lease` is safer than `git push --force`, and write the
   command to safely force-push a feature branch.

## Summary

```
Git Commands           Linux Commands
────────────────────────────────────────
git init               ls, cd, pwd
git add                mkdir, rm, cp
git commit             cat, head, tail
git push/pull          chmod, chown
git branch             ps, kill
git merge              top, ifconfig
```
