# Computer Networks — Complete Guide

---

## Learning Objectives
- Understand OSI & TCP/IP models
- Learn IP addressing
- Learn TCP & UDP
- Learn HTTP/HTTPS
- Master interview questions

---

## 1. OSI Model (7 Layers)

```
Layer 7: Application     (HTTP, FTP, SMTP)
Layer 6: Presentation    (Encryption, Compression)
Layer 5: Session         (Sessions, Checkpoints)
Layer 4: Transport       (TCP, UDP)
Layer 3: Network         (IP, Routing)
Layer 2: Data Link       (MAC, Switching)
Layer 1: Physical        (Cables, Signals)
```

### Mnemonic: "All People Seem To Need Data Processing"

---

## 2. TCP/IP Model (4 Layers)

```
Layer 4: Application     (HTTP, FTP, DNS)
Layer 3: Transport       (TCP, UDP)
Layer 2: Internet        (IP, ICMP)
Layer 1: Network Access  (Ethernet, WiFi)
```

---

## 3. TCP vs UDP

```
Feature         TCP                 UDP
────────────────────────────────────────────
Connection      Connection-oriented  Connectionless
Reliability     Reliable            Unreliable
Ordering        Ordered             Unordered
Speed           Slower              Faster
Use Cases       Web, Email          Gaming, Streaming
```

### TCP Header
```
Source Port, Destination Port
Sequence Number, Acknowledgment Number
Flags: SYN, ACK, FIN, RST
Window Size, Checksum
```

---

## 4. TCP Three-Way Handshake

```
Client → Server: SYN
Server → Client: SYN-ACK
Client → Server: ACK

Connection established
```

### TCP Four-Way Termination
```
Client → Server: FIN
Server → Client: ACK
Server → Client: FIN
Client → Server: ACK

Connection closed
```

---

## 5. IP Addressing

### IPv4
```
32-bit address
Dotted decimal: 192.168.1.1
Classes:
  A: 1.0.0.0 to 126.255.255.255
  B: 128.0.0.0 to 191.255.255.255
  C: 192.0.0.0 to 223.255.255.255
```

### Subnet Mask
```
Defines network and host portions
/24 = 255.255.255.0 (24 network bits)
/16 = 255.255.0.0 (16 network bits)
```

### Private IP Ranges
```
10.0.0.0 to 10.255.255.255
172.16.0.0 to 172.31.255.255
192.168.0.0 to 192.168.255.255
```

---

## 6. DNS

```
Domain Name System
Translates domain to IP address

Types:
A Record: Domain → IPv4
AAAA Record: Domain → IPv6
CNAME: Alias → Canonical name
MX Record: Mail server
NS Record: Name server
```

### DNS Resolution
```
Browser cache → OS cache → Router cache → ISP DNS → Root DNS → TLD DNS → Authoritative DNS
```

---

## 7. HTTP/HTTPS

### HTTP Methods
```
GET: Retrieve data
POST: Create data
PUT: Update data
DELETE: Delete data
PATCH: Partial update
```

### HTTP Status Codes
```
2xx: Success
  200 OK
  201 Created

3xx: Redirection
  301 Moved Permanently
  304 Not Modified

4xx: Client Error
  400 Bad Request
  401 Unauthorized
  403 Forbidden
  404 Not Found

5xx: Server Error
  500 Internal Server Error
  502 Bad Gateway
  503 Service Unavailable
```

### HTTPS
```
HTTP + SSL/TLS
Encrypted communication
Certificate Authority validates server
```

---

## 8. TCP/IP Protocols

```
Application Layer:
  HTTP, HTTPS, FTP, SMTP, DNS, SSH, Telnet

Transport Layer:
  TCP, UDP

Internet Layer:
  IP, ICMP, ARP, RARP

Network Access Layer:
  Ethernet, WiFi, PPP
```

---

## 9. TCP Deep Dive

### TCP Header Fields
```
Source Port          (16 bits)
Destination Port     (16 bits)
Sequence Number      (32 bits)
Acknowledgment Num   (32 bits)
Header Length        (4 bits)
Reserved             (3 bits)
Flags: URG ACK PSH RST SYN FIN   (6 bits)
Window Size          (16 bits)
Checksum             (16 bits)
Urgent Pointer       (16 bits)
Options              (variable)
```

Why sequence numbers matter: they let the receiver reorder out-of-order segments and detect
lost segments via duplicate ACKs. The **window size** field tells the sender how much data the
receiver can buffer, enabling flow control.

