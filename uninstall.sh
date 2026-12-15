#!/usr/bin/env bash
# Rimuove il tema di icone "Fifties Desk Icons" e torna a Mint-Y se era quello attivo.
# Toglie anche le installazioni di prova precedenti (Atomic-Fifties-Brown e i vecchi wallpaper).
set -euo pipefail
THEME="Fifties-Desk-Icons"
ICON_DIR="$HOME/.local/share/icons"
rm -rf "${ICON_DIR:?}/$THEME" "${ICON_DIR:?}/Atomic-Fifties-Brown"
WALL_DIR="$HOME/.local/share/backgrounds/atomic-fifties"
if [[ -d "$WALL_DIR" ]]; then
  rm -rf "$WALL_DIR"
  LST="$HOME/.cinnamon/backgrounds/user-folders.lst"
  [[ -f "$LST" ]] && sed -i "\|^$WALL_DIR\$|d" "$LST"
fi
if command -v gsettings >/dev/null; then
  cur="$(gsettings get org.cinnamon.desktop.interface icon-theme 2>/dev/null || true)"
  if [[ "$cur" == "'$THEME'" || "$cur" == "'Atomic-Fifties-Brown'" ]]; then
    gsettings set org.cinnamon.desktop.interface icon-theme 'Mint-Y' || true
  fi
fi
echo "Tema Fifties Desk Icons rimosso."
