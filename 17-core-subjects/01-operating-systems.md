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

## 8. Disk Scheduling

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

---

## 9. File Systems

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

## 10. System Calls

```
Process Control: fork(), exec(), wait()
File Operations: open(), read(), write()
Device Operations: ioctl(), read(), write()
Information: getpid(), alarm()
Communication: pipe(), shmget(), mmap()
```

---

## Interview Questions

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

---

## Summary

```
Topic               Key Points
────────────────────────────────────
Process vs Thread   Memory sharing
Scheduling          FCFS, SJF, RR
Synchronization     Mutex, Semaphore
Memory              Paging, Virtual Memory
Deadlock            4 conditions, prevention
File Systems        Contiguous, Linked, Indexed
```