### Three-Way Handshake (Detailed)
```
Step 1: Client → Server   SYN, seq=x            (client asks to open)
Step 2: Server → Client   SYN-ACK, seq=y, ack=x+1   (server opens its side)
Step 3: Client → Server   ACK, seq=x+1, ack=y+1     (client confirms)
        Connection established; both can send data
```

Why three steps and not two? Because both sides need to confirm their own and the peer's
sequence numbers. Two steps would not let the server know the client received its SYN.

### Four-Way Teardown (Detailed)
```
Step 1: Client → Server   FIN, seq=a        (client says "I'm done sending")
Step 2: Server → Client   ACK, ack=a+1      (server acknowledges)
Step 3: Server → Client   FIN, seq=b        (server says "I'm done too")
Step 4: Client → Server   ACK, ack=b+1      (client acknowledges → close)
```

The connection enters TIME_WAIT on the active closer to ensure the final ACK was received and
any straggling segments are drained before sockets are reused.

### Congestion Control: Slow Start and AIMD
- **Slow Start**: the sender begins with a small congestion window (cwnd, e.g. 1 MSS) and
  doubles it every round-trip until it hits a threshold (ssthresh) or a loss occurs.
- **Congestion avoidance (AIMD)**: after ssthresh, increase cwnd by roughly 1 MSS per RTT
  (additive increase). On packet loss, cut cwnd in half (multiplicative decrease).
- **Fast retransmit**: three duplicate ACKs trigger retransmission before the timeout expires.

This is why TCP throughput "ramps up fast, then grows slowly" and why TCP backs off during
congestion — a behavior UDP does not have.

---

## 10. IP Addressing & Subnetting — Worked Examples

### Subnet Class C Example
A `/24` network `192.168.1.0/24` has 24 network bits, so 8 host bits.

```
Total addresses = 2^8  = 256
Usable hosts     = 2^8 - 2 = 254   (subtract network + broadcast)
Network address  = 192.168.1.0
Broadcast        = 192.168.1.255
Usable range     = 192.168.1.1 to 192.168.1.254
```

### Subnetting a /26
Divide `192.168.1.0/24` into 4 subnets of `/26`.

```
Subnet  Network        Usable Range             Broadcast
1       192.168.1.0    192.168.1.1 - .62        192.168.1.63
2       192.168.1.64   192.168.1.65 - .126      192.168.1.127
3       192.168.1.128  192.168.1.129 - .190     192.168.1.191
4       192.168.1.192  192.168.1.193 - .254     192.168.1.255
```

Each subnet: 2^(8-6) = 4 addresses per subnet increment, usable hosts per subnet = 2^6 - 2 = 62.

### The Host Formula (memorize)
```
Number of usable hosts in a /N network = 2^(32 - N) - 2
```
The `-2` removes the network address (all host bits 0) and the broadcast address (all host bits 1).

### CIDR Worked Example
How many hosts in `10.0.0.0/20`?
```
Host bits = 32 - 20 = 12
Usable hosts = 2^12 - 2 = 4096 - 2 = 4094
Subnet mask = 255.255.240.0
```

---

## 11. DNS Deep Dive

### Record Types
```
A       Hostname → IPv4
AAAA    Hostname → IPv6
CNAME   Alias → canonical name
MX      Mail server for domain
NS      Authoritative name server
TXT     Arbitrary text (SPF, DKIM, verification)
PTR     Reverse mapping (IP → hostname)
SOA     Start of authority (zone metadata)
```

### Resolution Flow (Recursive)
```
Application calls getaddrinfo("www.example.com")
        ↓
1. Browser / host cache
        ↓ miss
2. OS resolver cache
        ↓ miss
3. Local resolver queries configured DNS server (recursive)
        ↓
4. Root name server → points to .com TLD
5. .com TLD → points to example.com authoritative NS
6. Authoritative NS → returns A record for www
        ↓
Answer cached with TTL
```

Iterative vs recursive: in **iterative** resolution the client asks each server and follows the
referrals itself; in **recursive** resolution the local resolver follows all referrals on behalf
of the client and returns the final answer.

### DNS Caching & TTL
Cached answers expire after the TTL. Aggressive caching lowers latency and reduces load on
authoritative servers but can serve stale IPs briefly after a change.

---

## 12. HTTP Deep Dive

### HTTP Methods Summary
```
GET     Read a resource (idempotent, safe)
POST    Create a resource (not idempotent)
PUT     Replace a resource (idempotent)
PATCH   Partial update (can be idempotent)
DELETE  Remove a resource (idempotent)
HEAD    Same as GET but no body
OPTIONS Describe allowed methods (CORS preflight)
```

