import sys

VERSION = "0.1.0-skeleton"

GREEN = "\033[92m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"

BANNER = r"""
  ██████╗ ██████╗  ██████╗ ██╗     
 ██╔═████╗██╔══██╗██╔═████╗██║     
 ██║██╔██║██████╔╝██║██╔██║██║     
 ████╔╝██║██╔═══╝ ████╔╝██║██║     
 ╚██████╔╝██║     ╚██████╔╝███████╗
  ╚═════╝ ╚═╝      ╚═════╝ ╚══════╝
"""

def show_info():
    print(f"{GREEN}{BOLD}{BANNER}{RESET}")
    print(f"{CYAN}0P0L - Modular Network Mapping CLI Layout{RESET}")
    print("Developer : INNA6i9")
    print("Repository: https://github.com/INNA6i9/0P0L-.git")
    print("Version   : " + VERSION)

def show_help():
    print(f"{GREEN}{BOLD}{BANNER}{RESET}")
    print(f"{CYAN}Usage:{RESET}")
    print("  0p0l              Show banner & menu")
    print("  0p0l -v           Show version")
    print("  0p0l help         Show this help message")
    print("  0p0l info         Show developer & project info")
    print("  python3 src/cli.py")

def show_menu():
    print(f"{GREEN}{BOLD}{BANNER}{RESET}")
    print("[1] Developer & Tool Info")
    print("[2] Help Commands")
    print("[0] Exit")
    choice = input("Select [0-2]: ").strip()
    if choice == "1":
        show_info()
    elif choice == "2":
        show_help()

def main():
    args = sys.argv[1:]
    if not args:
        show_menu()
        return

    cmd = args[0]
    if cmd in ("-v", "--version"):
        print(f"{GREEN}0P0L {VERSION}{RESET}")
    elif cmd in ("help", "-h", "--help"):
        show_help()
    elif cmd == "info":
        show_info()
    else:
        print(f"Unknown command: {cmd}")
        show_help()

if __name__ == "__main__":
    main()
