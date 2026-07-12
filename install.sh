#!/usr/bin/env bash
# install.sh — install ortha-tools (texta, styla, folda, reada, numba)
set -euo pipefail

TOOLS=(texta styla folda reada numba)
PREFIX="${ORTHA_PREFIX:-$HOME/.local}"
BIN_DIR="$PREFIX/bin"

# Resolve source bin/ (repo layout or same-dir as this script)
_here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
if [[ -d "$_here/bin" ]]; then
  SRC="$_here/bin"
elif [[ -x "$_here/texta" ]]; then
  SRC="$_here"
else
  printf 'ERROR: cannot find tools. Run from a cloned ortha-tools repo.\n' >&2
  printf '  git clone https://github.com/seph-ortha/ortha-tools.git\n' >&2
  printf '  cd ortha-tools && ./install.sh\n' >&2
  exit 1
fi

mkdir -p "$BIN_DIR"

printf 'Installing ortha-tools → %s\n' "$BIN_DIR"
for t in "${TOOLS[@]}"; do
  if [[ ! -f "$SRC/$t" ]]; then
    printf '  skip %s (missing)\n' "$t" >&2
    continue
  fi
  install -m 755 "$SRC/$t" "$BIN_DIR/$t"
  printf '  ✓ %s\n' "$t"
done

# PATH hint
case ":${PATH}:" in
  *":$BIN_DIR:"*) path_ok=1 ;;
  *) path_ok=0 ;;
esac

echo
if [[ $path_ok -eq 1 ]]; then
  printf 'Done. %s is already on your PATH.\n' "$BIN_DIR"
else
  printf 'Done. Add this to your shell config (~/.zshrc or ~/.bashrc):\n\n'
  printf '  export PATH="%s:\$PATH"\n\n' "$BIN_DIR"
  printf 'Then run:  source ~/.zshrc\n'
fi

echo
printf 'Try:  texta -v && styla -v && folda -v && reada -v && numba -v\n'
printf 'Help: texta -h | styla -h | folda -h | reada -h | numba -h\n'
