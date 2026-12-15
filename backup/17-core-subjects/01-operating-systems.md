# Operating Systems — Complete Guide

---

## Learning Objectives
- Understand OS fundamentals
- Learn process management
- Learn memory management
- Learn file systems
- Master interview questions

---

## 1. What is Operating System?

```
OS = Interface between hardware and user

Functions:
- Process management
- Memory management
- File management
- Device management
- Security
```

---

## 2. Process vs Thread

### Process
```
Program in execution
Has its own memory space
Heavyweight
Isolated from other processes
```

### Thread
```
Lightweight process
Shares memory with parent process
Lightweight
Can communicate easily
```

### Process vs Thread Table
```
Feature         Process             Thread
────────────────────────────────────────────
Memory          Separate            Shared
Creation        Slow                Fast
Context Switch  Slow                Fast
Communication   IPC needed          Direct
Crash Impact    Isolation           Affects others
```

---

## 3. Process States

```
New → Ready → Running → Waiting → Terminated
         ↑        ↓
         └────────┘
```

```
New:        Process created
Ready:      Waiting to run
Running:    Currently executing
Waiting:    Waiting for I/O
Terminated: Completed
```

---

## 4. CPU Scheduling

### FCFS (First Come First Serve)
```
Simple, non-preemptive
Can cause convoy effect
```

### SJF (Shortest Job First)
```
Optimal average waiting time
Can cause starvation
```

### Round Robin
```
Time quantum based
Fair allocation
Context switch overhead
```

### Priority Scheduling
```
Priority based
Can cause starvation
Solution: Aging
```

---

## 5. Inter-Process Communication (IPC)

### Pipes
```
One-way communication
Parent-child process only
```

### Message Queues
```
Asynchronous communication
Kernel maintained
```

### Shared Memory
```
Fastest IPC
Requires synchronization
```

### Sockets
```
Network communication
Client-server model
```

---

## 6. Synchronization

### Critical Section
```
Code accessing shared resource
Must be protected
```

### Mutex
```
Mutual exclusion lock
Only one thread can hold
```

### Semaphore
```
Counter-based synchronization
Binary (0/1) or Counting
```

### Deadlock
```
Four conditions:
1. Mutual exclusion
2. Hold and wait
3. No preemption
4. Circular wait

Prevention: Break any condition
```

---

## 7. Memory Management

### Contiguous Allocation
```
Single contiguous block
Internal fragmentation
```

### Paging
```
Fixed-size blocks (pages)
No external fragmentation
Page table maps pages to frames
```

### Segmentation
```
Variable-size blocks
Logical division
External fragmentation
```

### Virtual Memory
```
Illusion of large memory
Uses disk as extension
Page fault: Page not in memory
```

---

## 8. CPU Scheduling — Worked Examples with Gantt Charts

Here we solve the same 4-process workload under three schedulers and compute the average
waiting time and average turnaround time. The workload:

```
Process   Arrival Time   Burst Time
────────────────────────────────────
P1        0              6
P2        2              4
P3        4              8
P4        6              2
```

### FCFS (First Come First Serve)
Gantt chart (time units):

```
P1         P2      P3                P4
0──────6───6────10─10───────────18──18──20
```

Completion times: P1 = 6, P2 = 10, P3 = 18, P4 = 20.
Turnaround time = Completion - Arrival:
- P1: 6 - 0 = 6
- P2: 10 - 2 = 8
- P3: 18 - 4 = 14
- P4: 20 - 6 = 14
Average turnaround = (6 + 8 + 14 + 14) / 4 = 42 / 4 = 10.5

Waiting time = Turnaround - Burst:
- P1: 6 - 6 = 0
- P2: 8 - 4 = 4
- P3: 14 - 8 = 6
- P4: 14 - 2 = 12
Average waiting = (0 + 4 + 6 + 12) / 4 = 22 / 4 = 5.5

Key observation: P4 arrived first at time 6 but its burst is tiny, yet it waits the longest.
This is the **convoy effect**: a short job stuck behind long jobs.

### SJF (Shortest Job First, non-preemptive)
When the CPU becomes free, pick the shortest-arrived burst that is ready.

```
P1         P4   P2          P3
0──────6───6──8─8───────12─12────────20
```

