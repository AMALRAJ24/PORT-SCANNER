import socket
import argparse
import threading
from datetime import datetime
from queue import Queue
 
# ─── Config ────────────────────────────────────────────────────────────────────
MAX_THREADS = 200
TIMEOUT     = 0.3   # seconds per connection attempt
 
# 50 most common ports used in penetration testing
COMMON_PORTS = [
    21, 22, 23, 25, 53, 80, 110, 111, 119, 135,
    139, 143, 194, 443, 445, 993, 995, 1723, 3306, 3389,
    5900, 8080, 8443, 8888, 8081, 1080, 1194, 6667, 27017, 6379,
    9200, 5432, 2181, 5000, 5001, 4444, 4848, 9090, 9999, 10000,
    161, 162, 389, 636, 1433, 1521, 2049, 2082, 2083, 2222
]
 
SERVICE_MAP = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 135: "MSRPC", 139: "NetBIOS", 143: "IMAP",
    443: "HTTPS", 445: "SMB", 993: "IMAPS", 995: "POP3S", 1433: "MSSQL",
    1521: "Oracle", 3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL",
    5900: "VNC", 6379: "Redis", 8080: "HTTP-Alt", 8443: "HTTPS-Alt",
    9200: "Elasticsearch", 27017: "MongoDB"
}
 
# ─── Core Scanner ───────────────────────────────────────────────────────────────
open_ports = []
lock       = threading.Lock()
queue      = Queue()
 
def scan_port(host: str, port: int) -> bool:
    """Attempt TCP connect to host:port. Returns True if open."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(TIMEOUT)
            result = s.connect_ex((host, port))
            return result == 0
    except (socket.error, OSError):
        return False
 
def worker(host: str):
    """Thread worker — pulls ports from queue, scans, records open ones."""
    while True:
        port = queue.get()
        if port is None:
            break
        if scan_port(host, port):
            service = SERVICE_MAP.get(port, "Unknown")
            with lock:
                open_ports.append((port, service))
                print(f"  [OPEN]    {port:<6}  {service}")
        else:
            with lock:
                print(f"  [CLOSED]  {port:<6}")
 
# ─── Argument Parsing ───────────────────────────────────────────────────────────
def parse_ports(port_arg: str) -> list[int]:
    """Parse port argument: '80', '1-1000', or '80,443,8080'."""
    ports = []
    for part in port_arg.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-")
            ports.extend(range(int(start), int(end) + 1))
        else:
            ports.append(int(part))
    return sorted(set(ports))
 
def resolve_host(target: str) -> str:
    """Resolve hostname to IP address."""
    try:
        ip = socket.gethostbyname(target)
        return ip
    except socket.gaierror:
        print(f"[ERROR] Cannot resolve host: {target}")
        exit(1)
 
# ─── Main ───────────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(
        description="Multi-threaded TCP Port Scanner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
  python3 port_scanner.py -t 192.168.1.1 -p 1-1000
  python3 port_scanner.py -t scanme.nmap.org --common
  python3 port_scanner.py -t 10.0.0.1 -p 80,443,8080 --threads 200"""
    )
    parser.add_argument("-t", "--target",  required=True,  help="Target host (IP or hostname)")
    parser.add_argument("-p", "--ports",   default=None,   help="Port(s): '80', '1-1024', '80,443'")
    parser.add_argument("--common",        action="store_true", help="Scan 50 most common ports")
    parser.add_argument("--threads",       type=int, default=MAX_THREADS, help=f"Thread count (default: {MAX_THREADS})")
    args = parser.parse_args()
 
    if not args.ports and not args.common:
        parser.error("Specify --ports or --common")
 
    target_ip = resolve_host(args.target)
    ports     = COMMON_PORTS if args.common else parse_ports(args.ports)
    threads   = min(args.threads, 500)
 
    print(f"\n{'='*50}")
    print(f"  Target   : {args.target} ({target_ip})")
    print(f"  Ports    : {'Common (50)' if args.common else args.ports}")
    print(f"  Threads  : {threads}")
    print(f"  Started  : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*50}\n")
 
    # Launch worker threads
    thread_pool = []
    for _ in range(threads):
        t = threading.Thread(target=worker, args=(target_ip,), daemon=True)
        t.start()
        thread_pool.append(t)
 
    # Enqueue ports
    for port in ports:
        queue.put(port)
 
    # Signal workers to stop
    for _ in range(threads):
        queue.put(None)
 
    queue.join()
 
    # Summary
    print(f"\n{'='*50}")
    print(f"  Scan complete: {datetime.now().strftime('%H:%M:%S')}")
    print(f"  Ports scanned : {len(ports)}")
    print(f"  Open ports    : {len(open_ports)}")
    if open_ports:
        print(f"\n  PORT     SERVICE")
        print(f"  {'─'*20}")
        for port, service in sorted(open_ports):
            print(f"  {port:<8} {service}")
    print(f"{'='*50}\n")
 
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n  [!] Scan interrupted by user. Exiting cleanly.\n")
    finally:
        import sys
        sys.exit(0)
