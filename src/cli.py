
def _handle_ip_command(arg: str) -> str:
    from src.net_diag import tcp_connect_check, run_nmap_authorized, validate_target
    import json

    parts = arg.strip().split()
    if not parts:
        return "Usage: /ip <host|ip|cidr> [--json] [--nmap]"
    target = parts[0]
    as_json = "--json" in parts
    use_nmap = "--nmap" in parts
    try:
        safe_target = validate_target(target)
        if use_nmap:
            return run_nmap_authorized(safe_target)
        ports = [21, 22, 53, 80, 443, 8080]
        result = tcp_connect_check(safe_target, ports)
        if as_json:
            return json.dumps(result, indent=2)
        open_str = ", ".join(map(str, result["open_ports"])) or "none"
        return f"Target: {result['target']} ({result['ip']}) | Open ports: {open_str}"
    except Exception as exc:
        return f"IP check error: {exc}"

import sys
import os
import re
import json
import shlex
import urllib.request
import urllib.error
from pathlib import Path
from scope import classify_ip, is_in_scope

VERSION = "0.4.0"

RED = "\033[91m"
BOLD = "\033[1m"
DIM = "\033[2m"
RESET = "\033[0m"

CONFIG_DIR = Path.home() / ".config" / "0p0l"
API_CONFIG_FILE = CONFIG_DIR / "api.json"
WORKSPACE_DIR = Path.cwd()

PROVIDERS = {
    "1": ("gemini", "Google Gemini", "gemini-3.5-flash-lite"),
    "2": ("openai", "OpenAI", "gpt-4o-mini"),
    "3": ("deepseek", "DeepSeek", "deepseek-chat"),
    "4": ("groq", "Groq", "llama-3.3-70b-versatile"),
}

BANNER = r"""
  ██████╗ ██████╗  ██████╗ ██╗     
 ██╔═████╗██╔══██╗██╔═████╗██║     
 ██║██╔██║██████╔╝██║██╔██║██║     
 ████╔╝██║██╔═══╝ ████╔╝██║██║     
 ╚██████╔╝██║     ╚██████╔╝███████╗
  ╚═════╝ ╚═╝      ╚═════╝ ╚══════╝
"""

SYSTEM_PROMPT = (
    "You are 0P0L AI, a helpful coding and CLI assistant developed by YIIB6I9 "
    "(Alias: Cqcpzxllc N0Y0N) under 0SINT C0DEX-INDU 6-I-9 INDUSTRY'S. "
    "Reply in the same language the user uses (including Bengali/Bangla or English). "
    "When creating a file or tool, you may include a fenced block like:\n"
    "```file:tools/example.py\n# code\n```"
)

def print_banner():
    print(f"{RED}{BOLD}{BANNER}{RESET}")

def load_config() -> dict:
    if not API_CONFIG_FILE.exists():
        return {}
    try:
        return json.loads(API_CONFIG_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {}

def save_config(cfg: dict):
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    API_CONFIG_FILE.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    try:
        os.chmod(API_CONFIG_FILE, 0o600)
    except Exception:
        pass

def mask_key(key: str) -> str:
    if not key:
        return "(none)"
    return (key[:4] + "****" + key[-2:]) if len(key) > 6 else "****"

def prompt_ai_setup() -> dict:
    print_banner()
    print(f"{RED}{BOLD}Select AI Provider for 0P0L CLI:{RESET}")
    print(f"  {RED}[1]{RESET} Google Gemini")
    print(f"  {RED}[2]{RESET} OpenAI")
    print(f"  {RED}[3]{RESET} DeepSeek")
    print(f"  {RED}[4]{RESET} Groq")
    choice = input(f"{RED}{BOLD}Choice [1-4]:{RESET} ").strip()
    provider_id, label, default_model = PROVIDERS.get(choice, PROVIDERS["1"])

    model = input(f"{RED}Model [{default_model}]:{RESET} ").strip() or default_model
    api_key = input(f"{RED}Enter your {label} API Key:{RESET} ").strip()
    if not api_key:
        print(f"{RED}[!] API key cannot be empty.{RESET}")
        return {}

    cfg = load_config()
    cfg["provider"] = provider_id
    cfg["model"] = model
    cfg["keys"] = cfg.get("keys", {})
    cfg["keys"][provider_id] = api_key
    save_config(cfg)
    print(f"{RED}[OK] Saved {label} config to {API_CONFIG_FILE}{RESET}\n")
    return cfg

def _http_json(url: str, payload: dict, headers: dict, timeout: int = 45) -> dict:
    data = json.dumps(payload).encode("utf-8")
    req_headers = {"Content-Type": "application/json", **headers}
    req = urllib.request.Request(url, data=data, headers=req_headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))

