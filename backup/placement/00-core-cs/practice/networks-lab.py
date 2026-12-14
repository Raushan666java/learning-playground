"""Networks — runnable practice: subnetting, IP classes, checksum, HTTP.
Run:  python networks-lab.py"""

import ipaddress
import socket
import struct


# ---------------------------------------------------------- Subnetting
def ip_to_int(ip):
    return int(ipaddress.IPv4Address(ip))


def int_to_ip(n):
    return str(ipaddress.IPv4Address(n))


def subnet_info(ip, prefix):
    """Return (network, broadcast, first_usable, last_usable, host_count)."""
    addr = ip_to_int(ip)
    mask = (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF
    network = addr & mask
    broadcast = network | (~mask & 0xFFFFFFFF)
    hosts = 2 ** (32 - prefix) - 2
    return (int_to_ip(network), int_to_ip(broadcast),
            int_to_ip(network + 1), int_to_ip(broadcast - 1), hosts)


def ip_class(ip):
    first = int(ip.split(".")[0])
    if 1 <= first <= 126:
        return "A"
    if first == 127:
        return "loopback"
    if 128 <= first <= 191:
        return "B"
    if 192 <= first <= 223:
        return "C"
    if 224 <= first <= 239:
        return "D (multicast)"
    return "E (reserved)"


def is_private(ip):
    return ipaddress.IPv4Address(ip).is_private


def is_in_subnet(ip, network, prefix):
    return ipaddress.IPv4Address(ip) in ipaddress.IPv4Network(
        f"{network}/{prefix}", strict=False)


# ------------------------------------------------------------ Checksum
def ones_complement_checksum(data: bytes) -> int:
    """IPv4-style 16-bit ones' complement checksum over arbitrary bytes."""
    if len(data) % 2:
        data += b"\x00"                                # pad with zero
    total = 0
    for i in range(0, len(data), 2):
        total += struct.unpack(">H", data[i:i + 2])[0]
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)       # fold carry
    return (~total) & 0xFFFF


# ---------------------------------------------------------------- HTTP
def status_category(code):
    if 100 <= code <= 199:
        return "informational"
    if 200 <= code <= 299:
        return "success"
    if 300 <= code <= 399:
        return "redirect"
    if 400 <= code <= 499:
        return "client error"
    if 500 <= code <= 599:
        return "server error"
    return "unknown"


IDEMPOTENT_METHODS = {"GET", "PUT", "DELETE", "HEAD", "OPTIONS", "TRACE"}


def is_idempotent(method):
    return method.upper() in IDEMPOTENT_METHODS


# ------------------------------------------------------- TCP handshake
def tcp_handshake(client_syn=True, server_acks=True):
    """Model the 3-way handshake states; return final state."""
    if not client_syn:
        return "LISTEN"
    if not server_acks:
        return "SYN_SENT"
    return "ESTABLISHED"


def tcp_teardown_steps():
    return ["FIN (client)", "ACK (server)", "FIN (server)", "ACK (client)"]


# ----------------------------------------------------------- Load balancing
def lb_pick_round_robin(servers, counter):
    return servers[counter % len(servers)][0]


def lb_pick_least_connections(servers):
    return min(servers, key=lambda s: s[1])[0]


# ================================================================== TESTS
def test_subnetting():
    assert subnet_info("192.168.1.0", 26) == (
        "192.168.1.0", "192.168.1.63", "192.168.1.1", "192.168.1.62", 62)
    assert subnet_info("192.168.1.135", 26) == (
        "192.168.1.128", "192.168.1.191", "192.168.1.129", "192.168.1.190", 62)
    assert subnet_info("10.0.0.0", 8)[4] == 16777214
    assert subnet_info("192.168.1.0", 24)[4] == 254
    assert is_in_subnet("192.168.1.135", "192.168.1.128", 26)
    assert not is_in_subnet("192.168.1.100", "192.168.1.128", 26)
    print("subnetting OK")


def test_ip_classes():
    assert ip_class("10.0.0.1") == "A"
    assert ip_class("172.16.0.1") == "B"
    assert ip_class("192.168.1.1") == "C"
    assert ip_class("127.0.0.1") == "loopback"
    assert ip_class("224.0.0.1") == "D (multicast)"
    assert ip_class("240.0.0.1") == "E (reserved)"
    assert is_private("192.168.1.5")
    assert is_private("10.1.2.3")
    assert not is_private("8.8.8.8")
    print("IP classes OK")


def test_checksum():
    assert ones_complement_checksum(b"Hello") == 0xDC2D
    echo = ones_complement_checksum(b"echo")
    echo2 = ones_complement_checksum(b"echo")
    assert echo == echo2                                 # deterministic
    print(f"checksum OK ({echo:#06x})")


def test_http():
    assert status_category(200) == "success"
    assert status_category(404) == "client error"
    assert status_category(503) == "server error"
    assert status_category(301) == "redirect"
    assert is_idempotent("GET")
    assert is_idempotent("PUT")
    assert not is_idempotent("POST")
    assert not is_idempotent("PATCH")
    print("HTTP OK")


def test_tcp():
    assert tcp_handshake(True, True) == "ESTABLISHED"
    assert tcp_handshake(True, False) == "SYN_SENT"
    assert tcp_handshake(False, True) == "LISTEN"
    assert len(tcp_teardown_steps()) == 4
    print("TCP handshake OK")


def test_lb():
    servers = [("s1", 3), ("s2", 1), ("s3", 5)]
    assert lb_pick_round_robin(servers, 0) == "s1"
    assert lb_pick_round_robin(servers, 4) == "s2"
    assert lb_pick_least_connections(servers) == "s2"
    print("load balancing OK")


if __name__ == "__main__":
    test_subnetting()
    test_ip_classes()
    test_checksum()
    test_http()
    test_tcp()
    test_lb()
    print("\nALL TESTS PASSED")
