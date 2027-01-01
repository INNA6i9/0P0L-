






<div align="center">

# 🐬 0P0L AI CLI

### Multi-Provider Interactive AI Terminal • Modular Diagnostics • Authorized Network Intelligence

![Status](https://img.shields.io/badge/0P0L-ONLINE-00ff88?style=for-the-badge&logo=gnubash&logoColor=000000) ![Providers](https://img.shields.io/badge/AI-Gemini%20%7C%20OpenAI%20%7C%20DeepSeek%20%7C%20Groq-00d4ff?style=for-the-badge) ![Scope](https://img.shields.io/badge/IP%20Engine-Allowlist%20Scoped-ff1e42?style=for-the-badge) ![Runtime](https://img.shields.io/badge/Runtime-Termux%20%7C%20Linux-8a2be2?style=for-the-badge) ![Security](https://img.shields.io/badge/Mode-Authorized%20Defense-ffb703?style=for-the-badge)
```

  ██████╗ ██████╗  ██████╗ ██╗
 ██╔═══██╗██╔══██╗██╔═████╗██║
 ██║   ██║██████╔╝██║██ ██║██║
 ██║   ██║██╔═══╝ ████╔╝██║██║
 ╚██████╔╝██║     ╚██████╔╝███████╗
  ╚═════╝ ╚═╝      ╚═════╝ ╚══════╝
  [0P0L AI CLI // 0SINT C0DEX-INDU [6-I-9] INDUSTRY'S] — /provider /write /apply /ip /exit
```
  <p align="center">
      <img src="https://media4.giphy.com/media/OLPQ6z2hlHmwFc4Hso/giphy.gif" width="230" />
          <img src="https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExZWI5OGp5ZmRhN3A1cGJuNWI1emc0OXJkN2VjMDE0bDI1czVjcWN2eSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/6OrCT1jVbonHG/giphy.gif" width="370" />
          </p>

          ---


</div>

---

## \[+\] Installation

### Install dependencies (git, python, nmap)

* **For Termux (Android)**

  ```bash
  pkg update -y && pkg install -y git python root-repo nmap
  ```
* **For Debian / Ubuntu / Kali Linux**

  ```bash
  sudo apt update && sudo apt install -y git python3 python3-pip nmap
  ```
* **For Arch / Manjaro**

  ```bash
  sudo pacman -Syu --noconfirm git python python-pip nmap
  ```
* **For Fedora / RHEL**

  ```bash
  sudo dnf install -y git python3 python3-pip nmap
  ```

### Clone this repository

```bash
git clone https://github.com/INNA6I9/0P0L-.git
```

### Enter the directory

```bash
cd 0P0L-
```

### Install 0P0L

```bash
chmod +x install.sh run.sh && ./install.sh && export PATH="$HOME/.local/bin:$PATH"
```

### Run the CLI

```bash
0p0l cli
```

### Configure Allowlist (Authorized Targets)

```bash
cat <<'YAML' > config/allowlist.yaml
targets:
  - 127.0.0.1
  - 192.168.1.0/24
YAML
```

### Run Authorized Diagnostics (Inside `0p0l` CLI)

```text
/provider
/ip 127.0.0.1 --json
/ip 127.0.0.1 --nmap
/exit
```

---

## Support Matrix

| Platform | Support Level |
| :--- | :--- |
| **Termux (Android)** | Supported |
| **Linux** | Supported |
| **macOS** | Experimental |
| **Windows** | Use WSL2 / Termux |

---

## Architecture & Functions

* `src/cli.py` — Interactive CLI & slash-command router (`/provider`, `/write`, `/apply`, `/ip`, `/exit`)
* `src/net_diag.py` — Modular network diagnostic engine
  * `validate_target()` — Validates IP, CIDR, or host against allowlist
  * `tcp_connect_check()` — Bounded TCP socket check
  * `run_nmap_authorized()` — Executes system `nmap` for approved targets
* `config/allowlist.yaml` — Authorized target scope rules
* `~/.config/0p0l/api.json` — Provider & API key storage

---

## Developer Identity

* **Organization:** 0SINT C0DEX-INDU 6-I-9 INDUSTRY'S
* **Founder:** YIIB6I9
* **Collaborator:** INNA6I9
* **Academic Lineage:** VAVID • Cqcpzxllc University

---

## Donation & Support

Support ongoing research, lab infrastructure, security tooling maintenance, and open defensive engineering.

| Network | Wallet Address |
| :--- | :--- |
| **TRON / TRX** | `TQp8jhRSqH7i7QE9YgmgTSPLZUESAZymfi` |
| **TON Keeper** | `UQCwqUy3uJ8ZaUsOqwMjhupuj7SVJ5-5bH9RwJDsfh-bw8P9` |
| **TRX Vault** | `TT1RtzQtRGBiZxZ8P9DgorJgHJxoWJkdxA` |