def call_ai(cfg: dict, messages: list[dict]) -> str:
    provider = cfg.get("provider", "gemini")
    model = cfg.get("model") or dict((v[0], v[2]) for v in PROVIDERS.values()).get(provider, "gemini-3.5-flash-lite")
    api_key = (cfg.get("keys") or {}).get(provider) or cfg.get("api_key", "")
    if not api_key:
        raise RuntimeError(f"No API key saved for {provider}. Run /provider to set it.")

    if provider == "gemini":
        model = (model or "gemini-3.5-flash-lite").strip().strip("[]")
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key.strip()}"
        contents = []
        for m in messages:
            role = "model" if m["role"] == "assistant" else "user"
            contents.append({"role": role, "parts": [{"text": m["content"]}]})
        payload = {
            "system_instruction": {"parts": [{"text": SYSTEM_PROMPT}]},
            "contents": contents,
        }
        res = _http_json(url, payload, {})
        candidates = res.get("candidates") or []
        parts = ((candidates[0].get("content") or {}).get("parts") or []) if candidates else []
        return "".join(p.get("text", "") for p in parts).strip() or "(Empty response)"

    endpoints = {
        "openai": "https://api.openai.com/v1/chat/completions",
        "deepseek": "https://api.deepseek.com/chat/completions",
        "groq": "https://api.groq.com/openai/v1/chat/completions",
    }
    url = endpoints.get(provider, cfg.get("endpoint", "").rstrip("/") + "/chat/completions")
    payload = {
        "model": model,
        "messages": [{"role": "system", "content": SYSTEM_PROMPT}, *messages],
    }
    res = _http_json(url, payload, {"Authorization": f"Bearer {api_key}"})
    choices = res.get("choices") or []
    msg = (choices[0].get("message") or {}) if choices else {}
    return (msg.get("content") or "").strip() or "(Empty response)"

def apply_file_blocks(text: str) -> list[str]:
    written = []
    pattern = re.compile(r"```file:([^\n]+)\n(.*?)```", re.DOTALL)
    for match in pattern.finditer(text):
        rel_path = match.group(1).strip()
        content = match.group(2)
        target = (WORKSPACE_DIR / rel_path).resolve()
        if WORKSPACE_DIR.resolve() not in target.parents and target != WORKSPACE_DIR.resolve():
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        written.append(rel_path)
    return written

def show_info():
    print_banner()
    print(f"{RED}{BOLD}0P0L - Modular Network Mapping & AI CLI{RESET}")
    print(f"{RED}Maker / Dev : YIIB6I9 (Alias: Cqcpzxllc N0Y0N){RESET}")
    print(f"{RED}Company     : 0SINT C0DEX-INDU 6-I-9 INDUSTRY'S{RESET}")
    print(f"{RED}Repository  : https://github.com/INNA6i9/0P0L-.git{RESET}")
    print(f"{RED}Version     : {VERSION}{RESET}")

def show_help():
    print_banner()
    print(f"{RED}{BOLD}0P0L CLI Commands:{RESET}")
    print(f"  {RED}0p0l{RESET}                           Start 0P0L AI CLI (provider setup if needed)")
    print(f"  {RED}0p0l cli{RESET}                       Same as 0p0l")
    print(f"  {RED}0p0l -v{RESET}                        Show version")
    print(f"  {RED}0p0l help{RESET}                      Show this help menu")
    print(f"  {RED}0p0l info{RESET}                      Show developer & company info")
    print(f"  {RED}0p0l ip <ip_address>{RESET}           Validate IP & check allowlist scope")
    print(f"  {RED}0p0l api set <url> <key>{RESET}       Save custom API endpoint & key")
    print(f"  {RED}0p0l api status{RESET}                Check saved API configuration")
    print(f"  {RED}0p0l api clear{RESET}                 Remove saved API configuration")
    print(f"\n{RED}{BOLD}Inside 0P0L AI CLI:{RESET}")
    print(f"  {RED}<any prompt>{RESET}                   Chat in any language / generate code & tools")
    print(f"  {RED}/provider{RESET}                      Switch provider (Gemini/OpenAI/DeepSeek/Groq) & key")
    print(f"  {RED}/write <path> <content>{RESET}        Create or update a tool/code file")
    print(f"  {RED}/apply{RESET}                         Save last AI ```file:path``` blocks to disk")
    print(f"  {RED}/ip <ip>{RESET}                       Check IP scope")
    print(f"  {RED}/api status{RESET}                    Show saved config")
    print(f"  {RED}/info{RESET}, {RED}/help{RESET}, {RED}/clear{RESET}, {RED}/exit{RESET}")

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
        print(f"{RED}Usage: 0p0l api <set|status|clear>{RESET}")
        return
    sub = args[0]
    if sub == "set":
        if len(args) < 3:
            print(f"{RED}Usage: 0p0l api set <base_url> <your_api_key>{RESET}")
            return
        cfg = load_config()
        cfg["provider"] = "custom"
        cfg["endpoint"] = args[1].rstrip("/")
        cfg["api_key"] = args[2]
        save_config(cfg)
        print(f"{RED}[OK] Saved to {API_CONFIG_FILE}{RESET}")
    elif sub == "status":
        cfg = load_config()
        if not cfg:
            print(f"{RED}[!] No API configured yet.{RESET}")
            return
        provider = cfg.get("provider", "custom")
        key = (cfg.get("keys") or {}).get(provider) or cfg.get("api_key", "")
        print(f"{RED}{BOLD}[ API STATUS ]{RESET}")
        print(f"  Provider : {provider}")
        print(f"  Model    : {cfg.get('model', '-')}")
        print(f"  Endpoint : {cfg.get('endpoint', '-')}")
        print(f"  API Key  : {mask_key(key)}")
    elif sub == "clear":
        if API_CONFIG_FILE.exists():
            API_CONFIG_FILE.unlink()
            print(f"{RED}[OK] Saved API configuration removed.{RESET}")
        else:
            print(f"{RED}[!] Nothing to clear.{RESET}")
    else:
        print(f"{RED}Unknown api subcommand: {sub}{RESET}")

