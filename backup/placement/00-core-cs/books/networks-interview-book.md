# Computer Networks — Complete Interview Book

Networking is asked in every placement round. Service companies: chapters 1-5 short answers. Product companies: chapters 6-8 + scenarios (DNS, HTTP, TLS, load balancing).

---

## Chapter 1 — The OSI & TCP/IP Models

### Q1. OSI 7 layers — anchor phrase: "Please Do Not Throw Sausage Pizza Away"

| # | Layer | Unit | Devices | Protocol examples | What it does |
|---|---|---|---|---|---|
| 7 | Application | message | — | HTTP, DNS, SMTP, FTP | user-facing protocols |
| 6 | Presentation | message | — | TLS (arguably), JPEG | encoding, encryption, compression |
| 5 | Session | message | — | RPC, NetBIOS | connection/session management |
| 4 | Transport | segment | — | TCP, UDP | end-to-end delivery, ports |
| 3 | Network | packet | router | IP, ICMP | logical addressing, routing |
| 2 | Data Link | frame | switch | Ethernet, WiFi | MAC addressing, framing |
| 1 | Physical | bits | hub/repeater | 802.11, fiber | raw bits on the wire |

**TCP/IP (practical, 4 layers):** Application (7+6+5) → Transport (4) → Internet (3) → Link (2+1).

### Q2. Encapsulation & decapsulation (must draw with words)
Sender: data → TCP header + data (segment) → IP header (packet) → Ethernet header/trailer (frame) → bits.
Receiver: reverse — strip headers layer by layer. Each layer only understands its own header.

### Q3. Why is the OSI model useful if nobody implements it?
A shared vocabulary and debugging tool: "which layer fails?" + clean separation of concerns (each layer only depends on the one below).

---

## Chapter 2 — Transport Layer (TCP & UDP — the most asked chapter)

### Q4. TCP vs UDP — full table

| | TCP | UDP |
|---|---|---|
| Connection | connection-oriented (handshake) | connectionless |
| Reliability | guaranteed, retransmits | best-effort, may drop |
| Ordering | in-order delivery | no ordering |
| Flow control | yes (sliding window) | no |
| Congestion control | yes | no |
| Header | 20 bytes | 8 bytes |
| Speed | slower (overhead) | faster |
| Use | HTTP/HTTPS, email, DB, file transfer | DNS, video/voice streaming, games, NTP, QUIC (over UDP) |

### Q5. TCP 3-way handshake (must be able to say in 3 lines)
1. Client → SYN (seq = x) — "can we talk?"
2. Server → SYN-ACK (seq = y, ack = x+1) — "yes, can you?"
3. Client → ACK (seq = x+1, ack = y+1) — "yes." Connection established.

Why 3, not 2? To synchronize both sides' initial sequence numbers AND prevent stale/delayed SYN from creating a half-open ghost connection (the original two-way handshake failure).

### Q6. TCP 4-way teardown
1. FIN (client) → 2. ACK (server) → 3. FIN (server) → 4. ACK (client). Server can keep sending while client's FIN was ACKed (half-close). TIME_WAIT state on the first closer lasts 2×MSL to drain delayed packets.

### Q7. Sequence & acknowledgment numbers — how reliability works
Every byte is numbered. Receiver ACKs next expected byte (`ack = seq + data_len`). Sender sees duplicate ACKs → packet lost → retransmit. Cumulative ACK: one ACK covers all prior bytes.

### Q8. Flow control — sliding window
Receiver advertises its buffer space via window size; sender can't send more than the window without ACKs. Prevents receiver buffer overflow. (TCP receive window; **different from congestion window**.)

### Q9. Congestion control — the 4 phases (must know)
1. **Slow start:** window doubles every RTT (1, 2, 4, 8...) until ssthresh.
2. **Congestion avoidance:** linear increase after ssthresh.
3. **Fast retransmit:** 3 duplicate ACKs → retransmit without waiting for timeout.
4. **Fast recovery:** halve window instead of dropping to 1.

All four = **AIMD** (Additive Increase, Multiplicative Decrease). Cubic/BBR are modern variants.

### Q10. TCP vs UDP interview one-liner
> "TCP gives me guaranteed, ordered delivery at the cost of speed and overhead; UDP trades reliability for low latency — so I use TCP for correctness-critical flows (payments, DB) and UDP where latency and real-time matter (video, DNS)."

