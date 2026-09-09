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

---

## Q16: Advanced branching strategies — Gitflow vs trunk-based

**Gitflow:** separate branches for main, develop, feature, release, hotfix. Works for scheduled releases (mobile apps, enterprise). Heavy ceremony: long-lived develop branch, release candidates, hotfix branches backported to main and develop.

**Trunk-based development:** everyone commits to main (or short-lived feature branches merged within hours). Feature flags control rollout. Requires strong CI/CD and feature flags. Preferred by Google, Facebook, and high-velocity teams.

**When to use Gitflow:** infrequent releases, need release branches for QA, multiple concurrent versions. When to use trunk-based: continuous deployment, strong automated testing, team discipline on small commits.

---

## Q17: Understanding /proc filesystem

/proc is a virtual filesystem exposing kernel and process information. Key files:

```bash
/proc/cpuinfo          # CPU model, cores, flags
/proc/meminfo          # total/free/buffers/cached memory
/proc/<pid>/status     # process status (VmRSS, threads)
/proc/<pid>/maps       # memory layout (shared libs, heap, stack)
/proc/<pid>/fd         # open file descriptors
/proc/loadavg          # 1/5/15 min load averages
/proc/sys/             # kernel tunables (sysctl)
```

Use `cat /proc/self/status` to inspect the current process. `sysctl -a` reads/writes /proc/sys values at runtime. Useful for debugging memory leaks (check VmRSS over time) and understanding process limits (check ulimit -a vs /proc/self/limits).

---

## Q18: Linux signals — when to use each

| Signal | Number | Default Action | Use Case |
|--------|--------|----------------|----------|
| SIGHUP | 1 | Terminate | Reload config (for daemons that handle it) |
| SIGINT | 2 | Terminate | Ctrl+C — graceful shutdown |
| SIGQUIT | 3 | Core dump | Ctrl+\ — debug with core dump |
| SIGTERM | 15 | Terminate | Default kill signal — graceful shutdown |
| SIGKILL | 9 | Terminate | Force kill — cannot be caught or ignored |
| SIGUSR1 | 10 | Terminate | App-defined (e.g., reopen logs) |
| SIGUSR2 | 12 | Terminate | App-defined (e.g., graceful restart) |
| SIGPIPE | 13 | Terminate | Broken pipe — common in networking |
| SIGALRM | 14 | Terminate | Timer expired |

```bash
# Graceful shutdown: SIGTERM (allows cleanup)
kill -15 <PID>

# Force kill: SIGKILL (last resort, no cleanup)
kill -9 <PID>

# Send custom signal for log rotation
kill -USR1 <nginx_pid>  # nginx reopens log files
```

Key insight: most well-behaved daemons handle SIGTERM by shutting down gracefully (closing DB connections, flushing buffers). SIGKILL should only be used when SIGTERM is ignored.

---

## Q19: Linux memory management — OOM killer and memory limits

When Linux runs out of physical memory and swap, the OOM (Out of Memory) killer selects a process to terminate based on its oom_score. Check with `cat /proc/<pid>/oom_score`. Processes using the most memory get the highest score.

```bash
# Check current OOM scores
for pid in /proc/[0-9]*/oom_score; do
    echo "$(cat $pid) $(cat $(dirname $pid)/comm)"
done | sort -rn | head -5

# Protect critical processes (reduce OOM score)
echo -17 > /proc/<pid>/oom_adj  # -1000 to +1000

# Set memory limits with cgroups or ulimit
ulimit -v 512000  # limit virtual memory to 500MB
```

In containers (Docker/K8s), memory limits are enforced by cgroups. If a container exceeds its memory limit, it gets OOM-killed by the kernel. Set appropriate memory limits in Docker: `docker run --memory=512m` or K8s: `resources.limits.memory: "512Mi"`.

---

## Q20: Network debugging workflow on Linux

A systematic approach to diagnose network issues:

