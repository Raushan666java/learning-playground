# Core CS — Interview Q&A

## Q1: What's the difference between a process and a thread?
**A**: A process is an independent program with its own memory space, while a thread is a lightweight unit of execution within a process that shares the process's memory. Threads are faster to create and switch between, but require synchronization to avoid race conditions.

## Q2: Explain deadlock and its four necessary conditions.
**A**: Deadlock occurs when two or more processes wait indefinitely for resources held by each other. The four conditions are Mutual Exclusion (resources can't be shared), Hold and Wait (process holds resources while waiting), No Preemption (resources can't be forcibly taken), and Circular Wait (circular chain of processes waiting).

## Q3: What is a TCP three-way handshake?
**A**: It's how TCP establishes a connection: the client sends a SYN packet, the server responds with SYN-ACK, and the client replies with ACK. This ensures both sides agree on initial sequence numbers and are ready to exchange data reliably.

## Q4: How does indexing work in a database?
**A**: An index is a data structure (usually B-Tree) that maps column values to disk locations, enabling fast lookups without full table scans. It speeds up SELECT queries but slows down INSERT/UPDATE/DELETE because the index must be updated on writes.

## Q5: What's the difference between SQL and NoSQL databases?
**A**: SQL databases use structured schemas, ACID transactions, and relational joins, making them ideal for consistency-critical apps. NoSQL databases (e.g., MongoDB, Redis) offer flexible schemas, horizontal scaling, and eventual consistency, better for large-scale or unstructured data.

## Q6: Explain the four pillars of OOP.
**A**: Encapsulation bundles data and methods, hiding internal state. Abstraction hides implementation details behind interfaces. Inheritance lets a class derive properties from a parent class. Polymorphism allows objects of different types to respond to the same interface in different ways.

## Q7: What is virtual memory?
**A**: Virtual memory lets a process use more memory than physically available by mapping virtual addresses to physical RAM or disk (swap). It provides isolation between processes and simplifies memory management through paging or segmentation.

## Q8: Describe ACID properties in databases.
**A**: Atomicity ensures transactions are all-or-nothing. Consistency guarantees the database stays in a valid state. Isolation prevents concurrent transactions from interfering. Durability ensures committed transactions survive crashes (typically via write-ahead logging).

## Q9: What's the difference between asymmetric and symmetric encryption?
**A**: Symmetric encryption uses one shared key for both encryption and decryption (e.g., AES), making it fast but requiring secure key exchange. Asymmetric encryption uses a public-private key pair (e.g., RSA), enabling secure key exchange and digital signatures at the cost of speed.

## Q10: How does a router differ from a switch?
**A**: A switch operates at Layer 2 (data link), forwarding frames based on MAC addresses within a local network. A router operates at Layer 3 (network), forwarding packets based on IP addresses between different networks, and performing NAT, firewalling, and routing table lookups.