### Q11. Ports — which matter
20/21 FTP, 22 SSH, 25 SMTP, 53 DNS, 80 HTTP, 443 HTTPS, 3306 MySQL, 5432 PostgreSQL, 6379 Redis, 8080 common dev alternative. Well-known: 0-1023, registered 1024-49151, ephemeral 49152-65535.

---

## Chapter 3 — Network Layer (IP & Routing)

### Q12. IPv4 addressing & classes
32-bit, dotted decimal. Classes: A (1-126, /8), B (128-191, /16), C (192-223, /24), D multicast (224-239), E reserved. **Private ranges:** 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16. Loopback 127.0.0.1. Broadcast: 255.255.255.255.

### Q13. Subnetting in 30 seconds (with the formula)
- Given `192.168.1.0/26` → subnet mask 255.255.255.192 → 64 addresses → usable hosts = 64 − 2 = 62 (network + broadcast).
- **Formula:** hosts = 2^(32 − prefix) − 2.
- `/24` = 256 (254 usable), `/16` = 65534, `/8` = 16M.

### Q14. IPv6 — why and the basics
128-bit → 3.4×10^38 addresses; no NAT needed; autoconfiguration (SLAAC); header simplification (no checksum, fixed size). Written as 8 groups of hex: `2001:0db8::1` (`::` collapses zeros once). Transition: dual-stack is the standard answer.

