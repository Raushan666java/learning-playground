# Git & Linux Interview Q&A — Deep Dive

> 15 questions with detailed answers for backend/AI-ML engineer interviews.

---

## Q1: git rebase vs git merge — when do you use each?

**Merge** preserves history. Creates a merge commit. Non-destructive.
**Rebase** rewrites history. Places your commits on top of target branch. Linear history.

```bash
# Merge
git checkout feature && git merge main

# Rebase
git checkout feature && git rebase main
```

**Use merge:** Shared branches (main, develop). Preserves who did what.
**Use rebase:** Local feature branches before PR. Clean linear history.
**Golden rule:** Never rebase branches others have pulled.

**Interactive rebase:** Squash messy commits before PR:
```bash
git rebase -i HEAD~5  # pick, squash, reword, fixup
```

---

## Q2: git cherry-pick — when and why?

Apply a specific commit from one branch to another.

```bash
git cherry-pick abc1234
git cherry-pick abc1234..def5678  # range
```

**Use cases:** Backport bugfix to release branch, apply specific feature without merging entire branch, recover accidentally reverted commit.

---

## Q3: How do you resolve merge conflicts?

1. `git status` shows conflicting files
2. Open files, find `<<<<<<<`, `=======`, `>>>>>>>`
3. Edit to resolve
4. `git add <file>` to mark resolved
5. `git commit` to complete

**Prevention:** Pull frequently, keep feature branches short-lived, small focused commits.

---

## Q4: git stash — when and how?

Temporarily shelve uncommitted changes.

```bash
git stash push -m "WIP"     # stash with message
git stash list               # list all stashes
git stash pop                # apply and remove
git stash apply              # apply without removing
```

**When:** Switch branches with dirty working directory, quick context switches.

---

## Q5: git bisect — find bugs with binary search

```bash
git bisect start
git bisect bad               # current is broken
git bisect good abc1234      # this was working
# Test each middle commit
git bisect good   # or git bisect bad
git bisect reset  # return to normal
```

**Automated:** `git bisect run python test_script.py`

---

## Q6: git reset vs revert vs checkout

| Command | Effect | Safe for shared? |
|---------|--------|-----------------|
| `git reset --soft HEAD~1` | Undo commit, keep staged | No (rewrites history) |
| `git reset --hard HEAD~1` | Undo commit, discard changes | No (destructive) |
| `git revert abc1234` | New commit undoing previous | Yes (additive) |
| `git switch branch` | Move HEAD | Yes (non-destructive) |

---

## Q7: Git hooks for pre-commit checks

```bash
# .git/hooks/pre-commit
#!/bin/bash
python -m flake8 . && python -m mypy .
```

**Better:** Use pre-commit framework:
```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/psf/black
    hooks: [{id: black}]
```

---

## Q8: Git tags

```bash
git tag -a v1.0.0 -m "Release 1.0.0"  # annotated (preferred)
git tag v1.0.0                           # lightweight
git push origin v1.0.0                   # push specific tag
git push origin --tags                   # push all tags
```

---

## Q9: Essential Linux commands for backend engineers

**Files:** `find`, `grep -rn`, `tail -f`, `cut`, `sort | uniq -c`
**Processes:** `ps aux | grep`, `kill -9`, `top -o %MEM`, `nohup`
**Network:** `netstat -tlnp`, `curl -I`, `ss -tunap`
**Disk:** `du -sh`, `df -h`, `lsof +D`

---

## Q10: Troubleshoot production Linux server

```bash
uptime                    # load average
free -h                   # memory
df -h                     # disk
journalctl -u my-service --since "1 hour ago"  # logs
ss -tlnp                  # listening ports
iostat -x 1 5             # disk I/O
```

---

## Q11: Crontab syntax

```
minute hour day month weekday command
30 2 * * * /usr/bin/python /app/cleanup.py     # daily at 2:30 AM
*/5 * * * * /usr/bin/python /app/check.py      # every 5 minutes
0 9 * * 1-5 /usr/bin/python /app/report.py     # weekdays at 9 AM
```

Special: `@reboot`, `@daily`, `@weekly`, `@monthly`.

---

## Q12: File permissions

```
-rw-r--r-- 1 user group 4096 Jan 15 file.txt
 │││ │││ │││
 owner: rw- | group: r-- | others: r--
```

Numeric: 4=read, 2=write, 1=execute. 755=rwxr-xr-x, 644=rw-r--r--.

```bash
chmod 755 script.sh
chown user:group file.txt
```

---

## Q13: SSH key-based authentication

```bash
ssh-keygen -t ed25519 -C "email@example.com"
ssh-copy-id user@server-ip
ssh user@server-ip  # no password needed
```

SSH config (`~/.ssh/config`):
```
Host prod
    HostName 192.168.1.100
    User deploy
    IdentityFile ~/.ssh/id_ed25519
```

---

## Q14: Performance debugging on Linux

**CPU:** `top -Hp <PID>`, `perf top -p <PID>`, `strace -p <PID> -c`
**Memory:** `pmap -x <PID>`, `valgrind --leak-check=full`
**Network:** `tcpdump -i eth0 port 443`, `traceroute api.example.com`

---

## Q15: systemd services

```bash
systemctl start/stop/restart/status my-service
systemctl enable my-service  # auto-start on boot
journalctl -u my-service -f  # follow logs
```

Service file (`/etc/systemd/system/myapp.service`):
```ini
[Unit]
Description=My FastAPI App
After=network.target

[Service]
User=deploy
WorkingDirectory=/app
ExecStart=/usr/bin/uvicorn main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```