- t=0: only P1 ready → run P1 (6).
- t=6: P2(4), P3(8), P4(2) ready → shortest is P4 (2).
- t=8: P2(4), P3(8) → P2 (4).
- t=12: P3 (8).
Completion: P1=6, P4=8, P2=12, P3=20.

Turnaround:
- P1: 6 - 0 = 6
- P2: 12 - 2 = 10
- P3: 20 - 4 = 16
- P4: 8 - 6 = 2
Average = (6 + 10 + 16 + 2) / 4 = 34 / 4 = 8.5

Waiting:
- P1: 0, P2: 6, P3: 8, P4: 0
Average = (0 + 6 + 8 + 0) / 4 = 14 / 4 = 3.5

SJF gives a lower average waiting time (3.5 < 5.5) than FCFS. But SJF risks **starvation**:
a very long process can wait forever if short jobs keep arriving.

### Round Robin (Quantum = 4)
Processes run for at most 4 time units, then move to the back of the ready queue.

```
P1        P2     P1    P3     P3        P4      P3
0──4──4────8──8──10─10──14─14──18────────20──20──22
```

- t=0-4: P1 (quantum 4 used, run 4 of 6)
- t=4-8: P2 (4 of 4, finishes at 8)
- t=8-10: P1 (remaining 2, finishes at 10)
- t=10-14: P3 (4 of 8)
- t=14-18: P4 (2 of 2, finishes at 18)
- t=18-22: P3 (remaining 4, finishes at 22)

Completion: P1=10, P2=8, P3=22, P4=18.

Turnaround:
- P1: 10 - 0 = 10
- P2: 8 - 2 = 6
- P3: 22 - 4 = 18
- P4: 18 - 6 = 12
Average = (10 + 6 + 18 + 12) / 4 = 46 / 4 = 11.5

Waiting:
- P1: 10 - 6 = 4
- P2: 6 - 4 = 2
- P3: 18 - 8 = 10
- P4: 12 - 2 = 10
Average = (4 + 2 + 10 + 10) / 4 = 26 / 4 = 6.5

Rules of thumb:
- Very large quantum → degrades to FCFS.
- Very small quantum → high context-switch overhead.

### Priority Scheduling
Add priorities: P1 = 2, P2 = 1, P3 = 3, P4 = 0 (lower value = higher priority).

- t=0: only P1 (priority 2) → P1 runs 6.
- t=6: P2(1), P3(3), P4(0). Highest priority = P4(0) → run P4 (2).
- t=8: P2(1), P3(3). → run P2 (4).
- t=12: only P3 left.
Completion: P1=6, P4=8, P2=12, P3=20.

Priorities can be **static** (set once) or **dynamic** (recomputed). Starvation of low-priority
processes is cured with **aging**: gradually raise the priority of waiting processes.

---

## 9. Page Replacement — Worked Traces

We have a reference string and 3 free frames. Count page faults.

```
Reference string:  7 0 1 2 0 3 0 4 2 3 0 3 2 1 2 0
```

### FIFO
Load pages in order; when full, evict the oldest loaded page.

```
Step  String   Frames        Fault?
1     7        [7]           Yes
2     0        [7,0]         Yes
3     1        [7,0,1]       Yes
4     2        [0,1,2]       Yes (evict 7)
5     0        [0,1,2]       No
6     3        [1,2,3]       Yes (evict 0)
7     0        [2,3,0]       Yes (evict 1)
8     4        [3,0,4]       Yes (evict 2)
...continues...
```
Known result: FIFO produces 12 page faults on this string because it can evict a page that is
used again very soon. FIFO can also show **Belady's anomaly**: more frames can actually cause
*more* faults.

### LRU (Least Recently Used)
Evict the page that was referenced the longest time ago.

```
Step  String   Frames        Fault?
1     7        [7]           Yes
2     0        [7,0]         Yes
3     1        [7,0,1]       Yes
4     2        [0,1,2]       Yes (evict 7, LRU)
5     0        [0,1,2]       No (0 referenced again)
6     3        [1,2,3]       Yes (evict 0, LRU is now 0)
...
```
LRU generally beats FIFO (11 faults here) because it considers *usage* recency.
LRU is expensive to implement in hardware; approximations like **Clock/ Second-Chance**
(use a reference bit) are used instead.

