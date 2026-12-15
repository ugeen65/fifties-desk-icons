"""Cartelle, cestino, dispositivi e tipi di file in stile realistico."""
import math
from lib import *  # noqa
import draw_apps as A

# ------------------------------------------------------------ cartelle
FOLDER_THEMES = {
    "tan": ([(0, "#d6a874"), (1, "#8f5e32")], [(0, "#f8e2c2"), (0.5, "#e0b582"), (1, "#bb8652")], "#6e4320"),
    "teal": ([(0, "#7fcfc6"), (1, "#3f978e")], [(0, "#d4f5ef"), (0.5, "#97ddd3"), (1, "#5bb7ac")], "#2f7d75"),
    "mustard": ([(0, "#f2c766"), (1, "#b9821c")], [(0, "#fff0c4"), (0.5, "#f8d27a"), (1, "#dba53a")], "#8c5f10"),
    "coral": ([(0, "#f5a18c"), (1, "#b8513c")], [(0, "#ffe2d8"), (0.5, "#f9b4a2"), (1, "#e07e66")], "#9a3c28"),
    "navy": ([(0, "#8fb3d9"), (1, "#2f5582")], [(0, "#e2eefa"), (0.5, "#a9c8e8"), (1, "#6f9bc9")], "#2a4c74"),
}

EMBLEMS = {
    "home": '<path d="M128,120 L172,158 L160,158 L160,194 L138,194 L138,172 L118,172 L118,194 L96,194 L96,158 L84,158 Z"/>',
    "desktop": '<path fill-rule="evenodd" d="M86,126 L170,126 Q176,126 176,132 L176,176 Q176,182 170,182 L86,182 Q80,182 80,176 L80,132 Q80,126 86,126 Z M90,136 L90,172 L166,172 L166,136 Z M116,182 L140,182 L144,196 L112,196 Z"/>',
    "documents": '<path fill-rule="evenodd" d="M100,120 L144,120 L162,138 L162,196 L100,196 Z M110,144 L152,144 L152,150 L110,150 Z M110,158 L152,158 L152,164 L110,164 Z M110,172 L140,172 L140,178 L110,178 Z"/>',
    "download": '<path fill-rule="evenodd" d="M128,116 A42,42 0 1 1 127.9,116 Z M118,130 L118,158 L102,158 L128,186 L154,158 L138,158 L138,130 Z"/>',
    "music": '<path d="M112,182 m-14,0 a14,10 0 1,0 28,0 a14,10 0 1,0 -28,0 M160,170 m-14,0 a14,10 0 1,0 28,0 a14,10 0 1,0 -28,0 M120,182 L120,132 L168,120 L168,170 L160,170 L160,136 L128,144 L128,182 Z"/>',
    "pictures": '<path fill-rule="evenodd" d="M86,130 L106,130 L114,120 L142,120 L150,130 L170,130 Q178,130 178,138 L178,186 Q178,194 170,194 L86,194 Q78,194 78,186 L78,138 Q78,130 86,130 Z M128,138 A22,22 0 1 0 128.1,138 Z M128,148 A12,12 0 1 1 127.9,148 Z"/>',
    "videos": '<path fill-rule="evenodd" d="M80,124 L176,124 L176,196 L80,196 Z M86,130 L86,140 L96,140 L96,130 Z M86,180 L86,190 L96,190 L96,180 Z M160,130 L160,140 L170,140 L170,130 Z M160,180 L160,190 L170,190 L170,180 Z M116,140 L116,180 L146,160 Z"/>',
    "templates": '<path fill-rule="evenodd" d="M128,116 L172,160 L128,204 L84,160 Z M128,136 L108,160 L128,184 L148,160 Z"/>',
    "public": '<path d="M104,140 m-15,0 a15,15 0 1,0 30,0 a15,15 0 1,0 -30,0 M152,140 m-15,0 a15,15 0 1,0 30,0 a15,15 0 1,0 -30,0 M76,196 Q76,160 104,160 Q132,160 132,196 Z M124,196 Q124,160 152,160 Q180,160 180,196 Z"/>',
    "remote": '<path d="M128,150 L108,198 L118,198 L128,172 L138,198 L148,198 Z M128,140 m-10,0 a10,10 0 1,0 20,0 a10,10 0 1,0 -20,0"/><path d="M104,124 A34,34 0 0 0 104,156 M152,124 A34,34 0 0 1 152,156 M92,114 A50,50 0 0 0 92,166 M164,114 A50,50 0 0 1 164,166" fill="none" stroke-width="7" stroke-linecap="round"/>',
    "star": f'<polygon points="{star_pts(128, 162, 42, 18, 5)}"/>',
}


