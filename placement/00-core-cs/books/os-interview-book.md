# Operating Systems — Complete Interview Book

OS is a mandatory placement subject. Service companies ask chapters 1-6 with short answers; product companies ask scenarios (scheduling, deadlock, memory, concurrency).

---

## Chapter 1 — Process & Threads

### Q1. Process vs Thread vs Coroutine?

| | Process | Thread | Coroutine |
|---|---|---|---|
| Memory | own address space | shared within process | shared, single thread |
| Isolation | full | partial (share heap) | cooperative |
| Switching cost | high (context switch + TLB flush) | low | lowest (user-space) |
| Communication | IPC (pipes, sockets, shared memory) | shared memory + locks | await/gather |
| Crash impact | one process crashes, others live | one thread can kill the process | one task can stall all |

**Process = program in execution** (code + data + heap + stack + PCB). **Thread = unit of execution within a process** (own stack + registers, shares code/data/heap).

### Q2. What's in a Process Control Block (PCB)?
PID, process state, program counter, registers, memory limits, open file table, scheduling info, accounting info. The OS's data structure to manage a process.

### Q3. Process states + transitions
New → Ready → Running ↔ Blocked/Waiting → Terminated. (Some add Suspended states for swapping.)

```
New ──admitted──▶ Ready ──scheduler dispatch──▶ Running ──I/O or event──▶ Blocked
                  ▲                              │  ▲                       │
                  └─────────preempt────┐        └───time slice over───────┘
                                      exit ▼
                                    Terminated
```
Must-know: only Ready→Running is the *scheduler's* decision. Running→Ready = preemption (time quantum). Running→Blocked = voluntary wait (I/O).

### Q4. Context switch — what happens?
Save current process's CPU state (registers, PC, PCB) → load next process's state. **Overhead:** pure OS bookkeeping — many switches hurt throughput, hence time quantums and thread pools.

### Q5. How are threads created in Python/Linux?
- Linux: `pthread_create` (POSIX threads), clone() syscall.
- Python: `threading.Thread`, `concurrent.futures.ThreadPoolExecutor` (GIL caveat applies).
- Java: `Thread` / `ExecutorService`.

### Q6. Zombie vs orphan process?
- **Zombie:** child finished, parent hasn't called `wait()` → remains in process table (small footprint, must be reaped).
- **Orphan:** parent died first → adopted by init/systemd (PID 1) and reaped.

---

## Chapter 2 — CPU Scheduling

### Q7. The 4 questions every scheduler answers
1. **When** to switch (preemptive vs non-preemptive)
2. **Who** runs next (policy)
3. **How long** (time quantum)
4. **What's fair** (metrics)

Metrics: **Turnaround time** (finish − arrival), **Waiting time** (total time in Ready), **Response time** (first response − arrival), **Throughput**.

### Q8. FCFS — First Come First Serve
Non-preemptive. Simple, fair-ish, but **convoy effect** (one long job blocks everyone). Example: print queue.

### Q9. SJF — Shortest Job First
Optimal MINIMUM average waiting time — but **starvation** of long jobs and needs future knowledge (impractical pure). Preemptive SJF = **SRTF** (Shortest Remaining Time First) — optimal too.

### Q10. Round Robin (the one to explain best)
Each process gets quantum `q` (e.g., 10 ms), then preempted and moved to tail. Perfect for **time-sharing/interactive systems**. Small q → better response, more context-switch overhead. If q → ∞, degenerates to FCFS.

### Q11. Priority Scheduling
Run highest-priority first; preemptive variant interrupts on higher priority arrival. Problem: **starvation** → fix with *aging* (increase priority with waiting time).

### Q12. MLFQ — Multi-Level Feedback Queue (real OSes)
Multiple queues with different priorities; new processes enter top queue with smallest quantum; jobs that use up their quantum are demoted; I/O-bound jobs stay high (they block, not burn CPU). Aging prevents starvation. This is what Linux CFS approximated (now EEVDF).

