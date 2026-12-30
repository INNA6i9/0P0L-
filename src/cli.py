import sys
import json
import shlex
import urllib.request
import urllib.error
from pathlib import Path
from scope import classify_ip, is_in_scope

VERSION = "0.3.0"

RED = "\033[91m"
BOLD = "\033[1m"
DIM = "\033[2m"
RESET = "\033[0m"

CONFIG_DIR = Path.home() / ".config" / "0p0l"
API_CONFIG_FILE = CONFIG_DIR / "api.json"

BANNER = r"""
  ██████╗ ██████╗  ██████╗ ██╗     
 ██╔═████╗██╔══██╗██╔═████╗██║     
 ██║██╔██║██████╔╝██║██╔██║██║     
 ████╔╝██║██╔═══╝ ████╔╝██║██║     
 ╚██████╔╝██║     ╚██████╔╝███████╗
  ╚═════╝ ╚═╝      ╚═════╝ ╚══════╝
"""

def print_banner():
    print(f"{RED}{BOLD}{BANNER}{RESET}")

def load_api_config() -> dict:
    if not API_CONFIG_FILE.exists():
        return {}
    try:
        return json.loads(API_CONFIG_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {}

def save_api_config(endpoint: str, api_key: str):
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    data = {"endpoint": endpoint.rstrip("/"), "api_key": api_key}
    API_CONFIG_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")

def show_info():
    print_banner()
    print(f"{RED}{BOLD}0P0L - Modular Network Mapping & CLI Layout{RESET}")
    print(f"{RED}Maker / Dev : YIIB6I9 (Alias: Cqcpzxllc N0Y0N){RESET}")
    print(f"{RED}Company     : 0SINT C0DEX-INDU 6-I-9 INDUSTRY'S{RESET}")
    print(f"{RED}Repository  : https://github.com/INNA6i9/0P0L-.git{RESET}")
    print(f"{RED}Version     : {VERSION}{RESET}")

def show_help():
    print_banner()
    print(f"{RED}{BOLD}0P0L CLI Commands:{RESET}")
    print(f"  {RED}0p0l{RESET}                           Launch interactive 0P0L CLI")
    print(f"  {RED}0p0l -v{RESET}                        Show version")
    print(f"  {RED}0p0l help{RESET}                      Show this help menu")
    print(f"  {RED}0p0l info{RESET}                      Show developer & company info")
    print(f"  {RED}0p0l ip <ip_address>{RESET}           Validate IP & check allowlist scope")
    print(f"  {RED}0p0l api set <url> <key>{RESET}       Save your own API endpoint & key")
    print(f"  {RED}0p0l api status{RESET}                Check saved API configuration")
    print(f"  {RED}0p0l api call <path>{RESET}           Send GET request using your API key")
    print(f"  {RED}0p0l api clear{RESET}                 Remove saved API configuration")
    print(f"\n{RED}{BOLD}Interactive Session Commands:{RESET}")
    print(f"  {RED}/help{RESET}, {RED}/info{RESET}, {RED}/ip <ip>{RESET}, {RED}/api ...{RESET}, {RED}/clear{RESET}, {RED}/exit{RESET}")

def handle_ip(args):
    if not args:
        print(f"{RED}Usage: 0p0l ip <ip_address>{RESET}")
        return
    target = args[0]
    allowed, reason = is_in_scope(target)
    print(f"{RED}{BOLD}[ IP CHECK ]{RESET}")
    print(f"  Target   : {target}")
    print(f"  In Scope : {allowed} ({reason})")
    try:
        meta = classify_ip(target)
        print(f"  Version  : {meta['version']}")
        print(f"  Private  : {meta['is_private']}")
        print(f"  Loopback : {meta['is_loopback']}")
    except ValueError:
        print(f"  {RED}Error    : Invalid IP format{RESET}")

def handle_api(args):
    if not args:
        print(f"{RED}Usage: 0p0l api <set|status|call|clear>{RESET}")
        return
    sub = args[0]

    if sub == "set":
        if len(args) < 3:
            print(f"{RED}Usage: 0p0l api set <base_url> <your_api_key>{RESET}")
            return
        save_api_config(args[1], args[2])
        print(f"{RED}[OK] Your API config saved to {API_CONFIG_FILE}{RESET}")

    elif sub == "status":
        cfg = load_api_config()
        if not cfg:
            print(f"{RED}[!] No API configured yet. Use: 0p0l api set <url> <key>{RESET}")
            return
        masked = cfg.get("api_key", "")
        masked = (masked[:4] + "****" + masked[-2:]) if len(masked) > 6 else "****"
        print(f"{RED}{BOLD}[ API STATUS ]{RESET}")
        print(f"  Endpoint : {cfg.get('endpoint')}")
        print(f"  API Key  : {masked}")

    elif sub == "call":
        cfg = load_api_config()
        if not cfg:
            print(f"{RED}[!] No API configured. Run: 0p0l api set <url> <key>{RESET}")
            return
        path = args[1] if len(args) > 1 else ""
        url = cfg["endpoint"] + ("/" + path.lstrip("/") if path else "")
        req = urllib.request.Request(
            url,
            headers={
                "Authorization": f"Bearer {cfg['api_key']}",
                "User-Agent": f"0P0L-CLI/{VERSION}",
            },
        )
        print(f"{RED}{BOLD}[ API REQUEST ]{RESET} {url}\n")
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                body = resp.read().decode("utf-8", errors="replace")
                print(body)
        except urllib.error.HTTPError as e:
            print(f"{RED}HTTP Error {e.code}: {e.reason}{RESET}")
        except Exception as e:
            print(f"{RED}Request failed: {e}{RESET}")

    elif sub == "clear":
        if API_CONFIG_FILE.exists():
            API_CONFIG_FILE.unlink()
            print(f"{RED}[OK] Saved API configuration removed.{RESET}")
        else:
            print(f"{RED}[!] Nothing to clear.{RESET}")

    else:
        print(f"{RED}Unknown api subcommand: {sub}{RESET}")
        print(f"{DIM}Use: set | status | call | clear{RESET}")

def execute_command(args: list[str]) -> bool:
    """Returns False if the session should exit."""
    if not args:
        return True

    cmd = args[0].lstrip("/").lower()
    rest = args[1:]

    if cmd in ("exit", "quit", "q"):
        return False
    if cmd == "clear":
        print("\033[2J\033[H", end="")
        print_banner()
    elif cmd in ("-v", "--version", "version"):
        print(f"{RED}0P0L {VERSION}{RESET}")
    elif cmd in ("help", "-h", "--help"):
        show_help()
    elif cmd == "info":
        show_info()
    elif cmd == "ip":
        handle_ip(rest)
    elif cmd == "api":
        handle_api(rest)
    else:
        print(f"{RED}Unknown command: {args[0]}{RESET}")
        print("Type /help to see available commands.")
    return True

def run_interactive():
    print_banner()
    print(f"{RED}{BOLD}0P0L Interactive CLI{RESET} {DIM}(type /help for commands, /exit to quit){RESET}\n")
    while True:
        try:
            line = input(f"{RED}{BOLD}0p0l>{RESET} ").strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n{RED}Exiting 0P0L CLI.{RESET}")
            break
        if not line:
            continue
        try:
            parts = shlex.split(line)
        except ValueError as e:
            print(f"{RED}Parse error: {e}{RESET}")
            continue
        if not execute_command(parts):
            break

def main():
    args = sys.argv[1:]
    if not args:
        run_interactive()
        return
    execute_command(args)

if __name__ == "__main__":
    main()