def folder(ic, theme="teal", emblem=None, open_=False):
    back_c, front_c, emb_c = FOLDER_THEMES[theme]
    ic.shadow(128, 226, 112, 10, 0.45)
    back = "M18,58 Q18,44 32,44 L94,44 Q104,44 110,52 L118,62 L224,62 Q238,62 238,76 L238,210 Q238,222 226,222 L30,222 Q18,222 18,210 Z"
    ic.soft(f'<path d="{back}" fill="FILL"/>', 4, 0, 4, 0.35)
    ic.add(f'<path d="{back}" fill="{ic.lg(back_c)}"/>')
    ic.add(f'<path d="M22,58 Q22,48 32,48 L94,48 Q102,48 106,54" fill="none" stroke="#fff" stroke-opacity="0.6" stroke-width="2"/>')
    # fogli dentro
    ic.add(f'<rect x="34" y="70" width="186" height="70" rx="3" fill="{ic.lg([(0, "#ffffff"), (1, "#e9e6dc")])}" transform="rotate(-1.5 128 100)"/>')
    ic.add(f'<rect x="30" y="76" width="194" height="70" rx="3" fill="{ic.lg([(0, "#fffdf6"), (1, "#e4dfd0")])}"/>')
    if open_:
        front = "M4,118 Q4,106 16,106 L240,106 Q252,106 250,118 L236,214 Q234,226 222,226 L34,226 Q22,226 20,214 Z"
    else:
        front = "M14,96 Q14,84 26,84 L230,84 Q242,84 242,96 L238,212 Q238,226 224,226 L32,226 Q18,226 18,212 Z"
    ic.soft(f'<path d="{front}" fill="FILL"/>', 3, 0, -2, 0.25)
    ic.add(f'<path d="{front}" fill="{ic.lg(front_c)}"/>')
    ic.add(f'<path d="{front}" fill="none" stroke="{emb_c}" stroke-opacity="0.45" stroke-width="1.2"/>')
    top = 106 if open_ else 84
    ic.add(f'<path d="M{20 if not open_ else 10},{top+3} L{236 if not open_ else 244},{top+3}" stroke="#fff" stroke-opacity="0.85" stroke-width="2.5" stroke-linecap="round"/>')
    if emblem:
        e = EMBLEMS[emblem]
        dy = 8 if open_ else 0
        ic.add(f'<g transform="translate(0,{dy+1.6})" fill="#fff" stroke="#fff" opacity="0.65">{e}</g>')
        ic.add(f'<g transform="translate(0,{dy})" fill="{emb_c}" stroke="{emb_c}" opacity="0.75">{e}</g>')


# ------------------------------------------------------------ cestino cromato
def trash(ic, full=False):
    ic.shadow(128, 228, 84, 11)
    top_rx, top_ry, top_y = 86, 22, 56
    bot_rx, bot_y = 64, 214
    body = f"M{128-top_rx},{top_y} L{128-bot_rx},{bot_y} A{bot_rx},14 0 0 0 {128+bot_rx},{bot_y} L{128+top_rx},{top_y} Z"
    ic.soft(f'<path d="{body}" fill="FILL"/>', 4, 2, 4, 0.35)
    ic.add(f'<path d="{body}" fill="{ic.lg([(0, "#6d757c"), (0.15, "#c8cdd1"), (0.35, "#ffffff"), (0.55, "#b9c0c5"), (0.8, "#7d868d"), (1, "#4c545a")], 0, 0, 1, 0)}"/>')
    # costolature
    for k in range(-7, 8):
        t = k / 8
        x1, x2 = 128 + t * top_rx * 0.95, 128 + t * bot_rx * 0.95
        ic.add(f'<line x1="{x1:.1f}" y1="{top_y+top_ry*math.sqrt(1-t*t)*0.9:.1f}" x2="{x2:.1f}" y2="{bot_y+12*math.sqrt(1-t*t):.1f}" stroke="#3c444a" stroke-opacity="0.35" stroke-width="2"/>')
        ic.add(f'<line x1="{x1+2.5:.1f}" y1="{top_y+top_ry*math.sqrt(1-t*t)*0.9:.1f}" x2="{x2+2:.1f}" y2="{bot_y+12*math.sqrt(1-t*t):.1f}" stroke="#fff" stroke-opacity="0.45" stroke-width="1.5"/>')
    ic.add(f'<ellipse cx="128" cy="{top_y}" rx="{top_rx}" ry="{top_ry}" fill="{ic.lg([(0, "#1e2326"), (1, "#5a6268")])}"/>')
    if full:
        clip = ic.clip(f'<path d="M20,0 L236,0 L236,{top_y} A{top_rx},{top_ry} 0 0 1 {128-top_rx},{top_y} Z"/>')
        papers = [(96, 40, 30, -10), (140, 30, 34, 15), (172, 46, 24, 40), (118, 52, 26, 0)]
        ic.add(f'<g clip-path="{clip}">')
        for (x, y, r, rot) in papers:
            pts = " ".join(f"{x + r*(0.8+0.25*math.sin(i*2.3))*math.cos(i*0.7):.1f},{y + r*(0.8+0.25*math.cos(i*1.7))*math.sin(i*0.7):.1f}" for i in range(9))
            ic.add(f'<polygon points="{pts}" fill="{ic.lg([(0, "#ffffff"), (0.6, "#e9e4d6"), (1, "#bdb6a2")], 0, 0, 1, 1)}" stroke="#a9a28e" stroke-width="1" transform="rotate({rot} {x} {y})"/>')
            ic.add(f'<path d="M{x-r*0.5},{y} L{x},{y-r*0.3} L{x+r*0.4},{y+r*0.2}" fill="none" stroke="#b8b09a" stroke-width="1.2"/>')
        ic.add('</g>')
    ic.add(f'<ellipse cx="128" cy="{top_y}" rx="{top_rx}" ry="{top_ry}" fill="none" stroke="{ic.lg(CHROME, 0, 0, 1, 1)}" stroke-width="7"/>')
    ic.add(f'<path d="M{128-top_rx+6},{top_y+6} A{top_rx},{top_ry} 0 0 0 {128+top_rx-6},{top_y+6}" fill="none" stroke="#fff" stroke-opacity="0.7" stroke-width="2"/>')
    ic.add(f'<ellipse cx="128" cy="{bot_y+8}" rx="{bot_rx+2}" ry="10" fill="none" stroke="{ic.lg(CHROME_V)}" stroke-width="4"/>')