```bash
# Step 1: Check connectivity
ping -c 3 api.example.com

# Step 2: Check DNS resolution
dig api.example.com +short
nslookup api.example.com

# Step 3: Check routing
traceroute api.example.com
ip route show

# Step 4: Check port connectivity
nc -zv api.example.com 443

# Step 5: Check local socket state
ss -tunap | grep :443
netstat -an | grep ESTABLISHED

# Step 6: Capture traffic
sudo tcpdump -i eth0 host api.example.com -w capture.pcap

# Step 7: Check firewall
sudo iptables -L -n
sudo ufw status
```

The layered approach mirrors the network stack: physical → link → network → transport → application. Start with ping (ICMP), then DNS, then routing, then port connectivity, then packet capture for deep inspection.

---

## Q21: Understanding strace for system call debugging

strace traces system calls made by a process. Essential for debugging when you don't have the source code or when diagnosing I/O issues.

```bash
# Trace a command
strace ls /tmp

# Trace a running process
strace -p <PID>

# Filter by syscall type
strace -e trace=network curl https://api.example.com
strace -e trace=file python app.py    # file operations only

# Count time spent in syscalls
strace -c python app.py

# Output to file for analysis
strace -o trace.log -f python app.py  # -f follows child processes
```

Common use cases: finding which files a program tries to open, diagnosing "file not found" errors, identifying slow network calls, finding shared library loading issues, and understanding permission problems (look for EACCES in the output).

---

## Q22: Advanced grep patterns for backend engineers

```bash
# Exclude directories
grep -rn "TODO" --exclude-dir={node_modules,.git,__pycache__} .

# Multiple patterns
grep -rn "error\|warning\|critical" /var/log/app/

# Context lines (before/after match)
grep -B2 -A5 "Exception" app.log

# Count matches per file
grep -rc "deprecated" src/ | grep -v ":0$"

# Only match the pattern (no filename/line noise)
grep -oh "TODO-[0-9]*" src/ | sort -u

# Perl-compatible regex (lookahead, lookbehind)
grep -P "error(?=.*timeout)" app.log
grep -P "IP: \K[\d.]+" access.log  # \K resets match start
```

Combine with find for type-based filtering:
```bash
find . -name "*.py" -exec grep -l "async def" {} \;
find . -name "*.log" -mtime -1 -exec grep -c "ERROR" {} \;
```

---

## Q23: Mount filesystems and understand /etc/fstab

Mount attaches a filesystem to the directory tree. /etc/fstab defines mount points for boot and manual mounting.

```bash
# Manual mount
sudo mount /dev/sdb1 /mnt/data
sudo mount -t nfs server:/share /mnt/nfs

# Check current mounts
mount | grep sdb
findmnt --type ext4

# /etc/fstab entry
# <device>    <mount>    <type>    <options>         <dump> <pass>
/dev/sdb1     /mnt/data  ext4      defaults,noatime  0      2
server:/share /mnt/nfs   nfs       defaults,soft     0      0

# Mount all from fstab
sudo mount -a

# Unmount
sudo umount /mnt/data
# If busy: fuser -km /mnt/data  # kill processes using it
```

