# 00 — Core Computer Science: OS + Networks (complete interview books)

The "CS fundamentals" round at every service company and the first HR/technical filter at product companies.

## What's Here

| Resource | Path | What it gives you |
|---|---|---|
| **Operating Systems book (44 Q&A)** | `books/os-interview-book.md` | Processes/threads, PCB, context switch, scheduling (FCFS/SJF/SRTF/RR/MLFQ with worked examples), sync (mutex/semaphore/monitor), deadlocks + Banker's, memory (paging/segmentation/virtual memory/TLB/page faults/thrashing), file systems, fork/exec, IPC, quick-fire round |
| **Computer Networks book (44 Q&A)** | `books/networks-interview-book.md` | OSI/TCP-IP, encapsulation, TCP vs UDP, 3-way handshake, congestion control, IPv4/subnetting/NAT/DHCP/ARP, switch vs router, HTTP/1.1/2/3, status codes, TLS, DNS, CDN, LB L4/L7, proxies, firewall, VPN, "what happens when you type google.com" |
| **Schedulers + Banker's (runnable)** | `practice/os-scheduler.py` | FCFS, SJF, SRTF, Round Robin simulators + Banker's safety & request check — all with test cases |
| **Networks lab (runnable)** | `practice/networks-lab.py` | Subnetting calculator, IP class/private detection, checksum, HTTP status/method rules, TCP handshake, load balancer policies |
| Interview Q&A | `interview/qa.md` | 10 core questions |
| System design Q&A | `interview/system-design-qa.md` | Design questions |

## Run

```powershell
cd placement/00-core-cs/practice
python os-scheduler.py      # FCFS / SJF / SRTF / RR + Banker's
python networks-lab.py      # subnetting, checksum, HTTP, TCP
```

## Memory Anchors

```
OS:   PCB = identity | deadlock = ME + Hold+Wait + NoPreempt + Circular
      FCFS convoy | SJF optimal | RR for interactive | Banker's = safe sequence
      Paging = no external fragmentation | LRU ≈ Clock | thrash = working set > RAM
CN:   PDNTSPA | TCP: SYN→SYN-ACK→ACK | UDP: 8B header, no guarantees
      Slow start → AIMD → fast retransmit/recovery
      DNS: cache→root→TLD→authoritative | DORA for DHCP
      HTTP: POST not idempotent | 401 vs 403 | 429 | 503
      TLS: asymmetric handshake, symmetric data
```