# ------------------------------------------------------------ dispositivi
def keyboard(ic):
    ic.shadow(128, 206, 118, 12)
    body = "M30,92 L226,92 Q236,92 238,102 L250,176 Q252,190 238,190 L18,190 Q4,190 6,176 L18,102 Q20,92 30,92 Z"
    ic.soft(f'<path d="{body}" fill="FILL"/>', 4, 0, 5)
    ic.add(f'<path d="{body}" fill="{ic.lg(CREAM_B)}"/>')
    rows = [(104, 12, 30, 17), (124, 12, 26, 17.6), (144, 11, 24, 19.4), (164, 10, 22, 21)]
    for y, n, x0, step in rows:
        for k in range(n):
            x = x0 + (y - 104) * -0.15 + k * step
            w = step - 4
            ic.add(f'<rect x="{x:.1f}" y="{y+2}" width="{w:.1f}" height="15" rx="3" fill="#000" opacity="0.3"/>')
            ic.add(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="15" rx="3" fill="{ic.lg([(0, "#ffffff"), (1, "#d8ccb0")])}" stroke="#a89878" stroke-width="0.8"/>')
    ic.add(f'<rect x="70" y="184" width="116" height="0" fill="none"/>')
    ic.add(f'<rect x="210" y="166" width="18" height="15" rx="3" fill="{ic.lg(CORAL_E)}"/>')


def mouse(ic):
    ic.shadow(128, 232, 70, 12)
    ic.add(f'<path d="M128,46 Q128,20 156,16 Q184,12 196,0" fill="none" stroke="#333" stroke-width="5"/>')
    body = "M128,44 Q206,44 206,136 Q206,228 128,228 Q50,228 50,136 Q50,44 128,44 Z"
    ic.soft(f'<path d="{body}" fill="FILL"/>', 4, 0, 6)
    ic.add(f'<path d="{body}" fill="{ic.rg(CREAM_B, 0.4, 0.3, 0.8)}"/>')
    ic.add(f'<path d="M52,120 L204,120 M128,46 L128,120" stroke="#9a8a6a" stroke-width="2" fill="none"/>')
    ic.add(f'<rect x="120" y="70" width="16" height="32" rx="8" fill="{ic.lg(RED_B)}"/>')
    ic.gloss('<path d="M70,110 Q72,56 128,50 Q92,70 86,116 Z" fill="FILL"/>', 0.8)


def printer(ic):
    ic.shadow(128, 228, 112, 11)
    ic.add(f'<path d="M66,20 L190,20 L190,84 L66,84 Z" fill="{ic.lg(PAPER)}" stroke="#c9c2b0"/>')
    body = '<rect x="16" y="76" width="224" height="114" rx="16" fill="FILL"/>'
    ic.soft(body, 4, 0, 5)
    ic.add(body.replace("FILL", ic.lg(CREAM_B)))
    ic.gloss('<rect x="20" y="80" width="216" height="30" rx="12" fill="FILL"/>', 0.7)
    ic.add(f'<rect x="40" y="134" width="176" height="14" rx="7" fill="#2a2420"/>')
    ic.add(f'<path d="M58,140 L198,140 L206,228 L50,228 Z" fill="{ic.lg(PAPER)}" stroke="#c9c2b0"/>')
    for y in (170, 186, 202):
        ic.add(f'<rect x="72" y="{y}" width="{110 - (y-170)}" height="5" rx="2.5" fill="#555" opacity="0.5"/>')
    ic.add(f'<circle cx="214" cy="106" r="6" fill="{ic.rg([(0, "#eaffd0"), (0.5, "#6ad02a"), (1, "#1a5a00")], 0.4, 0.4, 0.6)}"/>')
    ic.knob(190, 106, 8, RED_B)


def usb_stick(ic):
    ic.shadow(128, 232, 50, 8)
    ic.add(f'<rect x="96" y="14" width="64" height="58" rx="4" fill="{ic.lg(CHROME, 0, 0, 1, 0)}"/>')
    ic.add('<rect x="108" y="30" width="14" height="12" fill="#333"/><rect x="134" y="30" width="14" height="12" fill="#333"/>')
    body = '<rect x="78" y="66" width="100" height="162" rx="22" fill="FILL"/>'
    ic.soft(body, 4, 0, 5)
    ic.add(body.replace("FILL", ic.lg(TEAL_E, 0, 0, 1, 0)))
    ic.add(f'<rect x="96" y="98" width="64" height="70" rx="6" fill="{ic.lg(PAPER)}"/>')
    ic.add(f'<polygon points="{star_pts(128, 134, 22, 9, 5)}" fill="{ic.lg(RED_B)}"/>')
    ic.gloss('<rect x="84" y="70" width="30" height="150" rx="14" fill="FILL"/>', 0.55, 0, 0, 1, 0)


def vinyl(ic):
    ic.shadow(128, 234, 96, 10)
    cx, cy = 128, 124
    ic.soft(f'<circle cx="{cx}" cy="{cy}" r="106" fill="FILL"/>', 4, 0, 6)
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="106" fill="{ic.rg([(0, "#3a3a3a"), (0.5, "#151515"), (1, "#050505")])}"/>')
    for r in range(48, 104, 4):
        ic.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-opacity="{0.05 + 0.04*(r%8==0)}"/>')
    for a0 in (-60, 120):
        a1 = a0 + 40
        p = lambda a, r: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
        (x0, y0), (x1, y1) = p(a0, 104), p(a1, 104)
        (x2, y2), (x3, y3) = p(a1, 46), p(a0, 46)
        ic.add(f'<path d="M{x0:.1f},{y0:.1f} A104,104 0 0 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A46,46 0 0 0 {x3:.1f},{y3:.1f} Z" fill="{ic.lg([(0, "#fff", 0), (0.5, "#fff", 0.28), (1, "#fff", 0)], 0, 0, 1, 1)}"/>')
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="42" fill="{ic.rg(RED_B, 0.4, 0.35, 0.8)}"/>')
    ic.add(f'<path d="M{cx-30},{cy-12} A32,32 0 0 1 {cx+30},{cy-12}" fill="none" stroke="#fff4ea" stroke-width="3"/>')
    ic.add(f'<rect x="{cx-22}" y="{cy+14}" width="44" height="4" rx="2" fill="#fff4ea"/>')
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#ddd"/>')


def network_plug(ic):
    ic.shadow(128, 228, 80, 10)
    ic.add(f'<path d="M128,170 Q128,220 196,232" fill="none" stroke="#000" stroke-opacity="0.3" stroke-width="16" transform="translate(2,3)"/>')
    ic.add(f'<path d="M128,170 Q128,220 196,232" fill="none" stroke="{ic.lg(TEAL_E, 0, 0, 1, 0)}" stroke-width="14" stroke-linecap="round"/>')
    ic.add(f'<rect x="78" y="22" width="100" height="44" rx="4" fill="{ic.lg(CHROME, 0, 0, 1, 0)}"/>')
    for k in range(6):
        ic.add(f'<rect x="{90+k*13}" y="26" width="7" height="14" fill="{ic.lg(BRASS)}"/>')
    body = "M68,60 L188,60 L180,168 Q178,180 166,180 L90,180 Q78,180 76,168 Z"
    ic.soft(f'<path d="{body}" fill="FILL"/>', 4, 0, 5)
    ic.add(f'<path d="{body}" fill="{ic.lg([(0, "#e6fbf4", 0.95), (0.5, "#a6e0cf", 0.9), (1, "#5e9f8d", 0.95)], 0, 0, 1, 0)}"/>')
    ic.gloss('<path d="M74,64 L110,64 L104,176 L84,176 Z" fill="FILL"/>', 0.6)


def headphones(ic):
    ic.shadow(128, 232, 104, 10)
    band = "M38,150 L38,120 Q38,26 128,26 Q218,26 218,120 L218,150"
    ic.add(f'<path d="{band}" fill="none" stroke="#000" stroke-opacity="0.3" stroke-width="20" transform="translate(0,4)"/>')
    ic.add(f'<path d="{band}" fill="none" stroke="{ic.lg([(0, "#8a5a34"), (1, "#3a200c")])}" stroke-width="18" stroke-linecap="round"/>')
    ic.add(f'<path d="{band}" fill="none" stroke="#e8b880" stroke-opacity="0.5" stroke-width="3" transform="translate(-2,-3)"/>')
    for x in (44, 212):
        ic.add(f'<rect x="{x-8}" y="120" width="16" height="40" rx="3" fill="{ic.lg(CHROME, 0, 0, 1, 0)}"/>')
        cup = f'<ellipse cx="{x}" cy="182" rx="38" ry="48" fill="FILL"/>'
        ic.soft(cup, 3, 0, 5)
        ic.add(cup.replace("FILL", ic.rg(BLACK_B, 0.4, 0.35, 0.8)))
        ic.add(f'<ellipse cx="{x}" cy="182" rx="26" ry="34" fill="{ic.rg(CORAL_E, 0.4, 0.35, 0.8)}"/>')
        ic.add(f'<ellipse cx="{x}" cy="182" rx="12" ry="16" fill="{ic.lg(CHROME, 0, 0, 1, 1)}"/>')


def crt_computer(ic):
    A.crt(ic, "terminal")


def crt_display(ic):
    A.crt(ic, "landscape")


def press_camera(ic):
    A.camera(ic, True)


def plain_camera(ic):
    A.camera(ic, False)


# ------------------------------------------------------------ documenti (mimetype)
def mime(ic, emblem=None, lines=True, label=None, label_c=RED_B, scale=0.52, ey=112):
    ic.shadow(128, 238, 80, 8, 0.35)
    A.page(ic, 44, 14, 168, 222, lines=lines, ear=36)
    if emblem:
        s = scale
        ic.add(f'<g transform="translate({128-128*s:.1f},{ey-128*s+20:.1f}) scale({s})">')
        emblem(ic)
        ic.add('</g>')
    if label:
        ic.add(f'<rect x="58" y="192" width="140" height="30" rx="5" fill="{ic.lg(label_c)}"/>')
        ic.add(f'<path d="{text_path(label, 20, 128, 214, FONT_SANS_B, spacing=1.5)}" fill="#fff"/>')


def m_text(ic):
    mime(ic)


def m_pdf(ic):
    mime(ic, A.book, label="PDF", scale=0.5, ey=96)


def m_image(ic):
    mime(ic, A.photos, lines=False, scale=0.62)


def m_audio(ic):
    mime(ic, vinyl, lines=False, scale=0.56)


def m_video(ic):
    mime(ic, A.film_reel, lines=False, scale=0.58)


def m_archive(ic):
    mime(ic, A.suitcase, lines=False, scale=0.6)


def m_exec(ic):
    mime(ic, A.gears, lines=False, scale=0.58)


def m_html(ic):
    mime(ic, A.globe, lines=False, scale=0.58)


def m_script(ic):
    mime(ic, crt_computer, lines=False, scale=0.56)


def m_deb(ic):
    mime(ic, A.cardboard_box, lines=False, scale=0.6)


def m_font(ic):
    mime(ic, A.type_block, lines=False, scale=0.6)


def m_unknown(ic):
    mime(ic, lines=False)
    ic.add(f'<path d="{text_path("?", 120, 128, 176)}" fill="#000" opacity="0.15" transform="translate(2,3)"/>')
    ic.add(f'<path d="{text_path("?", 120, 128, 176)}" fill="{ic.lg([(0, "#c9ced2"), (1, "#7d868d")])}"/>')


# ------------------------------------------------------------ base marrone chiaro per le icone
def on_base(fn):
    def draw(ic):
        tile = '<rect x="18" y="16" width="220" height="220" rx="46" fill="FILL"/>'
        ic.soft(tile, 5, 0, 6, 0.45)
        ic.add(tile.replace("FILL", ic.lg([(0, "#f3dcb8"), (0.5, "#dcb586"), (1, "#b88655")])))
        ic.add('<rect x="18" y="16" width="220" height="220" rx="46" fill="none" stroke="#8a5a30" stroke-opacity="0.55" stroke-width="1.5"/>')
        ic.add('<rect x="22" y="20" width="212" height="212" rx="42" fill="none" stroke="#fff" stroke-opacity="0.45" stroke-width="2"/>')
        ic.gloss('<path d="M24,64 Q24,22 66,22 L190,22 Q232,22 232,64 L232,92 Q128,70 24,92 Z" fill="FILL"/>', 0.45)
        ic.add('<g transform="translate(29,25) scale(0.775)">')
        fn(ic)
        ic.add('</g>')
    draw.__name__ = getattr(fn, "__name__", "draw")
    return draw


# ------------------------------------------------------------ cartella sospesa in cartoncino (variante Brown)
KRAFT_BACK = [(0, "#d8b98a"), (0.6, "#c2a06c"), (1, "#a58250")]
KRAFT_FRONT = [(0, "#f0dcb4"), (0.45, "#e0c494"), (1, "#c4a06a")]
INK = "#5a3a1e"


def _grain(ic, shape, op=0.35, seed=3):
    i = ic._id("gr")
    ic.defs.append(
        f'<filter id="{i}" x="0" y="0" width="100%" height="100%">'
        f'<feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="{seed}"/>'
        '<feColorMatrix values="0 0 0 0 0.35  0 0 0 0 0.22  0 0 0 0 0.1  0 0 0 1.6 -0.55"/></filter>')
    clip = ic.clip(shape.replace("FILL", "#000"))
    ic.add(f'<g clip-path="{clip}" opacity="{op}"><rect x="0" y="0" width="256" height="256" filter="url(#{i})"/></g>')
    # fibre più lunghe
    j = ic._id("gr")
    ic.defs.append(
        f'<filter id="{j}" x="0" y="0" width="100%" height="100%">'
        f'<feTurbulence type="fractalNoise" baseFrequency="0.12 0.9" numOctaves="1" seed="{seed+7}"/>'
        '<feColorMatrix values="0 0 0 0 1  0 0 0 0 0.97  0 0 0 0 0.9  0 0 0 1.4 -0.6"/></filter>')
    ic.add(f'<g clip-path="{clip}" opacity="0.16"><rect x="0" y="0" width="256" height="256" filter="url(#{j})"/></g>')


def _rod(ic, x1, y1, x2, y2):
    k = (y2 - y1) / (x2 - x1)
    ic.add(f'<line x1="{x1}" y1="{y1+2}" x2="{x2}" y2="{y2+2}" stroke="#000" stroke-opacity="0.25" stroke-width="5"/>')
    ic.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ic.lg([(0, "#555"), (0.4, "#111"), (1, "#000")])}" stroke-width="4.5" stroke-linecap="round"/>')
    ic.add(f'<line x1="{x1+4}" y1="{y1-1.2}" x2="{x2-4}" y2="{y2-1.2}" stroke="#fff" stroke-opacity="0.25" stroke-width="1"/>')
    for x, y, s in ((x1, y1, -1), (x2, y2, 1)):
        ic.add(f'<path d="M{x},{y} q{s*6},{-7} {s*11},{-2} q{s*2},{3} {s*1},{7}" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round"/>')


