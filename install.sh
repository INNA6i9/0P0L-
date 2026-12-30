#!/usr/bin/env bash
set -e
mkdir -p "$HOME/.local/bin"
cat <<'BIN' > "$HOME/.local/bin/0p0l"
#!/usr/bin/env bash
python3 "$(dirname "$(readlink -f "$0")")/../../0P0L-/0P0L-/src/cli.py" "$@"
BIN
chmod +x "$HOME/.local/bin/0p0l"
echo "Installed 0p0l to ~/.local/bin/0p0l"
