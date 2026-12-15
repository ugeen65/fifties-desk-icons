# Fifties Desk Icons

A realistic icon theme for the Cinnamon desktop (LMDE / Linux Mint), inspired by the 1950s.
Every icon is an object of the era, drawn with chrome, Bakelite, wood, glass and paper,
soft shadows and glossy highlights. Folders are kraft-cardboard hanging file folders.

![Fifties Desk Icons on a Cinnamon desktop](screenshots/desktop.jpg)

## Installation
```
git clone https://github.com/ugeen65/fifties-desk-icons.git
cd fifties-desk-icons
./install.sh      # installs the theme for the current user and activates it
```
No root access is needed: the theme is copied to `~/.local/share/icons`.
To activate it manually: System Settings > Themes > Icons > **Fifties Desk Icons**.
To remove it: `./uninstall.sh`.

Manual install: copy the `Fifties-Desk-Icons` folder to `~/.local/share/icons/`
(or `/usr/share/icons/` for all users).

## What's inside
- 91 scalable SVG icons covering 503 icon names: the main LMDE / Cinnamon applications,
  folders, trash, devices and file types.
- Missing icons (for example the symbolic panel icons) are inherited from **Mint-Y**,
  then Adwaita and hicolor.

Some of the objects: web browser → desk globe · terminal → cream CRT monitor ·
file manager → filing cabinet · text editor → typewriter · settings → chrome gears ·
music → jukebox · video → film reel · images → deckle-edged photos · mail → airmail envelope ·
calculator → sage-green full-keyboard mechanical calculator · computer → beige vintage PC ·
system monitor → oscilloscope · chat → rotary phone · Hypnotix → wooden TV set ·
Warpinator → rocket · Timeshift → starburst clock · backup → hourglass ·
drivers → vacuum tube · sound → tube radio · archives → suitcase · passwords → skeleton key.

All icons: [screenshots/icons.png](screenshots/icons.png)

## Building from source
The `src/` folder contains the Python scripts that generate every icon as SVG.
They need `fonttools` (`pip install fonttools`) and `rsvg-convert` (Debian package `librsvg2-bin`).
To rebuild the theme: `python3 src/build_icons.py build --brown` (creates `build/Fifties-Desk-Icons`).

## Repository layout
- `Fifties-Desk-Icons/` the ready-to-use icon theme
- `src/` icon generators (`lib.py` materials, `draw_apps.py` and `draw_more.py` drawings, `build_icons.py` name mapping)
- `screenshots/` previews
- `install.sh`, `uninstall.sh` per-user install scripts

## License
Copyright (C) 2026 ugeen65

This icon theme, including the generator scripts, is released under the
GNU General Public License version 3 (GPL-3.0). See the `LICENSE` file for the full text.