def _along(x0, y0, x1, y1, t):
    return x0 + (x1 - x0) * t, y0 + (y1 - y0) * t


def folder_kraft(ic, emblem=None, open_=False):
    ic.shadow(132, 232, 112, 12, 0.45)
    # pannello posteriore
    back = "M26,62 L226,40 L230,204 L30,226 Z"
    ic.soft(f'<path d="{back}" fill="FILL"/>', 4, 2, 5, 0.35)
    ic.add(f'<path d="{back}" fill="{ic.lg(KRAFT_BACK, 0, 0, 1, 1)}"/>')
    _grain(ic, f'<path d="{back}" fill="FILL"/>', 0.4, 3)
    # fori lungo il bordo superiore posteriore
    for t in [0.08 + k * 0.07 for k in range(13)]:
        x, y = _along(26, 66, 226, 44, t)
        ic.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.9" fill="#4a3018" opacity="0.8"/>')
    # stampa sul retro (righe dell'etichetta)
    for k in range(3):
        y0 = 78 + k * 10
        ic.add(f'<line x1="140" y1="{y0 - 11:.1f}" x2="218" y2="{y0 - 19.6:.1f}" stroke="{INK}" stroke-opacity="0.45" stroke-width="1"/>')
    # linguetta metallica con cartellino
    ic.add('<g transform="rotate(-6 76 44)">')
    ic.add('<rect x="52" y="30" width="50" height="28" rx="3" fill="#000" opacity="0.25" transform="translate(1,3)"/>')
    ic.add(f'<rect x="52" y="30" width="50" height="28" rx="3" fill="{ic.lg(CHROME, 0, 0, 0, 1)}" stroke="#6c757c" stroke-width="0.8"/>')
    ic.add(f'<rect x="56" y="34" width="42" height="14" fill="{ic.lg([(0, "#ffffff"), (1, "#ece8de")])}"/>')
    ic.add(f'<line x1="60" y1="41" x2="90" y2="41" stroke="#8a8578" stroke-width="1.6"/>')
    ic.add('<rect x="54" y="31" width="46" height="2.5" rx="1" fill="#fff" opacity="0.8"/>')
    ic.add('</g>')
    _rod(ic, 18, 63, 236, 40)
    if open_:
        # fogli dentro la cartella aperta
        ic.add(f'<path d="M44,76 L214,58 L218,170 L46,190 Z" fill="{ic.lg(PAPER, 0, 0, 1, 1)}" stroke="#c9c2b0"/>')
        ic.add(f'<path d="M52,86 L222,70 L224,176 L54,194 Z" fill="{ic.lg([(0, "#fffdf6"), (1, "#e9e2d0")], 0, 0, 1, 1)}" stroke="#c9c2b0"/>')
        for k in range(4):
            ic.add(f'<line x1="66" y1="{104+k*12}" x2="200" y2="{90+k*12}" stroke="#8a8578" stroke-opacity="0.5" stroke-width="2"/>')
        front = "M22,132 L234,108 L236,222 L36,240 Z"
        top = (22, 132, 234, 108)
    else:
        front = "M32,100 L230,78 L236,216 L38,238 Z"
        top = (32, 100, 230, 78)
    # ombra del pannello anteriore sul posteriore
    ic.add(f'<path d="M{top[0]},{top[1]} L{top[2]},{top[3]} L{top[2]},{top[3]-14} L{top[0]},{top[1]-14} Z" fill="{ic.lg([(0, "#000", 0), (1, "#3a2410", 0.35)])}"/>')
    ic.soft(f'<path d="{front}" fill="FILL"/>', 3, 0, 3, 0.3)
    ic.add(f'<path d="{front}" fill="{ic.lg(KRAFT_FRONT, 0, 0, 1, 1)}"/>')
    _grain(ic, f'<path d="{front}" fill="FILL"/>', 0.45, 11)
    # spessore del cartoncino sul bordo
    ic.add(f'<line x1="{top[0]}" y1="{top[1]+1}" x2="{top[2]}" y2="{top[3]+1}" stroke="#fff4dc" stroke-width="2.5" stroke-opacity="0.9"/>')
    ic.add(f'<line x1="{top[0]}" y1="{top[1]+3.5}" x2="{top[2]}" y2="{top[3]+3.5}" stroke="#8a6436" stroke-width="1" stroke-opacity="0.6"/>')
    ic.add(f'<path d="{front}" fill="none" stroke="#7a5a30" stroke-opacity="0.45" stroke-width="1"/>')
    # cordonatura (piega) verso il fondo
    fy0, fy1 = top[1] + (90 if not open_ else 66), top[3] + (90 if not open_ else 66)
    ic.add(f'<line x1="{top[0]+3}" y1="{fy0}" x2="{top[2]+3}" y2="{fy1}" stroke="#7a5a30" stroke-opacity="0.3" stroke-width="1.2"/>')
    ic.add(f'<line x1="{top[0]+3}" y1="{fy0+1.6}" x2="{top[2]+3}" y2="{fy1+1.6}" stroke="#fff" stroke-opacity="0.35" stroke-width="1"/>')
    # fori e righe stampate sul davanti
    for t in [0.1 + k * 0.1 for k in range(9)]:
        x, y = _along(top[0], top[1] + 6, top[2], top[3] + 6, t)
        ic.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.7" fill="#4a3018" opacity="0.75"/>')
    slope = (top[3] - top[1]) / (top[2] - top[0])
    def ln(x1, x2, dy, op=0.5, w=1):
        y1 = top[1] + (x1 - top[0]) * slope + dy
        y2 = top[1] + (x2 - top[0]) * slope + dy
        ic.add(f'<line x1="{x1}" y1="{y1:.1f}" x2="{x2}" y2="{y2:.1f}" stroke="{INK}" stroke-opacity="{op}" stroke-width="{w}"/>')
    for dy in (18, 27, 36):
        ln(48, 128, dy)
    # tabellina a destra
    for dy in (16, 23, 30, 37, 44):
        ln(148, 220, dy, 0.45, 0.9)
    for x in (148, 172, 196, 220):
        y1 = top[1] + (x - top[0]) * slope + 16
        ic.add(f'<line x1="{x}" y1="{y1:.1f}" x2="{x}" y2="{y1+28:.1f}" stroke="{INK}" stroke-opacity="0.4" stroke-width="0.9"/>')
    _rod(ic, 24, top[1] + 2, 240, top[3] + 2)
    # emblema stampato a inchiostro
    if emblem:
        e = EMBLEMS[emblem]
        cy = 176 if not open_ else 192
        m = f"matrix(0.82,{slope*0.82:.3f},0,0.82,{23 + (0 if not open_ else 0):.1f},{cy - 160*0.82 - 128*slope*0.82:.1f})"
        ic.add(f'<g transform="{m}" fill="{INK}" stroke="{INK}" opacity="0.72">{e}</g>')


