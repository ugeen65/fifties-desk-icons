#!/usr/bin/env bash
# Installa il tema di icone "Fifties Desk Icons" per Cinnamon (LMDE / Linux Mint).
# Viene installato solo per il tuo utente: non serve sudo.
set -euo pipefail
THEME="Fifties-Desk-Icons"
HERE="$(cd "$(dirname "$0")" && pwd)"
ICON_DIR="$HOME/.local/share/icons"

echo "» Copio le icone in $ICON_DIR/$THEME"
mkdir -p "$ICON_DIR"
rm -rf "${ICON_DIR:?}/$THEME"
cp -a "$HERE/$THEME" "$ICON_DIR/"
command -v gtk-update-icon-cache >/dev/null && gtk-update-icon-cache -f -t "$ICON_DIR/$THEME" >/dev/null 2>&1 || true

if command -v gsettings >/dev/null; then
  echo "» Attivo il tema icone $THEME"
  gsettings set org.cinnamon.desktop.interface icon-theme "$THEME" || true
fi
echo "Fatto! Puoi cambiare tema in Impostazioni di sistema > Temi > Icone."