Options that matter: `noatime` (skip access-time updates, faster for databases), `nofail` (don't block boot if device missing), `defaults` (rw,suid,dev,exec,auto,nouser,async).

---

## Q24: iptables basics for firewall management

iptables is the classic Linux packet filtering framework (nftables is its successor).

```bash
# View current rules
sudo iptables -L -n -v

# Allow HTTP/HTTPS
sudo iptables -A INPUT -p tcp --dport 80 -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 443 -j ACCEPT

# Allow SSH only from specific IP
sudo iptables -A INPUT -p tcp --dport 22 -s 192.168.1.100 -j ACCEPT

# Drop all other incoming traffic
sudo iptables -P INPUT DROP

# Allow established connections
sudo iptables -A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT

# Save rules (Debian/Ubuntu)
sudo iptables-save > /etc/iptables/rules.v4

# Modern alternative: ufw (Uncomplicated Firewall)
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw enable
```

Key concepts: chains (INPUT, OUTPUT, FORWARD), targets (ACCEPT, DROP, REJECT), and rule ordering (first match wins). In production, prefer security groups (AWS) or cloud firewalls over manual iptables management.

---

## Common Mistakes

**1. Not understanding signal propagation through process groups**
```bash
# WRONG: killing only the parent process (children become orphans)
kill -15 <parent_pid>

# RIGHT: kill the entire process group
kill -- -<process_group_id>
# or use pkill to kill by name/pattern
pkill -f "python app.py"
```

**2. Confusing symlinks with hard links**
```bash
# WRONG: assuming symlink deletion removes the original
ln -s /data/original.txt link.txt
rm link.txt   # deletes the symlink, original is fine

# Hard link: same inode, deleting one doesn't affect the other
ln /data/original.txt hardlink.txt
rm original.txt  # hardlink.txt still works (same inode)
```

**3. Not using lsof to find who holds a file descriptor**
```bash
# WRONG: "device is busy" with no indication of what process
sudo umount /mnt/data

# RIGHT: find what's using the mount
lsof +D /mnt/data
# or
fuser -vm /mnt/data
```

**4. Forgetting that cron jobs don't inherit shell environment**
```bash
# WRONG: cron uses minimal PATH, can't find python/node
python /app/script.py

# RIGHT: use full paths
/usr/bin/python3 /app/script.py
# or source the profile
source ~/.bashrc && python3 /app/script.py
```

**5. Running strace on production without understanding performance impact**
```bash
# WRONG: attaching strace to a high-traffic production server
strace -p <PID>   # adds ~5-10% overhead, can cause latency spikes

# RIGHT: use for debugging only, detach quickly, or use perf instead
timeout 5 strace -p <PID> -e trace=network  # auto-detach after 5s
```

---

## Chapter Quiz (5 MCQ)

**Q1: What does `strace -e trace=file python app.py` show?**
- A) Network syscalls only
- B) File-related syscalls (open, read, write, stat)
- C) All syscalls with timing
- D) Memory mapping operations

**Answer: B**

**Q2: In iptables, what does `-P INPUT DROP` do?**
- A) Drops all incoming packets that don't match any rule
- B) Drops only invalid packets
- C) Enables logging for dropped packets
- D) Applies to OUTPUT only

**Answer: A**

**Q3: Which signal cannot be caught or ignored by a process?**
- A) SIGTERM
- B) SIGINT
- C) SIGKILL
- D) SIGUSR1

**Answer: C**

**Q4: What does `/proc/<pid>/oom_score` indicate?**
- A) Process priority for CPU scheduling
- B) Likelihood of being killed by the OOM killer
- C) Memory usage percentage
- D) Number of open file descriptors

**Answer: B**

**Q5: In `/etc/fstab`, what does the `noatime` mount option do?**
- A) Prevents the filesystem from being mounted at boot
- B) Disables access-time updates on files
- C) Makes the filesystem read-only
- D) Enables asynchronous I/O

**Answer: B**

---

## Summary

Deep Git/Linux questions test understanding of internals, not just commands. Git internals (reflog, object model, hooks, worktree) separate seniors from juniors. Linux internals (/proc, signals, OOM killer, strace, iptables) are the diagnostics toolkit for production debugging. The signal table and /proc walkthrough are frequently asked in system engineer interviews.

## Key Takeaways

- `strace` is the first tool for diagnosing "why isn't my program working" when you lack source code or logs.
- SIGTERM (15) for graceful shutdown, SIGKILL (9) as last resort — most processes handle SIGTERM cleanly.
- /proc exposes everything: process memory maps, open file descriptors, CPU info, and kernel tunables.
- Gitflow suits scheduled releases; trunk-based development suits continuous deployment.
- iptables rule ordering matters — first match wins; always allow ESTABLISHED connections before DROP.
- /etc/fstab `nofail` prevents boot hangs when a network mount is unreachable.
- Use `lsof +D` and `fuser` to find which process holds a file or mount busy.

---

## Next

- Continue with [05-fastapi/interview/qa.md](../05-fastapi/interview/qa.md) for FastAPI interview prep
- See [04-git-linux/practice/](../04-git-linux/practice/) for hands-on Git and Linux exercises
- Review the Linux shell scripting guide for deeper command-line proficiency
