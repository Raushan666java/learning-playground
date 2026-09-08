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

---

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