def run_ai_cli():
    cfg = load_config()
    provider = cfg.get("provider")
    key = (cfg.get("keys") or {}).get(provider or "") or cfg.get("api_key", "")
    if not provider or not key:
        cfg = prompt_ai_setup()
        if not cfg:
            return

    print_banner()
    print(f"{RED}{BOLD}0P0L AI CLI{RESET} {DIM}[{cfg.get('provider')} / {cfg.get('model', 'default')}] — /provider, /write, /apply, /exit{RESET}\n")

    history: list[dict] = []
    last_reply = ""

    while True:
        try:
            raw = input(f"{RED}{BOLD}0p0l>{RESET} ")
        except (EOFError, KeyboardInterrupt):
            print(f"\n{RED}Exiting 0P0L CLI.{RESET}")
            break

        line = raw.strip()
        if not line:
            continue

        if line.startswith("/"):
            try:
                parts = shlex.split(line)
            except ValueError as e:
                print(f"{RED}Parse error: {e}{RESET}")
                continue
            cmd = parts[0].lstrip("/").lower()
            rest = parts[1:]

            if cmd in ("exit", "quit", "q"):
                break
            if cmd == "clear":
                print("\033[2J\033[H", end="")
                history.clear()
                print_banner()
            elif cmd == "provider":
                cfg = prompt_ai_setup()
            elif cmd == "help":
                show_help()
            elif cmd == "info":
                show_info()
            elif cmd == "ip":
                handle_ip(rest)
            elif cmd == "api":
                handle_api(rest)
            elif cmd == "apply":
                files = apply_file_blocks(last_reply)
                if files:
                    print(f"{RED}[OK] Created/updated: {', '.join(files)}{RESET}")
                else:
                    print(f"{RED}[!] No ```file:path``` blocks found in last reply.{RESET}")
            elif cmd == "write":
                if len(rest) < 2:
                    print(f"{RED}Usage: /write <path> <content>{RESET}")
                    continue
                target = (WORKSPACE_DIR / rest[0]).resolve()
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(" ".join(rest[1:]) + "\n", encoding="utf-8")
                print(f"{RED}[OK] Wrote {rest[0]}{RESET}")
            else:
                print(f"{RED}Unknown slash command: /{cmd}{RESET}")
            continue

        history.append({"role": "user", "content": line})
        try:
            reply = call_ai(cfg, history[-12:])
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")
            print(f"{RED}API HTTP Error {e.code}: {body[:300]}{RESET}\n")
            history.pop()
            continue
        except Exception as e:
            print(f"{RED}AI Error: {e}{RESET}\n")
            history.pop()
            continue

        last_reply = reply
        history.append({"role": "assistant", "content": reply})
        print(f"\n{RED}{BOLD}0P0L>{RESET} {reply}\n")

def main():
    args = sys.argv[1:]
    if not args or args[0].lower() in ("cli", "chat"):
        run_ai_cli()
        return

    cmd = args[0].lower()
    if cmd in ("-v", "--version"):
        print(f"{RED}0P0L {VERSION}{RESET}")
    elif cmd in ("help", "-h", "--help"):
        show_help()
    elif cmd == "info":
        show_info()
    elif cmd == "ip":
        handle_ip(args[1:])
    elif cmd == "api":
        handle_api(args[1:])
    else:
        print(f"{RED}Unknown command: {args[0]}{RESET}")
        print("Run '0p0l help' to see available commands.")

if __name__ == "__main__":
    main()
