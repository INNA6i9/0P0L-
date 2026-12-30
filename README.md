<div align="center">

# 🔴 0P0L AI CLI

### Multi-Provider Interactive AI Terminal • Modular Diagnostics • Authorized Network Intelligence

![Status](https://img.shields.io/badge/0P0L-ONLINE-ff1e42?style=for-the-badge)
![Providers](https://img.shields.io/badge/AI-Gemini%20%7C%20OpenAI%20%7C%20DeepSeek%20%7C%20Groq-00d4ff?style=for-the-badge)
![Scope](https://img.shields.io/badge/IP%20Engine-Allowlist%20Scoped-00e676?style=for-the-badge)
![Platform](https://img.shields.io/badge/Runtime-Termux%20%7C%20Linux-8a2be2?style=for-the-badge)

```text
   ██████╗ ██████╗  ██████╗ ██╗
  ██╔═══██╗██╔══██╗██╔═████╗██║
  ██║   ██║██████╔╝██║██ ██║██║
  ██║   ██║██╔═══╝ ████╔╝██║██║
  ╚██████╔╝██║     ╚██████╔╝███████╗
   ╚═════╝ ╚═╝      ╚═════╝ ╚══════╝
  0P0L AI CLI [gemini / gemini-3.5-flash-lite]

from src.net_diag import run_nmap_authorized, tcp_connect_check, validate_target

target = validate_target("127.0.0.1")
tcp_result = tcp_connect_check(target, [22, 53, 80, 443, 8080])
nmap_output = run_nmap_authorized(target, ["-Pn", "-T4", "--top-ports", "20"])


### ৩. রঙিন ডোনেশন বাটন, ওয়ালেট টেবিল ও GitHub Push
```bash
cat <<'EOF' >> README.md

## 💖 Support & Donation
[![TRON](https://img.shields.io/badge/TRON%20TRX-TQp8jhRSqH7i7QE9YgmgTSPLZUESAZymfi-ff0055?style=for-the-badge)](#support--donation)
[![TON](https://img.shields.io/badge/TON%20KEEPER-UQCwqUy3uJ8ZaUsOqwMjhupuj7SVJ5--5bH9RwJDsfh--bw8P9-0098ea?style=for-the-badge)](#support--donation)
[![TRX](https://img.shields.io/badge/TRX%20VAULT-TT1RtzQtRGBiZxZ8P9DgorJgHJxoWJkdxA-ff7b00?style=for-the-badge)](#support--donation)

| Network | Address |
| :--- | :--- |
| TRON / TRX | `TQp8jhRSqH7i7QE9YgmgTSPLZUESAZymfi` |
| TON Keeper | `UQCwqUy3uJ8ZaUsOqwMjhupuj7SVJ5-5bH9RwJDsfh-bw8P9` |
| TRX Vault | `TT1RtzQtRGBiZxZ8P9DgorJgHJxoWJkdxA` |