### Q13. Which algorithm in practice?
- Batch: SJF/SRTF
- Interactive/time-sharing: Round Robin, MLFQ
- Real-time (RTOS): EDF (Earliest Deadline First) — hard deadlines
- Linux: CFS/EEVDF (fair share based on virtual runtime), plus RT scheduling classes (SCHED_FIFO, SCHED_RR)

### Q14. Worked example (must be able to compute)
Processes P1(0,5) P2(1,3) P3(2,3) P4(3,1) as (arrival, burst). Compute FCFS avg waiting time:
```
P1 runs 0-5 (wait 0), P2 starts at 5 (wait 5-1 = 4), P3 starts at 8 (wait 8-2 = 6), P4 starts at 11 (wait 11-3 = 8)
avg waiting = (0 + 4 + 6 + 8) / 4 = 4.5
```

---

## Chapter 3 — Synchronization & Concurrency

### Q15. Race condition?
Two threads read-modify-write shared data without ordering → interleaving corrupts result. Classic: `balance -= amount` executed by two threads.

### Q16. Critical section requirements (Peterson's conditions)
1. **Mutual exclusion** — only one at a time
2. **Progress** — if critical section free, some waiting process enters
3. **Bounded waiting** — a process waits only a bounded number of entries

### Q17. Mutex vs Semaphore?
- **Mutex:** binary lock, owner concept, only the lock owner unlocks it. `with lock:`.
- **Semaphore:** counter `N` allows N permits; `acquire()` decrements (blocks at 0), `release()` increments. General-purpose signaling (producer-consumer uses `full`/`empty` semaphores). Counting semaphore can be used as a mutex (N=1), but no owner.

### Q18. Producer-Consumer (bounded buffer) — the #1 concurrency question
Need three primitives: `mutex` (protect buffer), `empty` (count empty slots), `full` (count filled slots).
```
Producer: wait(empty); wait(mutex); insert(); signal(mutex); signal(full)
Consumer: wait(full);  wait(mutex); remove(); signal(mutex); signal(empty)
```
Order of waits matters — always wait on the COUNT semaphore first to avoid deadlock.

### Q19. Classic sync problems to name-drop
- **Reader-Writer:** multiple readers or one writer. Writer starvation risk.
- **Dining Philosophers:** 5 philosophers, 5 forks — solutions: pick both forks at once, or asymmetric order, or semaphore limit 4.
- **Sleeping Barber / Readers-First** — same producer-consumer family.

### Q20. Monitors & condition variables
High-level construct: mutual exclusion built-in + `wait()`/`signal()` on conditions — cleaner than raw semaphores. Python: `threading.Condition`; Go: `sync.Cond`; Java: `synchronized` + `wait/notify`.

### Q21. Atomic operations & lock-free
`x += 1` on an int is NOT atomic (read-modify-write). Use `threading.Lock`, `queue.Queue` (thread-safe), `collections.deque` with locks, or CAS (compare-and-swap) hardware instruction for lock-free structures.

---

## Chapter 4 — Deadlocks

### Q22. Definition + 4 necessary conditions (all must hold)
1. **Mutual exclusion** — resource not shareable
2. **Hold and wait** — holding a resource while requesting another
3. **No preemption** — can't forceably take a resource
4. **Circular wait** — cycle of processes waiting on each other

### Q23. Prevention vs avoidance vs detection?

| Strategy | How | Cost |
|---|---|---|
| **Prevention** | break one of the 4 conditions (e.g., request-all-at-once kills hold-and-wait; global resource ordering kills circular wait) | may reduce utilization |
| **Avoidance** | Banker's algorithm — only grant if state stays SAFE | needs future knowledge |
| **Detection + Recovery** | wait-for graph cycle detection; kill/rollback a process | runtime cost, victim selection |