### Q15. Routing — static vs dynamic
Static = admin-configured (small networks, predictable). Dynamic = protocols exchange routes: **OSPF** (link-state, fast convergence, AS internal), **BGP** (path-vector, AS external, the internet's glue — routers in the world run BGP), RIP (distance-vector, old).

### Q16. ARP — Address Resolution Protocol
Maps IP → MAC on a local LAN. Broadcast "who has 192.168.1.5?" → reply → cache. (RARP was the reverse, dead.) **ARP spoofing** = poisoning the cache → MITM.

### Q17. ICMP
Control/error messages — `ping` (echo request/reply), `traceroute` (TTL-expired messages reveal each hop). No ports.

### Q18. NAT — why every home network works
Masquerades private IPs behind one public IP. Types: static, dynamic, PAT (port address translation — most common; the port is part of the mapping). NAT traversal for gaming/VoIP = hole punching. IPv6's real promise: end-to-end addressing, less NAT.

### Q19. DHCP — the 4-step dance (DORA)
**D**iscover (broadcast) → **O**ffer (server offers lease) → **R**equest (client picks) → **A**ck. Lease renewal at 50%. Static vs dynamic allocation.

### Q20. IPv4 header must-knows
TTL (decremented each hop, kills loops; traceroute exploits it), protocol field (TCP/UDP), checksum, fragmentation flags/offsets, source/destination IP.

---

## Chapter 4 — Data Link & Physical

### Q21. Ethernet & MAC
48-bit MAC addresses (first 3 bytes = OUI, vendor). Frames: dest MAC, src MAC, type, payload, FCS (CRC). Switch learns MAC→port table from source addresses.

### Q22. Switch vs Router vs Hub (classic)

| | Hub | Switch | Router |
|---|---|---|---|
| Layer | 1 | 2 | 3 |
| Unit | bits | frames | packets |
| Decision | none — broadcast | MAC table | IP routing table |
| Collision domain | all share | per-port | n/a |

### Q23. How does a switch learn and forward?
Learning: record src MAC→port. Flood unknown destination; forward known; filter if src and dst on same port. Broadcast frames always flood (that's why large flat LANs are bad — broadcast storms).

### Q24. VLANs
Segment one physical switch into multiple logical LANs (broadcast domains) — security + performance. Tagged frames (802.1Q) travel across trunk links.

### Q25. WiFi basics
CSMA/CA (collision AVOIDANCE — unlike Ethernet's CSMA/CD collision detection, radios can't detect while transmitting). Access point = hub-like bridge. Channels, 2.4 vs 5 GHz.

---

## Chapter 5 — Application Layer (HTTP — the AI engineer's daily bread)

### Q26. HTTP request anatomy
Request line (METHOD path HTTP/version) → headers (Host, Content-Type, Authorization, Cookie...) → blank line → body.

### Q27. HTTP methods + idempotency table

| Method | Purpose | Idempotent | Safe |
|---|---|---|---|
| GET | read | yes | yes |
| POST | create (non-deterministic) | no | no |
| PUT | full replace | yes | no |
| PATCH | partial update | yes* | no |
| DELETE | remove | yes | no |
| HEAD | headers only | yes | yes |
| OPTIONS | CORS preflight, capabilities | yes | yes |

*PATCH idempotency is debated — know that PUT/DELETE are idempotent, POST is NOT (multiple POSTs create multiple resources).

### Q28. Status codes — the 15 you must know
- **1xx:** 100 continue, 101 switching protocols (WebSocket).
- **2xx:** 200 OK, 201 Created, 202 Accepted, 204 No Content.
- **3xx:** 301 moved permanently, 302 found (temporary), 304 not modified (cache), 307/308 preserve method.
- **4xx:** 400 bad request, 401 unauthorized (no/expired auth), 403 forbidden (auth but no permission — know this distinction!), 404 not found, 405 method not allowed, 408 timeout, 409 conflict, 429 too many requests.
- **5xx:** 500 internal server error, 502 bad gateway, 503 service unavailable (overload/maintenance), 504 gateway timeout.

### Q29. HTTP/1.0 vs 1.1 vs 2 vs 3

| | 1.1 | 2 | 3 |
|---|---|---|---|
| Connection | one request per connection unless keep-alive | multiplexed streams over one TCP | multiplexed over QUIC/UDP |
| Headers | text, repeated each request | **HPACK compressed binary** | QPACK |
| Blocking | HOL (head-of-line) blocking at request level | HOL at TCP level | no TCP HOL (UDP + per-stream) |
| TLS | optional | optional but common | always |
| Server push | — | yes (rarely used) | yes |

**What to say:** HTTP/2 solved request multiplexing and header compression; HTTP/3 replaced TCP with QUIC (built on UDP) to eliminate head-of-line blocking and cut connection setup to 1 RTT.

### Q30. HTTPS / TLS handshake (must be fluent)
1. ClientHello (ciphers, TLS version, random) → 
2. ServerHello (chosen cipher, cert with public key) → 
3. Client verifies cert chain → derives shared session key (ECDHE key exchange — forward secrecy) → sends encrypted Finished → 
4. Server confirms. Now: **symmetric AES for data, asymmetric RSA/ECDSA only for the key exchange + identity.**

Terms to drop: certificate authority, chain of trust, ECDHE (forward secrecy), perfect forward secrecy, TLS 1.3 = 1-RTT handshake, session resumption 0-RTT.

### Q31. Cookies vs Sessions vs LocalStorage
- **Cookie:** small header-based value, sent with every request, server-set, `HttpOnly`/`Secure`/`SameSite` flags, size limit ~4 KB.
- **Session:** server-side state referenced by cookie ID (or JWT).
- **LocalStorage:** client-side JS storage, never sent automatically.
- **JWT:** stateless, signed token (header.payload.signature) — no server session; verify signature, not look up.

### Q32. CORS — the interview favorite
Browser security: a page at A.com calling B.com's API — browser blocks the RESPONSE unless B returns `Access-Control-Allow-Origin`. **Preflight** OPTIONS request for non-simple requests (custom headers, non-GET/POST, etc.). Server must set `Access-Control-Allow-Methods`/`Headers`. CORS is enforced by the BROWSER, not the server — curl works fine.

### Q33. WebSocket vs SSE vs Polling vs HTTP

| | Polling | SSE (EventSource) | WebSocket |
|---|---|---|---|
| Direction | client pulls | server → client only | full duplex |
| Protocol | HTTP | HTTP | WS (TCP, upgraded via 101) |
| Use | legacy | live feeds, notifications | chat, games, real-time collab |
| Reconnect | manual | automatic | manual |

### Q34. DNS — the full resolution (must be able to narrate)
`dig google.com`:
1. Browser cache → OS resolver cache → hosts file
2. Recursive resolver (ISP/8.8.8.8) → **root server** → → **TLD server** (.com) → → **authoritative nameserver** (ns1.google.com) → IP record (A/AAAA).
3. Caching at every level (TTL governs).
Records: **A** (IPv4), **AAAA** (IPv6), **CNAME** (alias), **MX** (mail), **NS** (nameservers), **TXT** (SPF, DKIM verification), **PTR** (reverse). Propagation = TTL-based cache expiry.

### Q35. CDN — why and how
Content Delivery Network = edge servers caching static content near users. Reduces latency (geo), offloads origin, absorbs traffic spikes, TLS termination at edge. Pull (cache on miss) vs push (pre-seed). **DNS-based routing** picks the nearest edge (Anycast, geo-based).

### Q36. Load Balancer — layer 4 vs 7
- **L4 (transport):** routes by IP + port, sees no content — fast, used for TCP/UDP.
- **L7 (application):** sees HTTP — path/host/header/cookie based routing, TLS termination, caching — nginx, ALB, HAProxy.
- Health checks, sticky sessions, least-connections vs round-robin vs IP-hash. Keep-alive, retries, circuit breaking at L7.

---

## Chapter 6 — Proxy, Firewall, VPN (infra questions)

### Q37. Forward vs Reverse proxy
- **Forward proxy:** client-side — hides clients, bypasses geo-blocks, caching for users.
- **Reverse proxy:** server-side — load balancing, TLS termination, caching, rate limiting, WAF, single entry point (nginx in front of FastAPI — your exact stack!).

### Q38. Firewall types
- **Packet filtering (stateless):** rules on IP/port/flag — cheap, dumb.
- **Stateful:** tracks connection state (SYN established, etc.).
- **Application/next-gen:** inspects content — SQLi/XSS blocking, WAF (ModSecurity, Cloudflare).

### Q39. VPN — the tunnel explanation
Encrypts traffic inside a tunnel between your device and a gateway: private access over public internet. Types: **IPsec** (network layer), **OpenVPN/WireGuard** (often UDP), **TLS VPN** (443, sneaks past most firewalls). Business use: remote access to internal services, site-to-site links.

---

## Chapter 7 — Advanced & Scenario Questions

### Q40. What happens when you type `google.com` in the browser? (THE question — memorize this order)
1. Browser checks caches (HTTP cache, DNS cache, HSTS).
2. DNS resolution (recursive chain above) → IP.
3. TCP 3-way handshake (or QUIC 0-RTT).
4. TLS handshake (HTTPS).
5. HTTP request → route → server.
6. Reverse proxy/load balancer → app server → DB.
7. Response → browser parses HTML → CSS/JS → renders, loads sub-resources (each with its own DNS/TCP/TLS/HTTP cycle, often HTTP/2 multiplexed or from CDN).
8. WebSocket upgrades if needed; analytics requests fire.

### Q41. Why is my website slow? (diagnostic ladder)
Client → DNS latency (TTFB) → TLS handshake → network RTT → server processing → DB queries → large payloads → blocking JS → no CDN/caching. Measure with DevTools waterfall, `curl -w` timings, `traceroute`, and server-side profiling. Then: CDN, caching headers, HTTP/2/3, compression (gzip/br), DB indexing, connection pooling.

### Q42. Socket programming mental model
`socket()` → `bind` → `listen` → `accept` (server); `socket()` → `connect` (client). Every request = new connection (or keep-alive reuse). Non-blocking/evented models (asyncio, epoll) handle thousands of connections on one thread.

### Q43. gRPC vs REST vs GraphQL (modern interview)
- **REST:** resources + HTTP verbs, JSON, cache-friendly, simple — the default.
- **gRPC:** protobuf binary, HTTP/2, typed contracts, streaming — internal microservices, high throughput.
- **GraphQL:** single endpoint, client-declares-fields, solves over/under-fetching — but harder caching, no native file upload.
One-liner: "REST for external APIs, gRPC for internal service-to-service, GraphQL when clients need flexible shapes."

### Q44. Cloud networking basics (AWS one-liners)
VPC = private virtual network; subnets (public/private); security groups = stateful instance firewall; NACLs = stateless subnet firewall; Internet Gateway + NAT Gateway; Route 53 = DNS; ALB/NLB = L7/L4 load balancers; CloudFront = CDN; VPC peering/TGW = connect VPCs; private link for service access.

---

## Chapter 8 — Quick-Fire Round (30-second answers)

1. **Ports used by HTTPS?** 443 (HTTP 80, DNS 53, SSH 22, MySQL 3306).
2. **TTL in IP vs DNS?** IP TTL = hop limit; DNS TTL = cache lifetime. (Trick question!)
3. **Does UDP guarantee order?** No. TCP does.
4. **MTU?** Max frame size on a link — typical 1500 bytes; jumbo frames 9000.
5. **What is 127.0.0.1?** Loopback — yourself. `localhost` resolves to it (and ::1).
6. **NAT vs PAT?** NAT maps IPs, PAT also translates ports so many hosts share one IP.
7. **Symmetric vs asymmetric encryption?** One key both ways (AES, fast) vs key pair (RSA/ECDSA, slow, key exchange + signatures). TLS uses BOTH.
8. **Latency vs bandwidth?** Time for one byte vs bytes per second. A CDN cuts latency; a bigger pipe raises bandwidth.
9. **DNS over HTTPS/TLS?** Encrypting DNS lookups — privacy against ISP snooping.
10. **What does a cache control header do?** `Cache-Control: max-age=3600` — browser/CDN can serve from cache; `ETag` = validate.

---

## Chapter 9 — Worked Problems (interviewers love these)

### W1. Subnet the address and state usable hosts
`172.16.0.0/20` → mask 255.255.240.0 → 2^(32−20) = 4096 addresses → **hosts = 4096 − 2 = 4094**. Network address 172.16.0.0, broadcast 172.16.15.255. Always compute with `2^(32−prefix) − 2`.

### W2. TCP byte accounting / sequence numbers
Client sends 1000 bytes starting at seq = 3000. ACK will be `3000 + 1000 = 4000`, meaning "I've received up to byte 3999, send me 4000 next." If the sender gets 3 duplicate ACKs for 4000, it retransmits from 3000 (some bytes may have been delivered — hence fast retransmit).

### W3. Trace a packet through a NAT
Private host 192.168.1.5:43200 → public 8.8.8.8:80. Router rewrites src IP+port to its public IP with a new source port (PAT) and keeps an entry in the NAT table. Reply from 8.8.8.8:80 → router maps back to 192.168.1.5:43200. Both HTTP exchanges can share one public IP.

### W4. Which layer fails? The debugging story
- "I can ping the IP but not open the website" → likely **application/HTTP** (port blocked, proxy, TLS). If you can't ping either → **network/routing/firewall**.
- "Local devices work but internet doesn't" → NAT/DHCP/gateway issue.
- "Website loads locally but slow for distant users" → **CDN + latency** problem, not code.

### W5. Hand-compute a CDN routing choice
Two edges (Mumbai = 20ms, Singapore = 120ms). DNS returns the Mumbai edge IP (geo-near). User fetches 5 MB asset → ~5 MB / bandwidth, but the deciding factor is RTT × round trips. That's why CDNs advertise "cut RTT here" and use HTTP/2 + caching for the rest.

---

## Chapter 10 — Common Mistakes in Networking Interviews

```python
# Confusing 401 vs 403
# 401 = no/expired credentials (authenticate first)
# 403 = creds valid but not allowed (authorization failed)

# Saying "TLS encrypts the DATA with RSA" — wrong
# TLS uses asymmetric (RSA/ECDSA/ECDHE) only for handshake/key exchange,
# then SYMMETRIC AES for the actual data. "Asymmetric <-> handshake; symmetric <-> data."

# Mixing IP TTL with DNS TTL
# IP TTL = packet hop count (decremented per router); DNS TTL = cache lifetime seconds.

# "UDP can't be trusted" — it CAN do reliability at higher layers (QUIC does!)
# QUIC = reliability + ordering built on top of UDP, with 1-RTT/0-RTT connect.

# Switch vs Router — switch doesn't route IP, router doesn't learn MAC ports
# (link-layer forwarding vs network-layer forwarding)

# CORS is enforced by the browser, not the server — server just sends headers.
# curl bypasses CORS; a crawler sees nothing wrong.

# Calling everything "the internet is down" when it's DNS — DNS is usually #1 culprit.
```

---

## Chapter 11 — Deep-Dive Scenarios

### Q45. Why is HTTP/3 faster than HTTP/2 in real life?
HTTP/2 multiplexes streams over ONE TCP connection, but a single packet loss causes **TCP head-of-line blocking** — the whole connection stalls. HTTP/3 runs over QUIC (UDP), where each stream is independent: one stream's loss doesn't block others. Plus 1-RTT (or 0-RTT resumed) connection setup vs TCP+TLS's 2-3 RTTs.

### Q46. How does `traceroute` work?
Sends packets with incrementing TTL (1, 2, 3...). Each router that decrements TTL to 0 drops the packet and sends back an **ICMP time-exceeded** message revealing itself. Loop through until reaching the destination → you see every hop + its latency.

### Q47. What is SYN flood / what layer do DDoS attacks target?
SYN flood: attacker sends endless SYN without completing the handshake → server's backlog queue fills → legit clients can't connect. Mitigations: SYN cookies, tighter timeouts, rate limiting, DDoS protection (scrubbing). Understanding this shows you know TCP state and real-world defense.

### Q48. How do you make a REST API safe and fast over the network?
- HTTPS everywhere (TLS 1.2+), keep-alive/connection pooling.
- Compression (gzip/br), pagination, conditional requests (ETag/304).
- CDN for static + caching headers (Cache-Control, max-age).
- Rate limiting (429), timeouts + retries with backoff, idempotency keys for POST.
- IP allow-listing for internal services; mTLS for cluster-internal traffic.

### Q49. What is Eddystone/Beacon vs BLE — or more practically: when would you use WebSocket vs SSE vs long-poll?
Use **SSE** for one-way server pushes (notifications, live scores) — simpler, auto-reconnect, HTTP-compatible. Use **WebSocket** for mutual real-time (chat, gaming, collab) but you manage reconnection/heartbeats yourself. Avoid long-polling except for legacy.

---

## Chapter 12 — Final Recap (memory anchor)

```
PDNTSPA: Physical, Data-link, Network, Transport, Session, Presentation, Application
TCP: SYN -> SYN-ACK -> ACK | FIN x 2 + ACK x 2
UDP: 8-byte header, fire-and-forget | TCP: 20-byte, reliable, ordered, flow+congestion
Congestion: slow start -> additive increase -> fast retransmit -> fast recovery
DNS: cache -> root -> TLD -> authoritative (A, CNAME, MX, TXT)
HTTP: GET safe, POST not idempotent, 301 vs 302, 401 vs 403, 429, 503
TLS: handshake asymmetric -> data symmetric (ECDHE = forward secrecy)
DORA: DHCP Discover Offer Request Ack
L4 vs L7: IP+port vs content | forward proxy = client-side, reverse = server-side
HTTP/3 = QUIC/UDP kills TCP HOL blocking | traceroute = ICMP TTL-expired
```

---

## Chapter 13 — Cheat-Sheet Tables

These tables are the must-memorize reference. Print or screenshot them for last-minute revision.

### Table 1: Well-Known Ports

| Port | Protocol | Service | When asked |
|---|---|---|---|
| 20/21 | TCP | FTP (data/control) | legacy file transfer |
| 22 | TCP | SSH, SCP, SFTP | secure remote access |
| 23 | TCP | Telnet | insecure remote (never use) |
| 25 | TCP | SMTP | sending email |
| 53 | TCP+UDP | DNS | name resolution |
| 80 | TCP | HTTP | web traffic |
| 110 | TCP | POP3 | fetching email (old) |
| 143 | TCP | IMAP | fetching email (sync) |
| 443 | TCP | HTTPS/TLS | encrypted web |
| 993/995 | TCP | IMAPS/POP3S | encrypted email |
| 3306 | TCP | MySQL | relational DB |
| 5432 | TCP | PostgreSQL | relational DB |
| 6379 | TCP | Redis | cache/key-value |
| 8080 | TCP | HTTP alt | dev/proxy |
| 8443 | TCP | HTTPS alt | dev/proxy |
| 27017 | TCP | MongoDB | document DB |

### Table 2: HTTP Status Codes (grouped)

| Code | Name | Meaning | When to return |
|---|---|---|---|
| 200 | OK | Success | GET returns resource |
| 201 | Created | Resource created | POST success |
| 204 | No Content | Success, no body | DELETE success |
| 301 | Moved Permanently | New URL | domain change |
| 302 | Found | Temporary redirect | login redirects |
| 304 | Not Modified | Use cache | ETag match |
| 400 | Bad Request | Malformed syntax | invalid JSON |
| 401 | Unauthorized | Not authenticated | missing/expired token |
| 403 | Forbidden | Authenticated but no permission | valid token, wrong role |
| 404 | Not Found | Resource doesn't exist | wrong URL |
| 405 | Method Not Allowed | Wrong HTTP method | POST to read-only endpoint |
| 409 | Conflict | State conflict | duplicate creation |
| 429 | Too Many Requests | Rate limited | throttle client |
| 500 | Internal Server Error | Unhandled exception | bug/crash |
| 502 | Bad Gateway | Upstream invalid response | LB got bad reply from app |
| 503 | Service Unavailable | Server overloaded/down | maintenance window |
| 504 | Gateway Timeout | Upstream timeout | LB got no reply in time |

### Table 3: TLS 1.3 Handshake Timeline

| Step | Direction | Message | Key detail |
|---|---|---|---|
| 1 | Client → Server | ClientHello | supported ciphers, key share, SNI |
| 2 | Server → Client | ServerHello + EncryptedExtensions + Certificate + Finished | chosen cipher, cert, server key share |
| 3 | Client → Server | Finished | client verifies cert, both derive session key |
| 4 | Both | Application Data (AES-GCM) | symmetric encrypted bulk transfer |

Total round trips: **1 RTT** (TLS 1.3) vs 2-3 RTTs (TLS 1.2). Session resumption: **0-RTT** with PSK (pre-shared key).

### Table 4: Subnet Quick Reference

| Prefix | Mask | Total addresses | Usable hosts | Typical use |
|---|---|---|---|---|
| /8 | 255.0.0.0 | 16,777,216 | 16,777,214 | Class A |
| /16 | 255.255.0.0 | 65,536 | 65,534 | Class B |
| /20 | 255.255.240.0 | 4,096 | 4,094 | subnet carving |
| /24 | 255.255.255.0 | 256 | 254 | Class C, home LAN |
| /25 | 255.255.255.128 | 128 | 126 | split in half |
| /26 | 255.255.255.192 | 64 | 62 | small subnet |
| /27 | 255.255.255.224 | 32 | 30 | smaller |
| /28 | 255.255.255.240 | 16 | 14 | point-to-point+ |
| /30 | 255.255.255.252 | 4 | 2 | WAN link |
| /32 | 255.255.255.255 | 1 | 1 | host route |

Formula: usable hosts = 2^(32 - prefix) - 2. Always subtract 2 (network address + broadcast).

### Table 5: TCP vs UDP One-Liner Comparison

| Dimension | TCP | UDP |
|---|---|---|
| Setup | 3-way handshake | none |
| Delivery | guaranteed | best-effort |
| Order | guaranteed | not guaranteed |
| Speed | slower (headers + overhead) | faster |
| Flow control | sliding window | none |
| Congestion control | AIMD | none |
| Header size | 20 bytes min | 8 bytes |
| Use cases | HTTP, SSH, DB, email | DNS, VoIP, gaming, QUIC |

---

## Chapter 14 — Self-Test: 20 Rapid-Fire Questions

Answer each in one line. Check against the chapters above.

1. What is the unit of data at the Transport layer?
2. Name the TCP handshake steps in order.
3. What does a 403 status code mean?
4. What port does HTTPS use?
5. What is the formula for usable hosts in a /26 subnet?
6. What protocol maps IP addresses to MAC addresses on a LAN?
7. What is the difference between a hub and a switch?
8. What does DNS stand for and what record type maps a domain to an IPv4 address?
9. Which HTTP method is idempotent: POST or PUT?
10. What is the main difference between HTTP/2 and HTTP/3?
11. How many RTTs does a TLS 1.3 handshake take?
12. What is the DORA process in networking?
13. What is NAT and why is it used?
14. What type of firewall tracks connection state?
15. What does CORS stand for and which side enforces it?
16. What is the difference between forward and reverse proxy?
17. Name two dynamic routing protocols.
18. What is the TIME_WAIT state in TCP?
19. What is a CDN and how does it reduce latency?
20. What is the difference between flow control and congestion control?

### Answers

1. Segment.
2. SYN, SYN-ACK, ACK.
3. Authenticated but not authorized (permission denied).
4. 443.
5. 2^(32-26) - 2 = 62 hosts.
6. ARP (Address Resolution Protocol).
7. Hub broadcasts to all ports (Layer 1); switch forwards to learned MAC port (Layer 2).
8. Domain Name System; A record.
9. PUT.
10. HTTP/3 uses QUIC/UDP, eliminating TCP head-of-line blocking.
11. 1 RTT (0 RTT on resumption).
12. DHCP Discover, Offer, Request, Ack.
13. Network Address Translation; maps many private IPs behind one public IP.
14. Stateful firewall.
15. Cross-Origin Resource Sharing; the browser enforces it.
16. Forward proxy = client-side (hides clients); reverse proxy = server-side (load balancing, caching).
17. OSPF and BGP (also RIP).
18. Time the first closer waits (2x MSL) to drain delayed packets before closing the connection.
19. Content Delivery Network; caches static content at edge servers geographically near users.
20. Flow control = receiver tells sender how much buffer it has; congestion control = sender infers network capacity and adjusts sending rate.

---

## Chapter 15 — 10-Problem Drill

Work through these without looking at answers first. Each tests a different networking concept.

### Drill 1: Subnetting
You are given 10.0.0.0/22. How many usable host addresses exist? What is the broadcast address?
**Answer:** 2^(32-22) - 2 = 1022 usable hosts. Network = 10.0.0.0, broadcast = 10.0.3.255.

### Drill 2: Sequence Numbers
A TCP connection sends 500 bytes starting at seq = 1000. What ACK does the receiver send?
**Answer:** ACK = 1000 + 500 = 1500. Meaning: "I have received through byte 1499, send byte 1500 next."

### Drill 3: Status Code Diagnosis
A client gets a 502 Bad Gateway from nginx. What does this tell you?
**Answer:** Nginx (the reverse proxy) received an invalid response from the upstream application server. The app server may be crashing, returning malformed HTTP, or not running. Check app server logs, not nginx config.

### Drill 4: DNS Troubleshooting
`nslookup example.com` returns NXDOMAIN. Walk through what this means.
**Answer:** The authoritative nameserver for example.com says this domain does not exist. Either the domain was never registered, was deleted, or DNS records have not propagated yet. Check registrar status.

### Drill 5: TLS vs SSL
A client can connect with TLS 1.2 but not TLS 1.3. What is the most likely cause?
**Answer:** The server or load balancer has not been configured to support TLS 1.3 ciphers, or an intermediary (old LB, WAF) downgrades the connection. Check server cipher suite configuration.

### Drill 6: TCP RST
A client receives a TCP RST (reset) packet. What does this mean?
**Answer:** The peer actively refused the connection or aborted an existing one. Common causes: no service listening on the port, firewall dropping and sending RST, or application crash mid-connection.

### Drill 7: HTTP Caching
An API returns `Cache-Control: no-store, no-cache` and `Pragma: no-cache`. What does this mean?
**Answer:** The response must never be cached by any intermediary or browser. Every request must go to the origin server. Use for dynamic, sensitive, or real-time data.

### Drill 8: Load Balancing Strategy
You have a stateful application where sessions are stored in local server memory. Which load balancing algorithm should you use and why?
**Answer:** IP-hash (or sticky sessions). Round-robin would send the same user to different servers, breaking the session. Alternatively, externalize session state to Redis (stateless app pattern).

### Drill 9: ARP Poisoning
An attacker on the same LAN sends fake ARP replies. What attack are they performing and what is the impact?
**Answer:** ARP spoofing/poisoning. The attacker associates their MAC with the gateway's IP, so all victim traffic flows through the attacker first (man-in-the-middle). Mitigation: dynamic ARP inspection (DAI), static ARP entries, 802.1X.

### Drill 10: HTTP/2 Server Push
Explain why HTTP/2 server push is rarely used in practice.
**Answer:** Server push requires the server to predict which resources the client needs. If wrong, it wastes bandwidth (client cannot cancel mid-push easily). Modern alternatives (103 Early Hints, preload link headers) are simpler and more cache-friendly. Most CDNs and browsers have dropped push support.

---

## Chapter Quiz (5 MCQ)

1. During the TCP handshake, the server responds to SYN with:
   a) ACK  b) SYN-ACK  c) FIN  d) RST
   **Answer: b**

2. Which protocol is connectionless and best for real-time video?
   a) TCP  b) UDP  c) ICMP  d) FTP
   **Answer: b**

3. `172.16.0.0/20` has how many usable hosts per subnet?
   a) 254  b) 1022  c) 4094  d) 65534
   **Answer: c**

4. A 403 status code means:
   a) bad request  b) not authenticated  c) authenticated but not authorized  d) not found
   **Answer: c**

5. HTTP/3 runs on top of:
   a) TCP  b) UDP (QUIC)  c) SCTP  d) ICMP
   **Answer: b**

---

## Next
Continue with the **System Design framework** (`placement/07-system-design/interview/framework.md`) and the **ML system design cases** (`placement/gap-closure/ml-system-design-cases.md`) to pair networking knowledge with architecture interviews.