### Optimal (Belady's)
Evict the page that will be used furthest in the future. Gives the theoretical minimum
(9 faults on this string) and is used only as a benchmark, since the future is unknown.

---

## 10. Deadlock — Detection Walkthrough

### The Four Conditions (examples)
1. **Mutual exclusion**: a resource is held by one process at a time. Example: a printer.
2. **Hold and wait**: a process holds one resource while waiting for another. Example: P1 holds
   Disk and waits for Tape.
3. **No preemption**: a held resource cannot be forcibly taken away.
4. **Circular wait**: a cycle of processes each waiting on a resource held by the next.

### Wait-for Graph
Draw an edge P → Q if P is waiting for a resource held by Q.

```
P1 → P2
P2 → P3
P3 → P1
```
There is a cycle P1 → P2 → P3 → P1, so the system is **deadlocked**. If the wait-for graph has
a cycle, a deadlock exists. Removing one process from the cycle breaks the deadlock.

### Handling Strategies
- **Prevention**: ensure at least one condition never holds. Example: request all resources at
  once (violates hold-and-wait), or impose a global ordering on resource types (breaks circular
  wait).
- **Avoidance**: use the Banker's algorithm to reject unsafe allocations.
- **Detection & recovery**: periodically scan the wait-for graph; kill a victim or preempt
  resources.

### Banker's Algorithm — Mini Example
Total resources: A = 10, B = 5. Current allocation and max needs:

```
Process   Allocation   Max      Need (Max - Alloc)
P0        (0,1)        (7,5)    (7,4)
P1        (2,0)        (3,2)    (1,2)
P2        (3,0)        (9,0)    (6,0)
P3        (2,1)        (2,2)    (0,1)
P4        (0,0)        (4,3)    (4,3)
```

Available = Total - Sum(Allocation) = (10,5) - (7,2) = (3,3).
Safe sequence: start with Available (3,3). P1 needs (1,2) ≤ (3,3) → run P1, release (2,0):
Available = (5,3). P3 needs (0,1) ≤ (5,3) → run P3, release (2,1): Available = (7,4).
P4 needs (4,3) ≤ (7,4) → run P4: Available = (7,4). P2 needs (6,0) ≤ (7,4) → run P2: Available =
(10,4). P0 needs (7,4) ≤ (10,4) → run P0. The sequence P1, P3, P4, P2, P0 is **safe**.

---

## 11. Virtual Memory in Depth

### TLB (Translation Lookaside Buffer)
A small, fast cache in the CPU that stores recent page-table entries. On every memory access the
hardware reads the TLB first:

```
CPU address → TLB hit? → physical address (fast)
            → TLB miss → walk page table → update TLB → physical address
```

Without a TLB, every memory access would require two memory accesses (one for the page table,
one for the data). The TLB makes virtual memory usable in practice. TLB **shootdown** is needed
when a page-table entry is changed across CPUs in a multicore machine.

### Page Fault Flow
```
Process references page not in physical memory
        ↓
Hardware traps to kernel (page fault)
        ↓
Kernel checks validity of virtual address
        ↓
If invalid → segmentation fault / kill process
If valid   → find a free frame (maybe evict via LRU/FIFO)
        ↓
Load page from disk (I/O)
        ↓
Update page table + invalidate TLB entry
        ↓
Restart the faulting instruction
```

If the disk is slow, each page fault costs milliseconds — so page faults dominate performance
when working-set > physical memory.

### Thrashing
Thrashing happens when a process's **working set** (the pages it is actively using) exceeds
available memory. The OS spends more time swapping pages in/out than executing instructions.
The CPU utilization collapses because every process is blocked on I/O.

Signs and remedies:
- Sudden CPU utilization drop despite lots of active processes.
- Increase RAM, reduce degree of multiprogramming, or use working-set model to admit fewer
  processes.
- **Belady's anomaly**: adding frames can sometimes make FIFO worse.

---

## 12. Fork / Exec Walkthrough

```c
pid_t pid = fork();
if (pid == 0) {
    // child process: fork() returns 0 here
    execlp("ls", "ls", "-l", NULL);   // replace image with ls
} else {
    // parent process: fork() returns child's PID
    wait(NULL);                        // wait for child to finish
}
```

Step by step:
1. `fork()` clones the calling process: a new child gets a copy of the address space, file
   descriptors, and registers.
