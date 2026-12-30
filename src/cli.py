import sys

VERSION = "0.1.0-skeleton"

def show_menu():
    print("=== 0P0L CLI ===")
    print("[1] Scope check")
    print("[2] Run profile")
    print("[3] Parse output")
    print("[0] Exit")

def main():
    if "-v" in sys.argv or "--version" in sys.argv:
        print(f"0P0L {VERSION}")
        return
    show_menu()

if __name__ == "__main__":
    main()
