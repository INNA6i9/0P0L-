# 0P0L

Modular network mapping CLI layout (standalone from N0wMI 0SINT).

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
~~~

~~~bash
cd 0P0L-
chmod +x install.sh run.sh
./install.sh
~~~

## Commands

~~~bash
0p0l -v
~~~

~~~bash
0p0l help
~~~

~~~bash
0p0l info
~~~

~~~bash
python3 src/cli.py
~~~

## Options

~~~text
usage: 0p0l [-v] [help] [info]

options:
  -v, --version   Show version
  help, -h        Show help message
  info            Show developer & repository info
~~~

## Developer

* Maintainer: INNA6i9
* Repository: INNA6i9/0P0L-