2. `fork()` returns 0 in the child and the child's PID in the parent. The two processes continue
   from the same line.
3. `exec()` family replaces the current process image with a fresh program (here `ls -l`). The
   PID stays the same but code/data/heap/stack are all replaced.
4. `wait()` in the parent blocks until the child terminates and reaps its zombie entry.

Why fork+exec and not just exec? Because fork gives the child a chance to set up file
descriptors, environment, and pipes before exec — this is exactly how a shell launches your
commands.

---

## 13. Memory Management Comparison

```
Technique          Fragmentation  Pros                    Cons
───────────────────────────────────────────────────────────────
Contiguous         Internal      Simple                   No sharing, compaction
Paging             Internal (small) No external frag      Page-table overhead
Segmentation       External      Logical, protects         Complex allocation
Virtual memory     -             Runs bigger programs     Page faults, thrashing
```

---

## 14. Linux Commands Tie-In

These commands map directly to the OS concepts above.

```bash
# List all processes with CPU and memory usage
ps aux

# Real-time snapshot of running processes (press q to quit)
top
htop

# Kill a process by PID (SIGTERM = graceful)
kill 1234

# Force kill (SIGKILL, cannot be caught)
kill -9 1234

# Kill by name
pkill nginx

# Renice a process (adjust priority, -20 to 19)
renice -5 -p 1234

# Suspend a foreground job with Ctrl+Z, list jobs, background them
jobs
bg

# Background a process immediately
sleep 100 &

# Find its PID and check memory maps
ps -ef | grep sleep
cat /proc/1234/status
```

Kill the *zombie* problem: a zombie (`<defunct>` in ps) cannot be killed with `kill -9`; the
parent must call `wait()`. An orphan (parent died) is reparented to PID 1 (init/systemd) and
usually gets cleaned up.

---

## 15. Disk Scheduling

### FCFS
```
Simple, first come first serve
```

### SSTF (Shortest Seek Time First)
```
Minimize seek time
Can cause starvation
```

### SCAN (Elevator)
```
Goes one direction, then reverses
```

### C-SCAN
```
Circular scan
One direction only
```

### Disk Scheduling Summary
```
Algorithm   Seek Pattern            Optimizes        Drawback
──────────────────────────────────────────────────────────────
FCFS        Order of arrival        Fairness         Poor total seek
SSTF        Nearest request         Avg seek time    Starvation
SCAN        One direction then back Fairness         Long reverse swing
C-SCAN      Circular, one way       Uniform wait     Slight overhead
LOOK/C-LOOK Only travel where req   Less movement    More complex
```

---

## 16. File Systems

### File Allocation Methods
```
Contiguous: Sequential blocks
Linked: Blocks linked together
Indexed: Index block contains pointers
```

### Directory Structure
```
Single-level
Two-level
Tree-structured
```

---

## 17. System Calls

```
Process Control: fork(), exec(), wait()
File Operations: open(), read(), write()
Device Operations: ioctl(), read(), write()
Information: getpid(), alarm()
Communication: pipe(), shmget(), mmap()
```

### Context vs. Context Switching
A context switch saves the CPU registers, program counter, and stack pointer of the running
process and loads those of the next process. Switching between threads of the same process is
cheaper than switching between processes because the memory mapping is shared and does not need
a full reload.

```python
# Python: demonstrate threads sharing memory (vs separate processes)
import threading

counter = 0

def increment():
    global counter
    for _ in range(1000):
        counter += 1

threads = [threading.Thread(target=increment) for _ in range(10)]
for t in threads:
    t.start()
for t in threads:
    t.join()

print("Final counter:", counter)  # not 10000 due to race on shared counter
```

The race above is a perfect example of why critical sections and locks (mutex/semaphore) exist.

---

## 18. Common Mistakes

- **Calling `kill -9` on a zombie**: a zombie already terminated; it can only be reaped by the
  parent calling `wait()`. `kill -9` does nothing to it.
- **Confusing orphan and zombie**: orphan has a live parent that died (reparented to init);
  zombie has finished but still occupies a process-table entry.
- **Giving SJF starvation too little attention** in system design answers.
- **Forgetting that Round Robin favors interactive jobs** but adds context-switch overhead.
- **Assuming LRU and optimal paging are the same** — LRU uses the past, optimal uses the future
  and is not implementable.
