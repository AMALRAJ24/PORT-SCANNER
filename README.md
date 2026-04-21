# 🔍 Port Scanner

A multi-threaded TCP port scanner built in Python to identify open services on a target host. Simulates the core reconnaissance methodology used in penetration testing.

> ⚠️ **Disclaimer:** This tool is intended for educational purposes and authorized security testing only. Never scan systems you do not own or have explicit permission to test.

---

## 📸 Sample Output

```
==================================================
  Target   : 127.0.0.1 (127.0.0.1)
  Ports    : Common (50)
  Threads  : 100
  Started  : 2026-04-21 10:30:00
==================================================

  [OPEN]  21      FTP
  [OPEN]  53      DNS
  [OPEN]  443     HTTPS

==================================================
  Scan complete: 10:30:08
  Ports scanned : 50
  Open ports    : 3

  PORT     SERVICE
  ────────────────────
  21       FTP
  53       DNS
  443      HTTPS
==================================================
```

---

## 🚀 Features

- Multi-threaded scanning (up to 500 threads) for fast results
- Supports single port, port range, comma-separated ports, and common-ports mode
- Automatic service fingerprinting (SSH, FTP, HTTP, RDP, MySQL, MongoDB, and more)
- Hostname resolution — works with both IPs and domain names
- Clean Ctrl+C exit handling
- Auto-exits after scan completes

---

## 🛠️ Requirements

- Python 3.6+
- No external libraries — uses only Python standard library (`socket`, `threading`, `queue`)

---

## ⚙️ Installation

```bash
git clone https://github.com/AMALRAJ24/port-scanner.git
cd port-scanner
```

No pip install needed.

---

## 📖 Usage

```bash
# Scan common 50 ports
python port_scanner.py -t 127.0.0.1 --common

# Scan a port range
python port_scanner.py -t 192.168.1.1 -p 1-1000

# Scan specific ports
python port_scanner.py -t 192.168.1.1 -p 80,443,22,3306

# Scan with more threads (faster)
python port_scanner.py -t 192.168.1.1 -p 1-5000 --threads 300
```

### Arguments

| Argument | Description | Example |
|----------|-------------|---------|
| `-t` | Target IP or hostname **(required)** | `-t 192.168.1.1` |
| `-p` | Port(s) to scan | `-p 80` or `-p 1-1000` or `-p 80,443` |
| `--common` | Scan 50 most common pen-test ports | `--common` |
| `--threads` | Number of threads (default: 100, max: 500) | `--threads 200` |

---

## 🧠 How It Works

1. Resolves the target hostname to an IP address
2. Spawns a thread pool using Python's `threading` and `queue` modules
3. Each thread attempts a TCP connect (`connect_ex`) to a port
4. If the connection succeeds (returns 0), the port is marked **OPEN**
5. Matches open ports against a service dictionary for fingerprinting
6. Prints a summary on completion

This is the same core mechanism used by tools like **Nmap** and **Masscan**.

---

## 📡 Common Ports Scanned (--common mode)

| Port | Service | Port | Service |
|------|---------|------|---------|
| 21 | FTP | 3306 | MySQL |
| 22 | SSH | 3389 | RDP |
| 23 | Telnet | 5432 | PostgreSQL |
| 25 | SMTP | 5900 | VNC |
| 53 | DNS | 6379 | Redis |
| 80 | HTTP | 8080 | HTTP-Alt |
| 443 | HTTPS | 27017 | MongoDB |
| 445 | SMB | 9200 | Elasticsearch |

---

## 🔐 Legal & Ethical Use

Only use this tool on:
- Your own machine (`127.0.0.1`)
- Your own home/lab network (`192.168.x.x`)
- Practice targets like `scanme.nmap.org` (Nmap officially permits this)
- Systems you have **written permission** to test

Unauthorized port scanning may violate computer fraud laws in your country.

---

## 📚 Concepts Demonstrated

- TCP/IP networking and socket programming
- Multi-threading and producer-consumer pattern
- Network reconnaissance methodology (PTES / CEH framework)
- Service enumeration — Step 1 of penetration testing

---

## 👤 Author

**Amal Raj R**
- GitHub: [@AMALRAJ24](https://github.com/AMALRAJ24)
- LinkedIn: [ajx4](https://linkedin.com/in/ajx4)
- TryHackMe: Top 25% globally

---

## 📄 License

This project is licensed under the MIT License — free to use, modify, and distribute with attribution.