# ------------------------------------------------------------ personal computer beige d'epoca
BEIGE = [(0, "#fbf6ea"), (0.5, "#ece3cf"), (1, "#cfc3a8")]
BEIGE_SIDE = [(0, "#d9cfb6"), (1, "#b3a685")]
BEIGE_TOP = [(0, "#fffdf6"), (1, "#efe7d4")]


def _poly(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


def vintage_pc(ic):
    from draw_apps import _quad
    ic.shadow(134, 236, 118, 14, 0.45)
    # ---- unità centrale
    uf = [(36, 150), (212, 140), (214, 198), (38, 210)]
    ut = [(36, 150), (212, 140), (240, 126), (66, 134)]
    us = [(212, 140), (240, 126), (242, 182), (214, 198)]
    ic.soft(_poly(uf).join(['<path d="', '" fill="FILL"/>']), 4, 4, 6, 0.4)
    ic.add(f'<path d="{_poly(ut)}" fill="{ic.lg(BEIGE_TOP, 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="{_poly(us)}" fill="{ic.lg(BEIGE_SIDE, 0, 0, 1, 0)}"/>')
    ic.add(f'<path d="{_poly(uf)}" fill="{ic.lg(BEIGE)}"/>')
    ic.add(f'<line x1="36" y1="151" x2="212" y2="141" stroke="#fff" stroke-width="1.5" stroke-opacity="0.9"/>')
    # griglia di aerazione
    for k in range(9):
        u = 0.035 + k * 0.016
        (x0, y0), (x1, y1) = _quad(uf, u, 0.45), _quad(uf, u, 0.85)
        ic.add(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#8a7f66" stroke-width="1.6"/>')
    # targhetta senza marchio
    p = [_quad(uf, 0.04, 0.12), _quad(uf, 0.17, 0.12), _quad(uf, 0.17, 0.3), _quad(uf, 0.04, 0.3)]
    ic.add(f'<path d="{_poly(p)}" fill="{ic.lg([(0, "#e6e1d6"), (1, "#c9c2b2")])}" stroke="#a89f88" stroke-width="0.6"/>')
    # due unità floppy
    for u0 in (0.3, 0.64):
        d = [_quad(uf, u0, 0.16), _quad(uf, u0 + 0.32, 0.16), _quad(uf, u0 + 0.32, 0.84), _quad(uf, u0, 0.84)]
        ic.add(f'<path d="{_poly(d)}" fill="{ic.lg([(0, "#5a5a5a"), (1, "#2c2c2c")])}"/>')
        s0, s1 = _quad(d, 0.08, 0.42), _quad(d, 0.92, 0.42)
        ic.add(f'<line x1="{s0[0]:.1f}" y1="{s0[1]:.1f}" x2="{s1[0]:.1f}" y2="{s1[1]:.1f}" stroke="#111" stroke-width="3"/>')
        ic.add(f'<line x1="{s0[0]:.1f}" y1="{s0[1]+2:.1f}" x2="{s1[0]:.1f}" y2="{s1[1]+2:.1f}" stroke="#888" stroke-width="0.8"/>')
        lx, ly = _quad(d, 0.55, 0.42)
        ic.add(f'<rect x="{lx-3:.1f}" y="{ly-2:.1f}" width="9" height="16" rx="1.5" fill="{ic.lg([(0, "#777"), (1, "#333")], 0, 0, 1, 0)}"/>')
        rx_, ry_ = _quad(d, 0.12, 0.75)
        ic.add(f'<rect x="{rx_:.1f}" y="{ry_-1.5:.1f}" width="5" height="3" fill="#e0301e"/>')
    # ---- monitor
    mf = [(70, 40), (194, 34), (196, 136), (72, 142)]
    mt = [(70, 40), (194, 34), (222, 22), (98, 28)]
    ms = [(194, 34), (222, 22), (224, 124), (196, 136)]
    ic.add(f'<path d="M86,142 L190,136 L214,124 L120,128 Z" fill="#000" opacity="0.3" filter="{ic.blur(3)}"/>')
    ic.add(f'<path d="{_poly(mt)}" fill="{ic.lg(BEIGE_TOP, 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="{_poly(ms)}" fill="{ic.lg(BEIGE_SIDE, 0, 0, 1, 0)}"/>')
    ic.add(f'<path d="{_poly(mf)}" fill="{ic.lg(BEIGE)}"/>')
    ic.add('<line x1="70" y1="41" x2="194" y2="35" stroke="#fff" stroke-width="1.5" stroke-opacity="0.9"/>')
    # cornice incassata e schermo verde
    b = [_quad(mf, 0.07, 0.07), _quad(mf, 0.8, 0.07), _quad(mf, 0.8, 0.9), _quad(mf, 0.07, 0.9)]
    ic.add(f'<path d="{_poly(b)}" fill="{ic.lg([(0, "#bfb59c"), (1, "#f2ebdb")])}"/>')
    sc = [_quad(b, 0.06, 0.07), _quad(b, 0.94, 0.07), _quad(b, 0.94, 0.93), _quad(b, 0.06, 0.93)]
    ic.add(f'<path d="{_poly(sc)}" fill="{ic.rg([(0, "#2a4a34"), (0.7, "#14261a"), (1, "#070d09")], 0.5, 0.5, 0.65)}" stroke="#3a3a3a" stroke-width="1.5" stroke-linejoin="round"/>')
    glow = ic.blur(1.2)
    lines = []
    for k, w in enumerate((0.7, 0.55, 0.8, 0.3, 0.6)):
        (x0, y0), (x1, y1) = _quad(sc, 0.08, 0.14 + k * 0.1), _quad(sc, 0.08 + w * 0.84, 0.14 + k * 0.1)
        lines.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke-width="2.2" stroke-dasharray="3 1.5"/>')
    (cx0, cy0) = _quad(sc, 0.08, 0.66)
    lines.append(f'<rect x="{cx0:.1f}" y="{cy0-2:.1f}" width="5" height="4" stroke="none" fill="#9dffb5"/>')
    ic.add(f'<g stroke="#5cff8a" fill="#5cff8a" filter="{glow}" opacity="0.8">{"".join(lines)}</g><g stroke="#b9ffcb" fill="#b9ffcb">{"".join(lines)}</g>')
    ic.gloss(f'<path d="{_poly([sc[0], sc[1], _quad(sc, 1, 0.35), _quad(sc, 0, 0.5)])}" fill="FILL"/>', 0.25)
    # manopole e targhetta
    for v in (0.62, 0.76):
        kx, ky = _quad(mf, 0.9, v)
        ic.knob(round(kx, 1), round(ky, 1), 5.5)
    t = [_quad(mf, 0.84, 0.1), _quad(mf, 0.96, 0.1), _quad(mf, 0.96, 0.2), _quad(mf, 0.84, 0.2)]
    ic.add(f'<path d="{_poly(t)}" fill="#ddd6c6" stroke="#a89f88" stroke-width="0.6"/>')
    # ---- tastiera con cavo a spirale
    coil = " ".join(f"{'M' if i == 0 else 'L'}{150 + i*1.3:.1f},{222 - i*0.55 + 3.5*math.sin(i*1.2):.1f}" for i in range(40))
    ic.add(f'<path d="{coil}" fill="none" stroke="#6e6656" stroke-width="2.2"/>')
    kt = [(4, 204), (150, 212), (162, 236), (10, 230)]
    kf = [(10, 230), (162, 236), (162, 246), (10, 240)]
    ic.soft(f'<path d="{_poly(kt + [(162, 246), (10, 240)])}" fill="FILL"/>', 3, 0, 4, 0.45)
    ic.add(f'<path d="{_poly(kf)}" fill="{ic.lg(BEIGE_SIDE)}"/>')
    ic.add(f'<path d="{_poly(kt)}" fill="{ic.lg(BEIGE_TOP, 0, 0, 1, 1)}"/>')
    for r in range(5):
        for c in range(17):
            if c == 2:
                continue
            u0, u1 = 0.03 + c * 0.056, 0.03 + c * 0.056 + 0.047
            v0, v1 = 0.12 + r * 0.16, 0.12 + r * 0.16 + 0.12
            if r == 4 and 5 <= c <= 11:
                if c != 5:
                    continue
                u1 = 0.03 + 11 * 0.056 + 0.047
            k = [_quad(kt, u0, v0), _quad(kt, u1, v0), _quad(kt, u1, v1), _quad(kt, u0, v1)]
            col = [(0, "#d9d1bd"), (1, "#a99f86")] if c < 2 else [(0, "#fffdf6"), (1, "#ddd3bd")]
            ic.add(f'<path d="{_poly([(x, y + 1.6) for x, y in k])}" fill="#7a7058" opacity="0.55"/>')
            ic.add(f'<path d="{_poly(k)}" fill="{ic.lg(col)}"/>')