- **Belady's anomaly**: thinking more frames always reduces faults under FIFO — it does not.
- **Ignoring internal vs external fragmentation** when asked about paging vs segmentation.

---

## Interview Questions (continued)

### Q1: Difference between process and thread?
**Answer:** Process has separate memory, thread shares memory. Process is heavyweight, thread is lightweight.

### Q2: What is deadlock?
**Answer:** Two or more processes waiting for each other indefinitely. Four conditions: mutual exclusion, hold and wait, no preemption, circular wait.

### Q3: What is virtual memory?
**Answer:** Technique to execute processes that are not completely in memory. Uses disk as extension.

### Q4: What is paging?
**Answer:** Memory management technique that divides memory into fixed-size blocks (pages). No external fragmentation.

### Q5: What is a semaphore?
**Answer:** Integer variable used for synchronization. P() decrements, V() increments.

### Q6: What is context switching?
**Answer:** Saving state of current process and restoring state of next process. Overhead in multiprocessing.

### Q7: What is thrashing?
**Answer:** Excessive page faults. Process spends more time paging than executing.

### Q8: What is RAID?
**Answer:** Redundant Array of Independent Disks. Combines multiple disks for performance/redundancy.

### Q9: What is a zombie process?
**Answer:** Process that has finished execution but still has entry in process table. Parent must call wait().

### Q10: What is a orphan process?
**Answer:** Process whose parent has terminated. Adopted by init process.

### Q11: How does Round Robin scheduling decide when to switch?
**Answer:** Each process runs for a fixed time quantum. When the quantum expires, the process is
preempted and moved to the back of the ready queue. The choice of quantum trades fairness
against context-switch overhead: too small causes too many switches, too large degenerates to
FCFS.

### Q12: What is Belady's anomaly?
**Answer:** A phenomenon in FIFO page replacement where increasing the number of frames can
actually increase the number of page faults. LRU and Optimal never exhibit it.

### Q13: How does the Banker's algorithm prevent deadlock?
**Answer:** It is a deadlock-avoidance scheme. Before granting a request, the OS simulates the
allocation and checks whether there exists a safe sequence in which every process can finish.
It only grants the request if the resulting state is safe, refusing allocations that would lead
to a deadlock-prone state.

### Q14: What is the difference between a page fault and a TLB miss?
**Answer:** A TLB miss means the page-table translation is not cached, but the page may still be
in physical memory (walk the page table). A page fault means the page is not in physical memory
at all and must be loaded from disk, which is orders of magnitude slower.

### Q15: What is the difference between preemptive and non-preemptive scheduling?
**Answer:** In non-preemptive scheduling (FCFS, non-preemptive SJF) a running process keeps the
CPU until it blocks or finishes. In preemptive scheduling (Round Robin, preemptive SJF/priority)
the OS can forcibly remove the CPU from a process, important for responsiveness and fairness.

---

## Exercises

1. Schedule processes P1(0,5), P2(1,3), P3(2,1), P4(3,2) under FCFS and SJF. Draw Gantt charts
   and compute average waiting and turnaround time for each.
2. With the reference string `1 2 3 4 1 2 5 1 2 3 4 5` and 3 frames, simulate FIFO, LRU, and
   Optimal page replacement. Count page faults for each.
3. Build a wait-for graph for 4 processes holding and requesting locks such that a cycle exists.
   Show which resource each holds and which it wants.
4. Compute a safe sequence using the Banker's algorithm for the 5-process example in section 10,
   then show what happens if P0 requests one extra unit of resource A.
5. Write a Python script that forks a child (using `subprocess`) and demonstrates a zombie by
   not calling `wait()`, then identify it with `ps aux | grep defunct`.
6. Explain, with the TLB and page-fault flows, exactly what happens when a Python program
   touches a list element that has not been accessed recently.

## Summary

```
Topic               Key Points
────────────────────────────────────
Process vs Thread   Memory sharing
Scheduling          FCFS, SJF, RR, Priority
Page Replacement    FIFO, LRU, Optimal
Deadlock            4 conditions, prevention
Banker's Algorithm  Safe sequence / avoidance
Virtual Memory      TLB, page fault, thrashing
File Systems        Contiguous, Linked, Indexed
Disk Scheduling     FCFS, SSTF, SCAN, C-SCAN
```
