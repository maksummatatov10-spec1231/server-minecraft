#!/usr/bin/env python3
"""Minecraft Server List Ping (protocol 774 / 1.21.11), to prove the server is
really up and to read back the MOTD and version we configured.

Usage: ping.py [host] [port] [protocol]
Prints the decoded status JSON (description, version, players) or raises.
"""
import json
import socket
import struct
import sys
import time


def varint(value):
    out = b""
    value &= 0xFFFFFFFF
    while True:
        byte = value & 0x7F
        value >>= 7
        out += bytes([byte | (0x80 if value else 0)])
        if not value:
            return out


def read_varint(sock):
    num = 0
    for i in range(5):
        byte = sock.recv(1)[0]
        num |= (byte & 0x7F) << (7 * i)
        if not byte & 0x80:
            return num
    return num


def recv_exact(sock, n):
    buf = b""
    while len(buf) < n:
        chunk = sock.recv(n - len(buf))
        if not chunk:
            raise ConnectionError("socket closed")
        buf += chunk
    return buf


def packet(payload):
    return varint(len(payload)) + payload


def ping(host="127.0.0.1", port=25565, protocol=774, timeout=8):
    with socket.create_connection((host, port), timeout=timeout) as s:
        host_b = host.encode()
        handshake = (varint(0x00) + varint(protocol) + varint(len(host_b)) + host_b
                     + struct.pack(">H", port) + varint(1))
        s.sendall(packet(handshake))
        s.sendall(packet(varint(0x00)))          # status request
        read_varint(s)                            # packet length
        read_varint(s)                            # packet id
        length = read_varint(s)
        return json.loads(recv_exact(s, length).decode("utf-8"))


def wait_and_ping(host, port, wait=180):
    deadline = time.time() + wait
    last = None
    while time.time() < deadline:
        try:
            return ping(host, port)
        except Exception as exc:  # noqa: BLE001
            last = exc
            time.sleep(2)
    raise SystemExit(f"server did not answer: {last}")


def main():
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 25565
    protocol = int(sys.argv[3]) if len(sys.argv) > 3 else 774
    data = wait_and_ping(host, port)
    desc = data.get("description")
    if isinstance(desc, dict):
        desc = json.dumps(desc, ensure_ascii=False)
    print("MOTD RAW :", desc)
    ver = data.get("version", {})
    print("VERSION  :", ver.get("name"), "protocol", ver.get("protocol"))
    players = data.get("players", {})
    print("PLAYERS  :", players.get("online"), "/", players.get("max"))
    print("SAMPLE   :", (players.get("sample") or [])[:3])
    return 0


if __name__ == "__main__":
    sys.exit(main())
