# 0P0L

Modular network mapping & multi-provider AI CLI (standalone from N0wMI 0SINT).

## Installation

### Termux (Android)
~~~bash
pkg update && pkg install -y git python
~~~

### Kali / Debian / Ubuntu
~~~bash
sudo apt update && sudo apt install -y git python3
~~~

### Arch / Manjaro
~~~bash
sudo pacman -S --noconfirm git python
~~~

### Fedora / RHEL
~~~bash
sudo dnf install -y git python3
~~~

## Clone & Setup

~~~bash
git clone [https://github.com/INNA6i9/0P0L-.git](https://github.com/INNA6i9/0P0L-.git)
cd 0P0L-
chmod +x install.sh run.sh
./install.sh
export PATH="$HOME/.local/bin:$PATH"
~~~

## Run 0P0L AI CLI

Start interactive AI CLI (first run asks for **Google Gemini**, **OpenAI**, **DeepSeek**, or **Groq** API key):
~~~bash
0p0l
~~~
or:
~~~bash
0p0l cli
~~~

### Utility Commands
~~~bash
0p0l -v
0p0l help
0p0l info
0p0l ip 127.0.0.1
0p0l api status
0p0l api clear
python3 src/cli.py
~~~

### Inside CLI Session
* Type any prompt in any language to chat, generate code, or build tools.
* `/provider` — switch provider (Gemini / OpenAI / DeepSeek / Groq) or API key.
* `/write <path> <content>` — create a tool/code file.
* `/apply` — write `file:path` code blocks from the last AI reply.
* `/ip <ip>` — validate IP & allowlist scope.
* `/clear` — clear screen & chat history.
* `/exit` — quit CLI.

## Developer

* **Maker / Dev:** YIIB6I9 (Alias: Cqcpzxllc N0Y0N)
* **Company:** 0SINT C0DEX-INDU 6-I-9 INDUSTRY'S
* **Repository:** `[https://github.com/INNA6i9/0P0L-.git](https://github.com/INNA6i9/0P0L-.git)`
