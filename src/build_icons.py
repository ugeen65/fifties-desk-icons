#!/usr/bin/env python3
"""Costruisce il tema di icone realistico "Atomic-Fifties".
Uso: python3 build_icons.py <cartella_di_output> [--brown]"""
import os, sys, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import names as N
import draw_apps as A
import draw_more as M
from lib import Icon

P = functools.partial
F = M.folder

APP_DRAW = {
    "g_browser": A.globe, "g_terminal": M.crt_computer, "g_files": A.cabinet, "g_text_editor": A.typewriter,
    "g_settings": A.gears, "g_store": A.cardboard_box, "g_update": P(A.googie_star, arrow=True), "g_mail": A.envelope,
    "g_music": A.jukebox, "g_video": A.film_reel, "g_image_viewer": A.photos, "g_calculator": A.calculator_full,
    "g_sysmon": A.oscilloscope, "g_camera": M.press_camera, "g_reader": A.book, "g_calendar": A.calendar,
    "g_phone": A.rotary_phone, "g_tower": A.radio_tower, "g_palette": A.palette, "g_font": A.type_block,
    "g_clock": A.starburst_clock, "g_tv": A.television, "g_rocket": A.rocket, "g_welcome": A.googie_star,
    "g_suitcase": A.suitcase, "g_key": A.skeleton_key, "g_notes": A.notepad, "g_box": A.cardboard_box,
    "g_users": A.cameos, "g_help": A.life_ring, "g_scanner": A.flatbed, "g_disks": A.hard_drive,
    "g_webapps": A.globe, "g_backup": A.hourglass, "g_logs": A.ledger, "g_display": M.crt_display,
    "g_theme": A.swatch_fan, "g_keyboard_app": M.keyboard, "g_sound": A.tube_radio, "g_printer_app": M.printer,
    "g_power": A.power_button, "g_menu": A.atom_menu, "g_charmap": A.type_block, "g_drivers": A.vacuum_tube,
    "office_writer": A.doc_writer, "office_calc": A.doc_calc, "office_impress": A.doc_impress, "office_start": A.doc_stack,
}
PLACE_DRAW = [
    (P(F), N.PLACES[0]), (P(F, open_=True), N.PLACES[1]),
    (P(F, emblem="home"), N.PLACES[2]), (P(F, emblem="desktop"), N.PLACES[3]),
    (P(F, emblem="documents"), N.PLACES[4]), (P(F, emblem="download"), N.PLACES[5]),
    (P(F, emblem="music"), N.PLACES[6]), (P(F, emblem="pictures"), N.PLACES[7]),
    (P(F, emblem="videos"), N.PLACES[8]), (P(F, emblem="templates"), N.PLACES[9]),
    (P(F, emblem="public"), N.PLACES[10]), (P(F, emblem="remote"), N.PLACES[11]),
    (P(F, emblem="star"), N.PLACES[12]), (P(M.trash), N.PLACES[13]), (P(M.trash, full=True), N.PLACES[14]),
    (A.globe, N.PLACES[15]),
]
DEV_DRAW = [A.hard_drive, M.usb_stick, M.vinyl, M.vintage_pc, M.keyboard, M.mouse, M.printer,
            A.tube_radio, M.plain_camera, A.rotary_phone, M.network_plug, M.headphones]
MIME_DRAW = [M.m_text, M.m_pdf, M.m_image, M.m_audio, M.m_video, M.m_archive, M.m_exec, M.m_html,
             M.m_script, A.doc_writer, A.doc_calc, A.doc_impress, M.m_deb, M.m_font, M.m_unknown]

INDEX = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.theme")).read()


ORIG_THEME = {"home": "mustard", "desktop": "mustard", "remote": "navy", "star": "coral"}


def variant_places(brown):
    out = []
    for i, (fn, names) in enumerate(PLACE_DRAW):
        if isinstance(fn, functools.partial) and fn.func is F:
            em = fn.keywords.get("emblem")
            if brown:
                kw = {k: v for k, v in fn.keywords.items() if k in ("emblem", "open_")}
                fn = P(M.folder_kraft, **kw)
            else:
                fn = P(F, theme=ORIG_THEME.get(em, "teal"), **fn.keywords)
        out.append((fn, names))
    return out


def write(d, fn, names):
    ic = Icon(); fn(ic)
    main = names[0] + ".svg"
    with open(os.path.join(d, main), "w") as f:
        f.write(ic.svg())
    for alias in names[1:]:
        p = os.path.join(d, alias + ".svg")
        if os.path.lexists(p):
            os.remove(p)
        os.symlink(main, p)
    return len(names)


def build(out, brown=False):
    name = "Fifties-Desk-Icons" if brown else "Atomic-Fifties"
    base = lambda f: f  # nessuna base: oggetti su sfondo trasparente
    root = os.path.join(out, name)
    tot = 0
    for sec in ("apps", "places", "devices", "mimetypes"):
        os.makedirs(os.path.join(root, "scalable", sec), exist_ok=True)
    d = os.path.join(root, "scalable", "apps")
    for key, names in N.APPS:
        tot += write(d, base(APP_DRAW[key]), names)
    for fn, names in variant_places(brown):
        tot += write(os.path.join(root, "scalable", "places"), fn, names)
    for fn, names in zip(DEV_DRAW, N.DEVICES):
        tot += write(os.path.join(root, "scalable", "devices"), base(fn), names)
    for fn, names in zip(MIME_DRAW, N.MIMES):
        tot += write(os.path.join(root, "scalable", "mimetypes"), fn, names)
    with open(os.path.join(root, "index.theme"), "w") as f:
        idx = INDEX
        if brown:
            idx = idx.replace("Name=Atomic-Fifties", "Name=Fifties Desk Icons").replace(
                "e vetro", "e vetro, con cartelle sospese in cartoncino kraft")
        f.write(idx)
    print("nomi totali:", tot)


if __name__ == "__main__":
    build(sys.argv[1], brown="--brown" in sys.argv[2:])
