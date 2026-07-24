#!/usr/bin/env python3
"""
TCP Port Scanner (with banner grabbing)
-----------------------------------------
A multi-threaded CLI port scanner for AUTHORIZED security testing on systems
and networks you own or have explicit written permission to test.

⚠️ DISCLAIMER: Unauthorized scanning of systems you do not own or have
permission to test may be illegal in your jurisdiction. Use only on lab
environments, localhost, or systems you have explicit authorization for.

Usage:
    python3 scanner.py --target 127.0.0.1 --ports 1-1024
    python3 scanner.py --target 192.168.1.1 --ports 20,21,22,80,443
"""

import argparse
import socket
import threading
import queue
import time

print_lock = threading.Lock()
results = []


def parse_ports(port_str):
    ports = set()
    for part in port_str.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-")
            ports.update(range(int(start), int(end) + 1))
        else:
            ports.add(int(part))
    return sorted(ports)


def grab_banner(sock):
    try:
        sock.settimeout(1)
        banner = sock.recv(1024).decode(errors="ignore").strip()
        return banner if banner else "No banner"
    except Exception:
        return "No banner"


def scan_port(target, port, timeout):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((target, port))
        if result == 0:
            banner = grab_banner(sock)
            with print_lock:
                print(f"  [OPEN]   Port {port:<6} | {banner[:60]}")
            results.append((port, "OPEN", banner))
        sock.close()
    except socket.error:
        pass


def worker(target, timeout, q):
    while not q.empty():
        port = q.get()
        scan_port(target, port, timeout)
        q.task_done()


def main():
    parser = argparse.ArgumentParser(description="Multi-threaded TCP port scanner with banner grabbing.")
    parser.add_argument("--target", required=True, help="Target IP or hostname")
    parser.add_argument("--ports", default="1-1024", help="Port range or list, e.g. 1-1024 or 22,80,443")
    parser.add_argument("--threads", type=int, default=50, help="Number of concurrent threads (default: 50)")
    parser.add_argument("--timeout", type=float, default=0.5, help="Socket timeout in seconds (default: 0.5)")
    args = parser.parse_args()

    ports = parse_ports(args.ports)

    print(f"\n{'='*55}")
    print(f"  TCP PORT SCANNER")
    print(f"{'='*55}")
    print(f"  Target : {args.target}")
    print(f"  Ports  : {len(ports)} port(s) to scan")
    print(f"  Threads: {args.threads}")
    print(f"{'='*55}\n")
    print("  ⚠️  For authorized testing only.\n")

    start_time = time.time()

    q = queue.Queue()
    for port in ports:
        q.put(port)

    threads = []
    for _ in range(args.threads):
        t = threading.Thread(target=worker, args=(args.target, args.timeout, q))
        t.daemon = True
        t.start()
        threads.append(t)

    q.join()

    elapsed = round(time.time() - start_time, 2)
    print(f"\n{'='*55}")
    print(f"  Scan complete in {elapsed}s — {len(results)} open port(s) found")
    print(f"{'='*55}\n")


if __name__ == "__main__":
    main()
