import ipaddress
from pathlib import Path

DEFAULT_ALLOWLIST = Path(__file__).resolve().parent.parent / "config" / "allowlist.yaml"

def load_allowlist(path: Path = DEFAULT_ALLOWLIST) -> list[str]:
    if not path.exists():
        return []
    entries: list[str] = []
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("-"):
            line = line[1:].strip().strip('"').strip("'")
        if line:
            entries.append(line)
    return entries

def classify_ip(target: str) -> dict[str, str]:
    addr = ipaddress.ip_address(target)
    return {
        "ip": str(addr),
        "version": f"IPv{addr.version}",
        "is_private": str(addr.is_private),
        "is_loopback": str(addr.is_loopback),
    }

def is_in_scope(target: str, allowlist_path: Path = DEFAULT_ALLOWLIST) -> tuple[bool, str]:
    try:
        addr = ipaddress.ip_address(target)
    except ValueError:
        return False, "Invalid IP address format"

    entries = load_allowlist(allowlist_path)
    for entry in entries:
        try:
            if "/" in entry:
                net = ipaddress.ip_network(entry, strict=False)
                if addr in net:
                    return True, f"Matched allowlist network {net}"
            else:
                if addr == ipaddress.ip_address(entry):
                    return True, f"Matched allowlist IP {entry}"
        except ValueError:
            continue

    return False, "Target is not in config/allowlist.yaml"
