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

## 9. Routing Algorithms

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

## 10. Network Devices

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

---

## Summary

```
Concept         Key Points
────────────────────────────────────
OSI Model       7 layers
TCP/IP Model    4 layers
TCP             Reliable, connection-oriented
UDP             Unreliable, connectionless
HTTP            Request-response protocol
HTTPS           HTTP + SSL/TLS
DNS             Domain to IP translation
IP Addressing   Network and host portions
```
