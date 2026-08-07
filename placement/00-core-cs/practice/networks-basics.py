"""
Networking Basics â€” TCP, HTTP, DNS
Simulates a TCP handshake, HTTP request/response, and DNS lookup
"""

import socket
import json
from dataclasses import dataclass
from datetime import datetime, timezone


# TCP Three-Way Handshake Simulation
@dataclass
class TCPSegment:
    syn: bool = False
    ack: bool = False
    fin: bool = False
    seq: int = 0
    ack_num: int = 0


def tcp_handshake():
    print("=== TCP Three-Way Handshake ===")
    client_seq = 100
    server_seq = 300

    step1 = TCPSegment(syn=True, seq=client_seq)
    print(f"[CLIENT] SYN â†’ seq={step1.seq}")
    step2 = TCPSegment(syn=True, ack=True, seq=server_seq, ack_num=client_seq + 1)
    print(f"[SERVER] SYN-ACK â†’ seq={step2.seq}, ack={step2.ack_num}")
    step3 = TCPSegment(ack=True, seq=client_seq + 1, ack_num=server_seq + 1)
    print(f"[CLIENT] ACK â†’ seq={step3.seq}, ack={step3.ack_num}")
    print("Connection established!")
    return (step3.seq, step3.ack_num)


# HTTP Request / Response Simulation
def http_request(method: str, path: str, host: str = "example.com") -> str:
    request = f"{method} {path} HTTP/1.1\r\nHost: {host}\r\nUser-Agent: NetSim/1.0\r\nAccept: */*\r\nConnection: close\r\n\r\n"
    return request


def http_response(status_code: int, body: str) -> str:
    status_map = {200: "OK", 404: "Not Found", 500: "Internal Server Error", 301: "Moved Permanently"}
    response = f"HTTP/1.1 {status_code} {status_map.get(status_code, 'Unknown')}\r\n"
    response += f"Date: {datetime.now(timezone.utc).isoformat()}\r\n"
    response += "Content-Type: text/plain\r\n"
    response += f"Content-Length: {len(body)}\r\n\r\n"
    response += body
    return response


def simulate_http():
    print("\n=== HTTP Request/Response ===")
    req = http_request("GET", "/api/data")
    print(f"Request:\n{req}")
    res = http_response(200, '{"message": "hello world", "status": "ok"}')
    print(f"Response:\n{res}")


# DNS Lookup Simulation
def dns_lookup(domain: str) -> str:
    cache = {"example.com": "93.184.216.34", "google.com": "142.250.80.46", "localhost": "127.0.0.1"}
    print(f"\n=== DNS Lookup: {domain} ===")
    if domain in cache:
        print(f"[CACHE HIT] {domain} â†’ {cache[domain]}")
        return cache[domain]
    print(f"[MISS] Querying root server for {domain}...")
    print(f"[MISS] Querying TLD server...")
    print(f"[MISS] Querying authoritative server...")
    ip = "198.51.100.1"
    print(f"[RESOLVED] {domain} â†’ {ip}")
    return ip


# End-to-end simulation
def full_session():
    tcp_handshake()
    simulate_http()
    dns_lookup("example.com")
    print("\nSession complete.")


if __name__ == "__main__":
    full_session()