### 401 vs 403 — A Frequently Asked Distinction
```
401 Unauthorized:  NOT authenticated — you did not prove who you are.
                   Server replies with WWW-Authenticate header to invite re-login.
403 Forbidden:     Authenticated, but NOT authorized to access this resource.
                   Server understands the request but refuses it.
```

Example: hitting a private API without a token returns 401. Being logged in as a free-tier user
and hitting a paid endpoint returns 403.

### Status Code Table
```
2xx Success
  200 OK        201 Created    204 No Content
3xx Redirection
  301 Moved Permanently   302 Found   304 Not Modified
4xx Client Error
  400 Bad Request   401 Unauthorized   403 Forbidden   404 Not Found   429 Too Many Requests
5xx Server Error
  500 Internal Server Error   502 Bad Gateway   503 Service Unavailable   504 Gateway Timeout
```

### TLS Handshake (Simplified Flow)
```
Client                    Server
  │  ClientHello (algorithms, nonce)   │
  │────────────────────────────────────▶│
  │  ServerHello + Certificate + Done  │
  │◀────────────────────────────────────│
  │  Verify cert (CA chain)            │
  │  Key exchange → session key        │
  │  Finished (encrypted)              │
  │────────────────────────────────────▶│
  │  Finished                          │
  │◀────────────────────────────────────│
  │  Secure application data           │
```

Key ideas: the server authenticates with a certificate signed by a Certificate Authority; both
sides derive a shared session key via Diffie-Hellman; an attacker who sniffs the traffic sees
only ciphertext.

---

## 13. Load Balancers & CDN

### L4 vs L7 Load Balancing
```
L4 (Transport)                  L7 (Application)
────────────────────────────────────────────────────
Works on IP + port             Works on HTTP/HTTPS
Fast, low overhead             Sees full request (URL, headers, cookies)
Session-blind                  Can route by path/host, sticky sessions
TCP/UDP based                  Terminates TLS, does content sniffing
E.g. AWS NLB, IPVS             E.g. AWS ALB, Nginx, HAProxy
```

A /health endpoint, path-based routing (`/api/*` → service A), and TLS termination are L7
features. Pure IP+port forwarding is L4.

### Load Balancer Strategies
```
Round Robin      Cycle through servers
Least Connections Send to server with fewest active connections
IP Hash          Consistent hashing on client IP (session affinity)
Weighted         Different capacities get proportional traffic
```

### CDN (Content Delivery Network)
A CDN caches static content (images, JS, CSS, video) at edge nodes close to users.

```
User (Delhi) ──▶ Edge node (Mumbai) ──▶ Origin server (Frankfurt)
                    │   cache hit?  ──yes──▶ serve from edge (fast)
                    │   cache miss? ──no───▶ fetch from origin, cache, serve
```

Benefits: lower latency, offload origin, absorb traffic spikes, DDoS protection. Dynamic content
goes back to origin; only cacheable content is served from the edge.

---

## 14. Common Mistakes

- **Calling 401 "Forbidden"**: 401 means not authenticated, 403 means not authorized. Mixing
  these up in an interview is a common red flag.
- **Forgetting the `-2` in the host formula** for subnets (network + broadcast).
- **Claiming UDP has no headers**: UDP has a small 8-byte header (src port, dst port, length,
  checksum) — it just lacks reliability and ordering.
- **Saying the OSI model has 6 layers** or reversing transport/network layers.
- **Confusing A and CNAME records**: A maps a name to an IP directly; CNAME creates an alias to
  another name.
- **Thinking HTTPS encrypts the domain name and IP**: TLS encrypts the payload and headers, but
  the destination IP (and often SNI) can still be observed by the network.
- **Believing DNS or TLS is a single round trip**: real resolution and handshakes are multi-step.

---

## 15. Python Networking Tie-In

```python
import socket

def tcp_client(host, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))        # this triggers the 3-way handshake
        s.sendall(b"GET / HTTP/1.1\r\nHost: example.com\r\n\r\n")
        data = s.recv(4096)
        print(data.decode())

def udp_client(host, port):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.sendto(b"hello", (host, port))   # no handshake, connectionless
        data, _ = s.recvfrom(4096)
        print(data.decode())
```

`SOCK_STREAM` maps to TCP (reliable, ordered); `SOCK_DGRAM` maps to UDP (fast, lossy). This is
the practical side of the TCP vs UDP theory above.

---

## 16. Routing Algorithms