### Q24. Banker's algorithm in one line
Before granting, simulate allocation; if any order of finishing exists (safe sequence), grant; else block the request. Named after bank lending logic — must never grant a loan that can't be repaid.

### Q25. How does Python handle deadlocks?
- `threading.RLock` — re-entrant lock (same thread can acquire again) avoids self-deadlock.
- `with lock:` context manager releases even on exception.
- `queue.Queue.get(timeout=...)` — timeout prevents infinite block.
- `asyncio.wait_for(..., timeout)` — deadline for coroutines.
- PostgreSQL: `lock_timeout`; MySQL deadlock detector rolls back one victim.

---

## Chapter 5 — Memory Management

### Q26. Contiguous vs paged vs segmented?
- **Contiguous:** one block per process — external fragmentation.
- **Paging:** fixed-size pages (4 KB); virtual page → physical frame; no external fragmentation; small internal (last page).
- **Segmentation:** variable-size logical segments (code/data/stack); matches program structure; external fragmentation.

### Q27. Logical vs physical vs virtual address?
- **Logical (virtual):** what the program sees.
- **Physical:** actual RAM location.
- **Virtual memory:** RAM + disk abstraction letting programs use more than physical RAM; gives each process its own huge address space + isolation.

### Q28. Page table + TLB?
Page table maps virtual page → frame (per process). **TLB** = tiny hardware cache of recent translations (18-2048 entries) — hit = fast; miss = walk page tables (slow), maybe a page fault.

### Q29. Page fault — the flow (be precise)
Accessing a page not in RAM → MMU raises page fault → OS checks validity (invalid → segfault) → finds free frame (else evict victim via replacement policy) → disk I/O to load page → update page table → restart instruction.

