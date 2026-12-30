import ipaddress
import shutil
import socket
import subprocess
from typing import List


def validate_target(target: str) -> str:
    target = target.strip()
    if not target:
        raise ValueError("Target is empty.")
    try:
        ipaddress.ip_address(target)
        return target
    except ValueError:
        pass
    try:
        ipaddress.ip_network(target, strict=False)
        return target
    except ValueError:
        pass
    # Basic hostname check
    socket.gethostbyname(target)
    return target


def tcp_connect_check(host: str, ports: List[int], timeout: float = 1.5) -> dict:
    resolved_ip = socket.gethostbyname(host)
    open_ports = []
    for port in ports:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            if sock.connect_ex((resolved_ip, port)) == 0:
                open_ports.append(port)
    return {"target": host, "ip": resolved_ip, "open_ports": open_ports}


def run_nmap_authorized(target: str, args: List[str] | None = None) -> str:
    nmap_bin = shutil.which("nmap")
    if not nmap_bin:
        return "nmap is not installed in this environment. Install it with: pkg install root-repo && pkg install nmap (or use tcp_connect_check)."
    safe_target = validate_target(target)
    cmd = [nmap_bin, *(args or ["-Pn", "-T4", "--top-ports", "20"]), safe_target]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    return proc.stdout if proc.returncode == 0 else (proc.stderr or proc.stdout)