### Distance Vector
```
Bellman-Ford algorithm
Each router shares routing table with neighbors
```

### Link State
```
Dijkstra's algorithm
Each router has complete network topology
```

---

## 17. Network Devices

```
Hub:        Layer 1, broadcasts to all
Switch:     Layer 2, forwards by MAC
Router:     Layer 3, forwards by IP
Firewall:   Filters traffic
Load Balancer: Distributes traffic
```

---

## Interview Questions

### Q1: What is OSI model?
**Answer:** 7-layer model for network communication: Physical, Data Link, Network, Transport, Session, Presentation, Application.

### Q2: TCP vs UDP?
**Answer:** TCP: Reliable, ordered, slower. UDP: Unreliable, unordered, faster.

### Q3: What is three-way handshake?
**Answer:** TCP connection establishment: SYN → SYN-ACK → ACK.

### Q4: What is DNS?
**Answer:** Translates domain names to IP addresses. Hierarchical system.

### Q5: HTTP vs HTTPS?
**Answer:** HTTPS is HTTP with SSL/TLS encryption. Secure communication.

### Q6: What is a load balancer?
**Answer:** Distributes incoming traffic across multiple servers. Improves availability and scalability.

### Q7: What is NAT?
**Answer:** Network Address Translation. Maps private IPs to public IP.

### Q8: What is a subnet?
**Answer:** Logical subdivision of IP network. Created using subnet mask.

### Q9: What is ARP?
**Answer:** Address Resolution Protocol. Maps IP address to MAC address.

### Q10: What is a CDN?
**Answer:** Content Delivery Network. Distributes content globally for faster access.

### Q11: What is the difference between 401 and 403 status codes?
**Answer:** 401 Unauthorized means the client is not authenticated (no valid credentials) and the
server replies with a WWW-Authenticate header. 403 Forbidden means the client is authenticated
but lacks permission to access the resource.

### Q12: What is slow start in TCP congestion control?
**Answer:** TCP begins with a small congestion window and doubles it every round-trip time to
probe available bandwidth, until it reaches a threshold or detects packet loss, after which it
switches to additive increase / multiplicative decrease (AIMD).

### Q13: How do you compute the number of usable hosts in a subnet?
**Answer:** Use `2^(32 - prefix) - 2`. The `-2` accounts for the network address (all host bits 0)
and the broadcast address (all host bits 1).

### Q14: What is the difference between L4 and L7 load balancing?
**Answer:** L4 load balancing works at the transport layer on IP and port, is fast but session-
blind. L7 load balancing works at the application layer, sees the full HTTP request, and can
route by path, host, headers, or cookies, and terminate TLS.

### Q15: Describe the TLS handshake.
**Answer:** The client sends a ClientHello with supported algorithms; the server replies with a
ServerHello, its certificate, and key-exchange parameters. The client verifies the certificate
against a Certificate Authority chain, both sides derive the same session key, and confirm with
encrypted Finished messages. Afterward all application data is encrypted.

---

## Exercises

1. Given the network `172.16.0.0/16`, split it into 8 equal subnets. List the network address,
   usable range, and broadcast of the first and last subnets, and the usable-host count per
   subnet.
2. Draw the full TCP state transitions for a client that connects, sends data, and performs a
   graceful close using the FIN/ACK sequence. Label each state (SYN_SENT, ESTABLISHED,
   FIN_WAIT, TIME_WAIT...).
3. Trace DNS resolution for `mail.example.com` using an MX record: which records are queried
   and in what order? Sketch the recursion.
4. Explain, step by step, what happens on the server side when a browser sends an HTTPS GET to
   a REST API behind an L7 load balancer that terminates TLS. Mention TLS, headers, routing,
   and the 401 vs 403 distinction.
5. Write a Python socket program that measures the difference in latency between a TCP connect
   (handshake) on a local server and a UDP send on the same server. What does the difference
   tell you?
6. For a subnet with 150 hosts, what is the smallest CIDR prefix that fits? Justify with the
   host formula and give the subnet mask.

## Summary

```
Concept         Key Points
────────────────────────────────────
OSI Model       7 layers
TCP/IP Model    4 layers
TCP             Reliable, connection-oriented
UDP             Unreliable, connectionless
Handshake       3-way (open), 4-way (close)
Congestion      Slow start, AIMD
Subnetting      2^(32-N) - 2 usable hosts
HTTP            401 vs 403, methods, status
TLS             Handshake, CA, session key
DNS             Records, recursive resolution
LB / CDN        L4 vs L7, edge caching
```