### Q30. Replacement policies
- **FIFO** — simple; suffers **Belady's anomaly** (more frames → MORE faults, rarely).
- **LRU** — best approximation, needs timestamps/hardware support.
- **Optimal (Belady's)** — evict the page used farthest in future — theoretical upper bound.
- **Clock/Second-Chance** — cheap approximation of LRU used in real OSes.

### Q31. Thrashing?
Processes fighting over frames — constantly page-faulting, CPU idle, disk saturated. Caused by too many processes / working set > RAM. Fix: reduce multiprogramming, increase RAM, or working-set model.

### Q32. Fragmentation summary
- **External:** free space scattered in small holes (contiguous/segmentation) — compact or page.
- **Internal:** allocated block larger than needed (paging: last page partially used) — smaller pages reduce it.

### Q33. Allocation strategies: First-fit / Best-fit / Worst-fit
First-fit = fastest, fine in practice. Best-fit = least wasted space, slow, tiny fragments. Worst-fit = largest hole (ironically bad). Modern allocators (slab allocator) buddy-system based.

### Q34. Heap vs stack (must know)
- **Stack:** per-thread, LIFO, function frames, fast, grows down, limited size (1-8 MB) → stack overflow.
- **Heap:** shared, dynamic allocation via malloc/new, slower, fragmentation, manual or GC-managed.

---

## Chapter 6 — File Systems & Storage

### Q35. File system layers
Application → VFS (virtual file system, standard interface) → specific FS (ext4, NTFS, XFS) → block layer → device driver → disk.

### Q36. Inodes & directory structure
Inode = metadata (permissions, size, timestamps, block pointers — NOT the name). Directory = name → inode mapping. Hard link = another name to the SAME inode; soft/symbolic link = separate file storing a path.

### Q37. Allocation strategies
- **Contiguous:** fast sequential, but fragmentation.
- **Linked (FAT):** each block points to next — no fragmentation, slow random access.
- **Indexed (inode/ext4):** block pointers array — good random access; ext4 uses extents (contiguous ranges).

### Q38. Journaling & WAL
Log intent before writing data → on crash, replay journal to consistency. **ext3/ext4 journal**, **NTFS**, and every database (WAL: PostgreSQL, SQLite, InnoDB) use the same idea. Cost: extra writes.

### Q39. SSD vs HDD (quick)
SSD: no seek time, random ≈ sequential, wear-leveling (limited writes). HDD: mechanical seek dominates — sequential >> random.

---

## Chapter 7 — Processes in Real OSes (Linux focus)

### Q40. `fork()` and `exec()`
- `fork()`: duplicate the calling process (parent + child continue from same point, different PID; `fork()` returns child PID in parent, 0 in child).
- `exec()`: REPLACE current process image with a new program.
- Shell pattern: `fork` then `exec` in the child, `wait` in the parent.

### Q41. IPC mechanisms + which to use
| Mechanism | Use for | Notes |
|---|---|---|
| Pipe | parent↔child, one-way | shell pipelines |
| Named pipe (FIFO) | unrelated processes | file-like |
| Message queue | structured messages | decoupled |
| Shared memory | highest bandwidth | needs sync |
| Sockets | any hosts, network | TCP/UDP |
| Signals | notifications, kill | limited payload |
| Semaphores | synchronization | not data transfer |

### Q42. `ps`, `top`, `kill` — what are they doing?
`ps` reads /proc; `top` = live CPU/mem per process; `kill -9` = SIGKILL (uncatchable), `kill -15` = SIGTERM (graceful).

### Q43. System call vs library call vs syscall flow
`read()` → libc wrapper → kernel `sys_read` via software interrupt/syscall instruction → kernel validates args (copy_from_user) → device driver → returns. User mode ↔ kernel mode switch via traps.

### Q44. How a program loads: linker, loader, ASLR
Compile → link (resolve symbols) → loader maps into virtual memory (text/data/bss/heap/stack). **ASLR** randomizes addresses for security; **PIE** binaries support it; **DEP/NX** marks stack non-executable.

---

## Chapter 8 — Quick-Fire Round (30-second answers)

1. **Multiprogramming vs multitasking vs multiprocessing?** Multiprogramming = many jobs in memory, CPU switches to keep busy. Multitasking = time-sliced interactive switching (preemptive). Multiprocessing = multiple CPUs/cores actually parallel.
2. **User mode vs kernel mode?** Kernel: privileged instructions, hardware access. User: restricted; switch via syscalls/interrupts.
3. **Interrupt vs system call?** Interrupt = hardware/async event; syscall = software, synchronous, requested.
4. **Latency vs throughput?** Time per unit vs units per time — scheduling trades one for the other.
5. **Why page size 4 KB?** Small internal fragmentation + manageable page table size; huge pages (2 MB) for big memory workloads.
6. **Demand paging?** Load pages only when accessed — why programs start fast and rarely need all of memory.
7. **Copy-on-write (fork)?** Child shares parent's pages; copies only when either writes — makes fork nearly free (used by every container/lambda).
8. **Symmetric vs asymmetric multiprocessing?** All cores equal (most modern) vs master/slave.
9. **Capabilities of a deadlock-free system?** At least one of the 4 conditions must never hold.
10. **O(1) vs O(n) scheduler?** O(1) = constant-time pick (older Linux, priority arrays); O(n) = scan all processes (bad).
11. **Why do containers need an OS?** Containers share the host kernel — no separate OS per container; that's why they're lightweight vs VMs (full guest OS via hypervisor).
12. **What happens on double-click?** Shell forks → exec loader → kernel maps segments, sets up stack, starts at entry → dynamic linker loads libs → main().

---

## Final Recap (memory anchor)

```
PCB = process identity | Context switch = registers + PC save/load
FCFS convoy | SJF optimal | RR interactive | MLFQ real-world
Deadlock = ME + HW + NP + CW | Banker = safe sequence
Paging kills external frag | LRU ≈ clock | Thrash = working set > RAM
Mutex owns | Semaphore counts | Producer-consumer = empty/full/mutex
fork = clone me | exec = replace me | WAL = log before data
```
