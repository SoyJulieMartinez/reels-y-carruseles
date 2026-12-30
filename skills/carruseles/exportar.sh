#!/usr/bin/env bash
# Pasa cada placa de un carrusel a PNG con el Chrome o Edge de la computadora. Uso: bash exportar.sh carrusel.html
set -u
f="${1:?Falta el archivo del carrusel}"; [ -f "$f" ] || { echo "No encuentro $f"; exit 1; }
dir="$(cd "$(dirname "$f")" && pwd)"; f="$dir/$(basename "$f")"; nav=""
for n in "/c/Program Files/Google/Chrome/Application/chrome.exe" "/c/Program Files (x86)/Google/Chrome/Application/chrome.exe" "${LOCALAPPDATA:-/x}/Google/Chrome/Application/chrome.exe" "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" "/c/Program Files/Microsoft/Edge/Application/msedge.exe" "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge" "$HOME/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" "$(command -v google-chrome || command -v chromium || true)"; do [ -n "$n" ] && [ -f "$n" ] && nav="$n" && break; done
[ -n "$nav" ] || { echo "Falta Google Chrome o Microsoft Edge."; exit 1; }
ruta(){ if command -v cygpath >/dev/null; then cygpath -m "$1"; else printf %s "$1"; fi; }
url="file:///$(ruta "$f" | sed 's|^/||; s/%/%25/g; s/ /%20/g; s/#/%23/g')"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp" 2>/dev/null' EXIT
corre(){ "$nav" --headless=new --disable-gpu --hide-scrollbars --no-first-run --force-device-scale-factor=1 --allow-file-access-from-files --user-data-dir="$(ruta "$tmp/p")" --window-size=1080,1350 --virtual-time-budget=8000 "$@" 2>/dev/null; }
rev="$(corre --dump-dom "$url#revisar")"; n="$(printf %s "$rev" | sed -n 's/.*PLACAS=\([0-9]*\).*/\1/p' | head -1)"
[ -n "$n" ] || { echo "No pude leer las placas. Revisá que el archivo conserve el script de base.html."; exit 1; }
mkdir -p "$dir/placas"; mal=0
for i in $(seq 1 "$n"); do o="$dir/placas/placa-$(printf %02d "$i").png"; rm -f "$o"; corre --screenshot="$(ruta "$o")" "$url#$i" >/dev/null; [ -s "$o" ] || { echo "No salió la placa $i"; mal=1; }; done
printf '%s\n' "$rev" | grep '^AVISO' ; echo "$n placas en $dir/placas"; exit $mal
