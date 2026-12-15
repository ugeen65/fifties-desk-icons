"""Disegni realistici delle applicazioni (oggetti anni '50)."""
import math
from lib import *  # noqa


# ------------------------------------------------------------ mappamondo (browser)
def globe(ic):
    ic.shadow(128, 234, 74, 11)
    # base in legno
    ic.add(f'<path d="M66,214 L66,224 Q128,246 190,224 L190,214 Z" fill="{ic.lg(WOOD, 0, 0, 1, 0)}"/>')
    ic.add(f'<ellipse cx="128" cy="214" rx="62" ry="12" fill="{ic.lg(WOOD_L, 0, 0, 1, 1)}"/>')
    ic.add(f'<rect x="120" y="186" width="16" height="30" fill="{ic.lg(BRASS, 0, 0, 1, 0)}"/>')
    # meridiano in ottone (dietro)
    ic.add(f'<path d="M86,30 A92,92 0 0 0 128,200" fill="none" stroke="{ic.lg(BRASS, 0, 0, 1, 1)}" stroke-width="8" stroke-linecap="round" opacity="0.6"/>')
    # sfera
    cx, cy, r = 128, 108, 78
    clip = ic.clip(f'<circle cx="{cx}" cy="{cy}" r="{r}"/>')
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ic.rg([(0, "#d6f3fb"), (0.35, "#69b9d8"), (0.8, "#21648f"), (1, "#0e2c48")], 0.38, 0.32, 0.75)}"/>')
    land = ic.rg([(0, "#fbf1cf"), (0.6, "#d8c48a"), (1, "#8f7a43")], 0.35, 0.3, 0.9)
    ic.add(f'<g clip-path="{clip}" fill="{land}">'
           '<path d="M60,58 Q80,40 104,50 Q118,64 110,80 Q98,92 104,108 Q110,128 94,140 Q84,150 80,166 Q70,150 72,128 Q60,112 66,96 Q52,84 60,58 Z"/>'
           '<path d="M132,40 Q156,34 176,48 Q196,62 190,80 Q172,78 166,92 Q178,110 168,124 Q150,128 146,112 Q136,100 142,86 Q126,78 128,62 Q120,50 132,40 Z"/>'
           '<path d="M154,140 Q176,134 190,150 Q186,170 168,176 Q150,170 154,140 Z"/>'
           '<path d="M84,176 Q100,178 104,188 L70,192 Z"/></g>')
    # paralleli/meridiani sottili
    ic.add(f'<g clip-path="{clip}" fill="none" stroke="#ffffff" stroke-opacity="0.25" stroke-width="1.5">'
           f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="26"/><ellipse cx="{cx}" cy="{cy}" rx="40" ry="{r}"/>'
           f'<line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}"/><line x1="{cx-r}" y1="{cy}" x2="{cx+r}" y2="{cy}"/></g>')
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ic.rg([(0.6, "#000", 0), (1, "#000", 0.45)], 0.42, 0.38, 0.62)}"/>')
    ic.gloss(f'<ellipse cx="108" cy="66" rx="46" ry="28" fill="FILL" transform="rotate(-25 108 66)"/>', 0.8)
    # meridiano davanti
    ic.add(f'<path d="M170,30 A92,92 0 0 1 128,200" fill="none" stroke="#5a3d0e" stroke-width="10" stroke-linecap="round" opacity="0.35" transform="translate(1,2)"/>')
    ic.add(f'<path d="M170,30 A92,92 0 0 1 128,200" fill="none" stroke="{ic.lg(BRASS, 0, 0, 1, 1)}" stroke-width="9" stroke-linecap="round"/>')
    ic.add(f'<circle cx="128" cy="28" r="6" fill="{ic.rg(BRASS, 0.35, 0.3, 0.8)}"/>')


# ------------------------------------------------------------ terminale CRT
def crt(ic, screen="terminal"):
    ic.shadow(128, 228, 96, 12)
    ic.add(f'<path d="M82,196 L68,222 L188,222 L174,196 Z" fill="{ic.lg(CHROME_V)}"/>')
    ic.soft('<rect x="22" y="36" width="212" height="164" rx="28" fill="FILL"/>', 5, 0, 6, 0.4)
    ic.add(f'<rect x="22" y="36" width="212" height="164" rx="28" fill="{ic.lg(CREAM_B)}"/>')
    ic.add(f'<rect x="22" y="36" width="212" height="164" rx="28" fill="none" stroke="#8c7655" stroke-width="1.5"/>')
    ic.gloss('<path d="M40,40 L216,40 Q230,40 230,60 L230,80 Q128,60 26,80 L26,60 Q26,40 40,40 Z" fill="FILL"/>', 0.7)
    # cornice schermo incassata
    ic.add(f'<rect x="36" y="52" width="148" height="132" rx="24" fill="{ic.lg([(0, "#bfa984"), (1, "#fff7e6")])}"/>')
    ic.add(f'<rect x="46" y="62" width="128" height="112" rx="26" fill="#111"/>')
    if screen == "terminal":
        ic.add(f'<rect x="48" y="64" width="124" height="108" rx="25" fill="{ic.rg([(0, "#24493a"), (0.7, "#0f2219"), (1, "#050b08")], 0.5, 0.5, 0.65)}"/>')
        glow = ic.blur(2.2)
        t = ('<path d="M66,92 L80,102 L66,112" fill="none" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
             '<line x1="88" y1="112" x2="108" y2="112" stroke-width="6" stroke-linecap="round"/>'
             '<line x1="66" y1="130" x2="134" y2="130" stroke-width="4" stroke-linecap="round" opacity="0.6"/>'
             '<line x1="66" y1="144" x2="116" y2="144" stroke-width="4" stroke-linecap="round" opacity="0.6"/>')
        ic.add(f'<g stroke="#6dff9e" filter="{glow}" opacity="0.9">{t}</g><g stroke="#c9ffd9">{t}</g>')
    elif screen == "landscape":
        clip = ic.clip('<rect x="48" y="64" width="124" height="108" rx="25"/>')
        ic.add(f'<g clip-path="{clip}"><rect x="40" y="60" width="140" height="120" fill="{ic.lg([(0, "#3c6aa0"), (0.6, "#f2a46e"), (1, "#f7d488")])}"/>'
               f'<circle cx="110" cy="130" r="22" fill="#fff4c6"/>'
               f'<path d="M40,150 Q80,126 110,146 Q140,130 180,148 L180,180 L40,180 Z" fill="{ic.lg(TEAL_E)}"/></g>')
    elif screen == "graph":
        ic.add(f'<rect x="48" y="64" width="124" height="108" rx="25" fill="{ic.rg([(0, "#24493a"), (1, "#050b08")], 0.5, 0.5, 0.65)}"/>')
    # riflesso del vetro
    ic.gloss('<path d="M56,74 Q110,62 164,74 L160,110 Q110,96 52,112 Z" fill="FILL"/>', 0.35)
    # pannello destro: manopole e griglia
    ic.knob(208, 84, 12)
    ic.knob(208, 118, 12)
    for y in range(146, 186, 8):
        ic.add(f'<rect x="194" y="{y}" width="28" height="3.5" rx="1.7" fill="#7a6545"/><rect x="194" y="{y+3.5}" width="28" height="1.2" fill="#fff" opacity="0.7"/>')


# ------------------------------------------------------------ schedario (file manager)
def cabinet(ic):
    ic.shadow(128, 236, 88, 10)
    ic.soft('<rect x="50" y="34" width="156" height="196" rx="8" fill="FILL"/>', 5, 4, 4)
    ic.add(f'<rect x="50" y="34" width="156" height="196" rx="8" fill="{ic.lg([(0, "#a7d9c9"), (1, "#5f9c8b")], 0, 0, 1, 0)}"/>')
    # cartelline che spuntano dal cassetto aperto
    for x, c, rot in ((70, YELLOW_E, -4), (102, CORAL_E, 3), (136, [(0, "#fffdf6"), (1, "#e0d5bb")], -2), (160, TEAL_E, 5)):
        ic.add(f'<g transform="rotate({rot} {x+20} 40)"><path d="M{x},52 L{x},26 Q{x},20 {x+6},20 L{x+30},20 Q{x+36},20 {x+36},26 L{x+36},52 Z" fill="{ic.lg(c)}" stroke="#000" stroke-opacity="0.25"/></g>')
    # cassetti
    for i, (y, h, dx) in enumerate(((36, 66, 10), (108, 58, 0), (170, 58, 0))):
        x0, w = 50 - dx, 156 + 2 * dx
        ic.soft(f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="6" fill="FILL"/>', 3, 0, 3, 0.4)
        ic.add(f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="6" fill="{ic.lg(MINT_E)}" stroke="#4e8576" stroke-width="1.2"/>')
        ic.add(f'<rect x="{x0+4}" y="{y+3}" width="{w-8}" height="6" rx="3" fill="#fff" opacity="0.55"/>')
        cx = 128
        # portaetichetta in ottone
        ic.add(f'<rect x="{cx-26}" y="{y+12}" width="52" height="18" rx="2" fill="{ic.lg(BRASS, 0, 0, 0, 1)}"/>')
        ic.add(f'<rect x="{cx-22}" y="{y+15}" width="44" height="12" fill="#fffdf2"/>')
        ic.add(f'<line x1="{cx-16}" y1="{y+21}" x2="{cx+12}" y2="{y+21}" stroke="#7a6a50" stroke-width="2"/>')
        # maniglia cromata
        hy = y + h - 22
        ic.add(f'<rect x="{cx-30}" y="{hy+2}" width="60" height="13" rx="6.5" fill="#000" opacity="0.3"/>')
        ic.add(f'<rect x="{cx-30}" y="{hy}" width="60" height="13" rx="6.5" fill="{ic.lg(CHROME_V)}" stroke="#666" stroke-width="0.8"/>')


# ------------------------------------------------------------ macchina da scrivere
def typewriter(ic):
    ic.shadow(128, 232, 110, 12)
    # foglio
    ic.add(f'<path d="M74,16 L182,12 L186,104 L70,106 Z" fill="{ic.lg(PAPER, 0, 0, 1, 1)}" stroke="#c9c2b0"/>')
    for i, y in enumerate((32, 44, 56, 68, 80)):
        w = [86, 92, 70, 88, 40][i]
        for j in range(0, w, 7):
            ic.add(f'<rect x="{84+j}" y="{y-3}" width="5" height="5" rx="1" fill="#2d2a2a" opacity="0.75"/>')
    # rullo
    ic.add(f'<rect x="38" y="94" width="180" height="22" rx="11" fill="{ic.lg(BLACK_B)}"/>')
    ic.add(f'<rect x="20" y="92" width="22" height="26" rx="6" fill="{ic.lg(CHROME_V)}"/><rect x="214" y="92" width="22" height="26" rx="6" fill="{ic.lg(CHROME_V)}"/>')
    ic.add(f'<path d="M24,96 Q6,80 14,62" fill="none" stroke="{ic.lg(CHROME, 0, 0, 1, 0)}" stroke-width="6" stroke-linecap="round"/>')
    # corpo
    body = "M46,116 L210,116 Q222,116 226,130 L242,206 Q244,222 228,222 L28,222 Q12,222 14,206 L30,130 Q34,116 46,116 Z"
    ic.soft(f'<path d="{body}" fill="FILL"/>', 4, 0, 5, 0.4)
    ic.add(f'<path d="{body}" fill="{ic.lg(TEAL_E)}"/>')
    ic.gloss('<path d="M46,118 L210,118 Q220,118 223,130 L225,140 Q128,128 31,140 L33,130 Q36,118 46,118 Z" fill="FILL"/>', 0.8)
    ic.add(f'<path d="M58,126 L198,126 L204,140 L52,140 Z" fill="#1d4f49" opacity="0.6"/>')
    # tasti
    rows = [(154, 10, 37), (176, 10, 30), (198, 9, 40)]
    for y, n, x0 in rows:
        for k in range(n):
            x = x0 + k * 20
            ic.add(f'<circle cx="{x}" cy="{y+2}" r="8.5" fill="#000" opacity="0.35"/>')
            ic.add(f'<circle cx="{x}" cy="{y}" r="8.5" fill="{ic.lg(CHROME, 0, 0, 1, 1)}"/>')
            ic.add(f'<circle cx="{x}" cy="{y}" r="6.3" fill="#fff6e0"/>')
            ic.add(f'<circle cx="{x}" cy="{y}" r="6.3" fill="{ic.rg([(0.5, "#000", 0), (1, "#000", 0.25)])}"/>')
            ic.add(f'<circle cx="{x}" cy="{y}" r="1.8" fill="#3a2f28"/>')
    ic.add(f'<rect x="76" y="212" width="104" height="9" rx="4.5" fill="{ic.lg(CHROME_V)}"/>')


# ------------------------------------------------------------ ingranaggi (impostazioni)
def gears(ic):
    ic.shadow(128, 228, 92, 12)
    # ingranaggio piccolo in ottone
    g2 = gear_path(188, 70, 50, 40, 10)
    ic.soft(f'<path d="{g2}" fill="FILL"/>', 3, 2, 4, 0.4)
    ic.add(f'<path d="{g2}" fill="{ic.lg(BRASS, 0, 0, 1, 1)}" stroke="#6a4a12" stroke-width="1"/>')
    ic.add(f'<circle cx="188" cy="70" r="26" fill="{ic.lg(BRASS, 1, 1, 0, 0)}"/><circle cx="188" cy="70" r="10" fill="{ic.rg(BLACK_B, 0.4, 0.4, 0.7)}"/>')
    # ingranaggio grande cromato
    g1 = gear_path(112, 140, 92, 76, 14)
    ic.soft(f'<path d="{g1}" fill="FILL"/>', 5, 3, 6, 0.45)
    ic.add(f'<path d="{g1}" fill="{ic.lg(CHROME, 0, 0, 1, 1)}" stroke="#5e666c" stroke-width="1.2"/>')
    ic.add(f'<circle cx="112" cy="140" r="64" fill="{ic.lg(CHROME, 1, 1, 0, 0)}"/>')
    ic.add(f'<circle cx="112" cy="140" r="56" fill="{ic.lg(CHROME, 0, 0, 1, 1)}"/>')
    for a in range(0, 360, 60):
        x, y = 112 + 36 * math.cos(math.radians(a)), 140 + 36 * math.sin(math.radians(a))
        ic.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{ic.rg([(0, "#222"), (1, "#7d868d")], 0.6, 0.6, 0.6)}"/>')
    # cappuccio in bachelite rossa
    ic.add(f'<circle cx="112" cy="143" r="22" fill="#000" opacity="0.35"/>')
    ic.add(f'<circle cx="112" cy="140" r="22" fill="{ic.rg(RED_B, 0.38, 0.32, 0.75)}"/>')
    ic.add(f'<ellipse cx="106" cy="131" rx="11" ry="6" fill="#fff" opacity="0.55"/>')


# ------------------------------------------------------------ busta posta aerea
def envelope(ic):
    ic.shadow(130, 214, 100, 12, 0.4)
    ic.add('<g transform="rotate(-8 128 128)">')
    ic.soft('<rect x="24" y="62" width="208" height="138" rx="6" fill="FILL"/>', 4, 0, 6, 0.35)
    ic.add(f'<rect x="24" y="62" width="208" height="138" rx="6" fill="{ic.lg([(0, "#fffef8"), (1, "#eee5cf")], 0, 0, 1, 1)}"/>')
    # bordo posta aerea
    clip = ic.clip('<path d="M24,62 h208 v138 h-208 Z M36,74 v114 h184 v-114 Z" fill-rule="evenodd" clip-rule="evenodd"/>')
    stripes = []
    for i, x in enumerate(range(-160, 260, 16)):
        c = "#d8392b" if i % 2 == 0 else "#2a5a9c"
        stripes.append(f'<path d="M{x},62 L{x+10},62 L{x+148},200 L{x+138},200 Z" fill="{c}"/>')
    ic.add(f'<g clip-path="{clip}">{"".join(stripes)}</g>')
    ic.add(f'<path d="M36,76 L128,138 L220,76" fill="none" stroke="#b8ab8e" stroke-width="2"/>')
    # francobollo con razzo
    sx, sy = 168, 82
    perf = "".join(f'<circle cx="{sx+i*6}" cy="{sy}" r="2" fill="#fffef8"/><circle cx="{sx+i*6}" cy="{sy+52}" r="2" fill="#fffef8"/>' for i in range(8)) + \
        "".join(f'<circle cx="{sx}" cy="{sy+i*6.5}" r="2" fill="#fffef8"/><circle cx="{sx+42}" cy="{sy+i*6.5}" r="2" fill="#fffef8"/>' for i in range(9))
    ic.add(f'<rect x="{sx}" y="{sy}" width="42" height="52" fill="#f6ecd2"/>{perf}')
    ic.add(f'<rect x="{sx+5}" y="{sy+5}" width="32" height="42" fill="{ic.lg([(0, "#2f4b6e"), (1, "#3a9e98")])}"/>')
    ic.add(f'<path d="M{sx+21},{sy+10} Q{sx+28},{sy+22} {sx+26},{sy+36} L{sx+16},{sy+36} Q{sx+14},{sy+22} {sx+21},{sy+10} Z" fill="{ic.lg(CHROME, 0, 0, 1, 0)}"/>')
    ic.add(f'<path d="M{sx+16},{sy+36} L{sx+21},{sy+44} L{sx+26},{sy+36} Z" fill="#f5b041"/>')
    # timbro postale
    ic.add(f'<g fill="none" stroke="#3b3b55" stroke-opacity="0.55" stroke-width="2"><circle cx="150" cy="118" r="20"/><circle cx="150" cy="118" r="14"/>'
           '<path d="M174,110 q8,-6 16,0 t16,0 t16,0 M174,120 q8,-6 16,0 t16,0 t16,0 M174,130 q8,-6 16,0 t16,0 t16,0"/></g>')
    for y, w in ((150, 90), (164, 110), (178, 70)):
        ic.add(f'<rect x="70" y="{y}" width="{w}" height="4" rx="2" fill="#4a4a5a" opacity="0.55"/>')
    ic.add('</g>')


# ------------------------------------------------------------ juke-box
def jukebox(ic):
    ic.shadow(128, 240, 92, 10)
    outer = "M40,236 L40,104 Q40,14 128,14 Q216,14 216,104 L216,236 Z"
    ic.soft(f'<path d="{outer}" fill="FILL"/>', 5, 3, 4, 0.4)
    ic.add(f'<path d="{outer}" fill="{ic.lg(WOOD, 0, 0, 1, 0)}"/>')
    # tubi luminosi
    tube = "M54,236 L54,106 Q54,28 128,28 Q202,28 202,106 L202,236"
    ic.add(f'<path d="{tube}" fill="none" stroke="#ff9a3c" stroke-width="16" filter="{ic.blur(4)}" opacity="0.8"/>')
    ic.add(f'<path d="{tube}" fill="none" stroke="{ic.lg([(0, "#fff3a0"), (0.3, "#ffb340"), (0.65, "#ff5a3c"), (1, "#c0306a")])}" stroke-width="13"/>')
    ic.add(f'<path d="{tube}" fill="none" stroke="#fff" stroke-opacity="0.6" stroke-width="3" transform="translate(-3,0)"/>')
    for (x, y) in ((54, 150), (54, 180), (54, 206), (202, 160), (202, 196), (60, 70), (196, 64)):
        ic.add(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#fff" opacity="0.8"/>')
    # cornice cromata e vetrina
    inner = "M66,130 L66,108 Q66,42 128,42 Q190,42 190,108 L190,130 Z"
    ic.add(f'<path d="{inner}" fill="{ic.lg(CHROME, 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="M72,126 L72,108 Q72,48 128,48 Q184,48 184,108 L184,126 Z" fill="{ic.lg([(0, "#1d2c3c"), (1, "#3d5a6e")])}"/>')
    for i, y in enumerate((80, 92, 104, 116)):
        ic.add(f'<ellipse cx="128" cy="{y}" rx="40" ry="7" fill="#111" stroke="#444"/><ellipse cx="128" cy="{y}" rx="9" ry="2.6" fill="{["#e3412f", "#f5c84a", "#3a9e98", "#f07a60"][i]}"/>')
    ic.gloss('<path d="M76,108 Q76,54 128,52 Q100,66 94,120 L76,122 Z" fill="FILL"/>', 0.55)
    # pannello selezione
    ic.add(f'<rect x="66" y="134" width="124" height="28" rx="4" fill="{ic.lg(CREAM_B)}"/>')
    for k in range(8):
        ic.add(f'<rect x="{73+k*14.5}" y="141" width="10" height="14" rx="2" fill="{ic.lg(["#e3412f", "#f5c84a"][k % 2] and RED_B if k % 2 == 0 else YELLOW_E)}"/>')
    # griglia altoparlante
    ic.add(f'<rect x="66" y="168" width="124" height="54" rx="6" fill="{ic.lg([(0, "#4a2f20"), (1, "#24160e")])}"/>')
    for x in range(74, 186, 10):
        ic.add(f'<rect x="{x}" y="170" width="5" height="50" rx="2.5" fill="{ic.lg(CHROME, 0, 0, 1, 0)}"/>')
    ic.add(f'<rect x="36" y="226" width="184" height="12" rx="3" fill="{ic.lg(CHROME_V)}"/>')


# ------------------------------------------------------------ bobina film
def film_reel(ic):
    ic.shadow(128, 234, 90, 10)
    # pellicola che esce
    ic.add(f'<path d="M150,190 Q210,206 236,182 L244,196 Q212,226 146,206 Z" fill="{ic.lg([(0, "#5b3a1c"), (1, "#2b1a0c")])}"/>')
    for t in range(6):
        x = 160 + t * 14
        y = 198 + (t * 1.2)
        ic.add(f'<rect x="{x}" y="{y-2 - (t>3)*6}" width="5" height="4" fill="#e7d7b8" opacity="0.8" transform="rotate(-12 {x} {y})"/>')
    cx, cy = 124, 118
    ic.soft(f'<circle cx="{cx}" cy="{cy}" r="100" fill="FILL"/>', 5, 3, 6, 0.4)
    # pellicola avvolta
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="82" fill="{ic.rg([(0, "#8a5a2e"), (0.5, "#4a2e14"), (1, "#24140a")], 0.5, 0.5, 0.5)}"/>')
    for r in range(40, 82, 6):
        ic.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#000" stroke-opacity="0.25"/>')
    # flangia con finestre
    holes = []
    for k in range(6):
        a = math.radians(k * 60 + 30)
        hx, hy = cx + 56 * math.cos(a), cy + 56 * math.sin(a)
        holes.append(f'M{hx:.1f},{hy:.1f} m-22,0 a22,22 0 1,0 44,0 a22,22 0 1,0 -44,0')
    d = f"M{cx},{cy} m-100,0 a100,100 0 1,0 200,0 a100,100 0 1,0 -200,0 " + " ".join(holes)
    ic.add(f'<path d="{d}" fill="{ic.lg(CHROME, 0, 0, 1, 1)}" fill-rule="evenodd" stroke="#666" stroke-width="1"/>')
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="92" fill="none" stroke="#fff" stroke-opacity="0.5" stroke-width="2"/>')
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="22" fill="{ic.lg(CHROME, 1, 1, 0, 0)}"/>')
    ic.add(f'<rect x="{cx-7}" y="{cy-7}" width="14" height="14" fill="#222"/>')
    ic.gloss(f'<path d="M{cx-90},{cy-30} A96,96 0 0 1 {cx+40},{cy-90} Q{cx-20},{cy-60} {cx-90},{cy-30} Z" fill="FILL"/>', 0.7)


# ------------------------------------------------------------ foto dentellate
def photos(ic):
    ic.shadow(128, 226, 100, 12, 0.4)
    def photo(tx, ty, rot, scene):
        ic.add(f'<g transform="translate({tx},{ty}) rotate({rot})">')
        p = scallop_rect(-80, -64, 160, 128)
        ic.soft(f'<path d="{p}" fill="FILL"/>', 4, 2, 5, 0.4)
        ic.add(f'<path d="{p}" fill="{ic.lg([(0, "#fffdf6"), (1, "#e9e2d0")], 0, 0, 1, 1)}"/>')
        clip = ic.clip('<rect x="-68" y="-52" width="136" height="98"/>')
        ic.add(f'<g clip-path="{clip}">{scene}</g>')
        ic.add('<rect x="-68" y="-52" width="136" height="98" fill="none" stroke="#000" stroke-opacity="0.2"/>')
        ic.add('</g>')
    sepia = (f'<rect x="-70" y="-54" width="140" height="102" fill="{ic.lg([(0, "#e9d8b4"), (1, "#b79c70")])}"/>'
             f'<path d="M-70,20 L-30,-20 L0,10 L30,-30 L70,14 L70,50 L-70,50 Z" fill="{ic.lg([(0, "#8a6d48"), (1, "#5d4630")])}"/>')
    beach = (f'<rect x="-70" y="-54" width="140" height="102" fill="{ic.lg([(0, "#5b8fc4"), (0.55, "#f4a77a"), (1, "#fbd78f")])}"/>'
             f'<circle cx="20" cy="2" r="20" fill="#fff2c0"/>'
             f'<rect x="-70" y="8" width="140" height="22" fill="{ic.lg([(0, "#2f8f8a"), (1, "#1a5f62")])}"/>'
             + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="2" fill="#fff2c0" opacity="0.7"/>' for x, y, w in ((4, 12, 32), (10, 18, 20), (14, 24, 12)))
             + f'<path d="M-70,30 Q0,22 70,34 L70,50 L-70,50 Z" fill="#f3d9a4"/>'
             f'<path d="M-40,36 Q-44,0 -30,-26" fill="none" stroke="#3a2a1a" stroke-width="4"/>'
             f'<path d="M-30,-26 q-22,-2 -30,14 q14,-12 30,-14 q-6,-20 -26,-22 q20,4 26,22 q14,-18 32,-12 q-20,0 -32,12 q20,0 26,18 q-12,-14 -26,-18 Z" fill="#245a3a"/>')
    photo(140, 96, 9, sepia)
    photo(116, 136, -6, beach)


# ------------------------------------------------------------ calcolatrice meccanica
def adding_machine(ic):
    ic.shadow(128, 234, 104, 12)
    # rotolo di carta
    ic.add(f'<path d="M92,10 L164,10 L164,62 L92,62 Z" fill="{ic.lg(PAPER, 0, 0, 1, 0)}" stroke="#cfc6b2"/>')
    for y in (20, 30, 40, 50):
        ic.add(f'<rect x="{128-((y*7)%22)}" y="{y-2}" width="{24+((y*7)%22)}" height="4" rx="1" fill="#5a3a7a" opacity="0.65"/>')
    ic.add(f'<rect x="70" y="56" width="116" height="24" rx="12" fill="{ic.lg(CHROME_V)}"/>')
    # corpo
    body = "M40,80 L216,80 Q228,80 230,94 L238,214 Q238,226 226,226 L30,226 Q18,226 18,214 L26,94 Q28,80 40,80 Z"
    ic.soft(f'<path d="{body}" fill="FILL"/>', 4, 0, 5, 0.4)
    ic.add(f'<path d="{body}" fill="{ic.lg([(0, "#dfe3e0"), (0.5, "#a9b3b0"), (1, "#6c7774")])}"/>')
    ic.gloss('<path d="M40,82 L216,82 Q226,82 228,94 L229,104 Q128,92 27,104 L28,94 Q30,82 40,82 Z" fill="FILL"/>', 0.8)
    # tasti
    cols = [YELLOW_E, CREAM_B, CREAM_B, CREAM_B, CORAL_E]
    for r in range(4):
        for c in range(5):
            x, y = 44 + c * 30, 108 + r * 28
            col = cols[c] if not (r == 3 and c == 4) else RED_B
            ic.add(f'<rect x="{x}" y="{y+3}" width="24" height="20" rx="5" fill="#000" opacity="0.35"/>')
            ic.add(f'<rect x="{x}" y="{y}" width="24" height="20" rx="5" fill="{ic.lg(col)}" stroke="#000" stroke-opacity="0.25"/>')
            ic.add(f'<rect x="{x+4}" y="{y+2}" width="16" height="5" rx="2.5" fill="#fff" opacity="0.6"/>')
    # manovella
    ic.add(f'<path d="M214,150 Q244,120 240,64" fill="none" stroke="#333" stroke-width="10" stroke-linecap="round" opacity="0.3" transform="translate(2,3)"/>')
    ic.add(f'<path d="M214,150 Q244,120 240,64" fill="none" stroke="{ic.lg(CHROME, 0, 0, 1, 0)}" stroke-width="9" stroke-linecap="round"/>')
    ic.add(f'<circle cx="240" cy="60" r="12" fill="{ic.rg(RED_B, 0.35, 0.3, 0.8)}"/>')
    ic.add(f'<circle cx="214" cy="150" r="10" fill="{ic.rg(CHROME, 0.4, 0.4, 0.7)}"/>')


# ------------------------------------------------------------ fogli e documenti
def page(ic, x, y, w, h, rot=0, fill=None, lines=True, ear=26):
    ic.add(f'<g transform="rotate({rot} {x+w/2} {y+h/2})">')
    d = f"M{x},{y} L{x+w-ear},{y} L{x+w},{y+ear} L{x+w},{y+h} L{x},{y+h} Z"
    ic.soft(f'<path d="{d}" fill="FILL"/>', 3, 1, 4, 0.35)
    ic.add(f'<path d="{d}" fill="{fill or ic.lg(PAPER, 0, 0, 1, 1)}" stroke="#bdb6a6" stroke-width="1"/>')
    ic.add(f'<path d="M{x+w-ear},{y} L{x+w-ear},{y+ear} L{x+w},{y+ear} Z" fill="{ic.lg([(0, "#ffffff"), (1, "#cfc8b8")], 0, 0, 1, 1)}" stroke="#bdb6a6"/>')
    if lines:
        for i, ly in enumerate(range(y + 30, y + h - 14, 13)):
            lw = (w - 36) if i % 4 != 3 else (w - 36) * 0.6
            ic.add(f'<rect x="{x+16}" y="{ly}" width="{lw:.0f}" height="4" rx="2" fill="#8a8578" opacity="0.5"/>')
    ic.add('</g>')


def fountain_pen(ic, x, y, rot):
    ic.add(f'<g transform="translate({x},{y}) rotate({rot})">')
    ic.add('<rect x="-4" y="-2" width="150" height="20" rx="10" fill="#000" opacity="0.25" transform="translate(3,6)"/>')
    ic.add(f'<rect x="0" y="-10" width="140" height="20" rx="10" fill="{ic.lg([(0, "#7a2a2a"), (0.3, "#d8453b"), (1, "#3a0c08")])}"/>')
    ic.add(f'<rect x="96" y="-10" width="8" height="20" fill="{ic.lg(BRASS)}"/><rect x="20" y="-12" width="60" height="5" rx="2" fill="{ic.lg(BRASS)}"/>')
    ic.add(f'<path d="M140,-7 L176,0 L140,7 Z" fill="{ic.lg(BRASS)}"/><line x1="146" y1="0" x2="174" y2="0" stroke="#5a3d0e" stroke-width="1.2"/>')
    ic.add('</g>')


def doc_writer(ic):
    ic.shadow(128, 236, 84, 9, 0.35)
    page(ic, 46, 18, 160, 212)
    fountain_pen(ic, 70, 214, -40)


def doc_calc(ic):
    ic.shadow(128, 236, 84, 9, 0.35)
    page(ic, 46, 18, 160, 212, lines=False)
    ic.add(f'<rect x="62" y="54" width="128" height="150" fill="{ic.lg([(0, "#e8f6e8"), (1, "#cfe8cf")])}" stroke="#4f8a4f"/>')
    for y in range(69, 204, 15):
        ic.add(f'<line x1="62" y1="{y}" x2="190" y2="{y}" stroke="#4f8a4f" stroke-opacity="0.6"/>')
    for x in (100, 140):
        ic.add(f'<line x1="{x}" y1="54" x2="{x}" y2="204" stroke="#c0392b" stroke-opacity="0.7"/>')
    for i, y in enumerate(range(58, 200, 15)):
        ic.add(f'<rect x="{146}" y="{y+3}" width="{18+(i*7)%20}" height="5" rx="1" fill="#2a3a5a" opacity="0.7"/>')
    # matita
    ic.add('<g transform="translate(60,226) rotate(-38)">'
           '<rect x="0" y="-8" width="130" height="16" fill="#f5c84a"/><rect x="0" y="-8" width="130" height="5" fill="#fff" opacity="0.4"/>'
           '<rect x="-14" y="-8" width="14" height="16" fill="#d9a0a0"/><rect x="-2" y="-8" width="8" height="16" fill="#bbb"/>'
           '<path d="M130,-8 L156,0 L130,8 Z" fill="#e8c9a0"/><path d="M148,-2.5 L156,0 L148,2.5 Z" fill="#333"/></g>')


def doc_impress(ic):
    ic.shadow(128, 236, 90, 10, 0.4)
    # treppiede
    for x2 in (60, 196):
        ic.add(f'<line x1="128" y1="150" x2="{x2}" y2="232" stroke="{ic.lg(CHROME, 0, 0, 1, 0)}" stroke-width="6" stroke-linecap="round"/>')
    ic.add(f'<line x1="128" y1="150" x2="128" y2="228" stroke="#777" stroke-width="6" stroke-linecap="round"/>')
    ic.add(f'<rect x="22" y="22" width="212" height="18" rx="9" fill="{ic.lg(BLACK_B)}"/>')
    ic.soft('<rect x="32" y="36" width="192" height="128" fill="FILL"/>', 3, 0, 4)
    ic.add(f'<rect x="32" y="36" width="192" height="128" fill="{ic.lg(PAPER)}"/>')
    # grafico a torta
    ic.add(f'<path d="M100,104 L100,60 A44,44 0 0 1 140,124 Z" fill="{ic.lg(YELLOW_E, 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="M96,108 L136,128 A44,44 0 1 1 96,64 Z" fill="{ic.lg(RED_B, 0, 0, 1, 1)}"/>')
    for i, h in enumerate((40, 64, 52, 84)):
        ic.add(f'<rect x="{158+i*14}" y="{148-h}" width="10" height="{h}" fill="{ic.lg(TEAL_E, 0, 0, 1, 0)}"/>')


def doc_stack(ic):
    ic.shadow(128, 236, 90, 10, 0.4)
    page(ic, 60, 26, 150, 196, 10)
    page(ic, 52, 24, 150, 196, 3)
    page(ic, 44, 26, 150, 196, -5)
    ic.add(f'<polygon points="{star_pts(118, 140, 34, 14, 5)}" fill="{ic.lg(YELLOW_E, 0, 0, 1, 1)}" stroke="#9a6a10" stroke-width="1.5"/>')


# ------------------------------------------------------------ oscilloscopio
def oscilloscope(ic):
    ic.shadow(128, 228, 106, 11)
    ic.add(f'<rect x="80" y="20" width="96" height="16" rx="8" fill="none" stroke="{ic.lg(CHROME, 0, 0, 1, 0)}" stroke-width="7"/>')
    ic.soft('<rect x="18" y="34" width="220" height="180" rx="16" fill="FILL"/>', 5, 0, 5)
    ic.add(f'<rect x="18" y="34" width="220" height="180" rx="16" fill="{ic.lg([(0, "#7d8a92"), (1, "#3d474e")])}"/>')
    ic.add(f'<rect x="26" y="42" width="204" height="164" rx="10" fill="{ic.lg([(0, "#cfd6d9"), (1, "#9aa6ac")])}"/>')
    cx, cy = 96, 124
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="68" fill="{ic.lg(CHROME, 0, 0, 1, 1)}"/>')
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="58" fill="{ic.rg([(0, "#1f4a35"), (0.8, "#0a1d14"), (1, "#020604")], 0.5, 0.5, 0.55)}"/>')
    for k in range(-2, 3):
        ic.add(f'<line x1="{cx-56}" y1="{cy+k*20}" x2="{cx+56}" y2="{cy+k*20}" stroke="#5fd18f" stroke-opacity="0.25"/>')
        ic.add(f'<line x1="{cx+k*20}" y1="{cy-56}" x2="{cx+k*20}" y2="{cy+56}" stroke="#5fd18f" stroke-opacity="0.25"/>')
    wave = " ".join(f"{'M' if i == 0 else 'L'}{cx-50+i*2:.1f},{cy - 30*math.sin(i*0.21)*math.exp(-i*0.008):.1f}" for i in range(51))
    ic.add(f'<path d="{wave}" fill="none" stroke="#5cff95" stroke-width="7" filter="{ic.blur(3)}" opacity="0.8"/>')
    ic.add(f'<path d="{wave}" fill="none" stroke="#d8ffe4" stroke-width="2.5"/>')
    ic.gloss(f'<ellipse cx="{cx-14}" cy="{cy-30}" rx="38" ry="20" fill="FILL"/>', 0.35)
    ic.knob(186, 82, 16)
    ic.knob(186, 132, 16)
    ic.knob(214, 178, 9)
    ic.add(f'<circle cx="168" cy="180" r="7" fill="{ic.rg([(0, "#ffe0d0"), (0.4, "#ff4a2a"), (1, "#7a0e00")], 0.4, 0.4, 0.6)}"/>')


# ------------------------------------------------------------ fotocamera con flash
def camera(ic, flash=True):
    ic.shadow(128, 228, 100, 11)
    if flash:
        ic.add(f'<rect x="40" y="70" width="10" height="56" fill="{ic.lg(CHROME, 0, 0, 1, 0)}"/>')
        ic.soft('<circle cx="46" cy="58" r="40" fill="FILL"/>', 3, 2, 4, 0.3)
        ic.add(f'<circle cx="46" cy="58" r="40" fill="{ic.rg([(0, "#ffffff"), (0.5, "#c9d0d4"), (0.85, "#7d878e"), (1, "#e9eef0")], 0.5, 0.5, 0.5)}"/>')
        ic.add(f'<circle cx="46" cy="58" r="40" fill="none" stroke="{ic.lg(CHROME, 0, 0, 1, 1)}" stroke-width="4"/>')
        ic.add(f'<circle cx="46" cy="58" r="12" fill="{ic.rg([(0, "#ffffff"), (0.6, "#dfe9f2"), (1, "#9fb5c6")], 0.4, 0.4, 0.6)}"/>')
    body_x = 60 if flash else 26
    bw = 176 if flash else 204
    ic.soft(f'<rect x="{body_x}" y="92" width="{bw}" height="122" rx="14" fill="FILL"/>', 4, 0, 5)
    ic.add(f'<rect x="{body_x}" y="92" width="{bw}" height="122" rx="14" fill="{ic.lg(BLACK_B)}"/>')
    # finitura in pelle
    ic.add(f'<rect x="{body_x}" y="120" width="{bw}" height="70" fill="{ic.lg([(0, "#3a2a22"), (1, "#1a120e")])}"/>')
    for i in range(0, bw, 6):
        ic.add(f'<line x1="{body_x+i}" y1="120" x2="{body_x+i+4}" y2="190" stroke="#000" stroke-opacity="0.2"/>')
    ic.add(f'<rect x="{body_x}" y="92" width="{bw}" height="28" rx="14" fill="{ic.lg(CHROME_V)}"/><rect x="{body_x}" y="106" width="{bw}" height="14" fill="{ic.lg(CHROME_V)}"/>')
    ic.add(f'<rect x="{body_x+bw-56}" y="76" width="40" height="18" rx="4" fill="{ic.lg(CHROME_V)}"/><rect x="{body_x+bw-50}" y="80" width="28" height="10" rx="2" fill="#223"/>')
    lx = body_x + bw / 2
    ic.add(f'<circle cx="{lx}" cy="156" r="48" fill="#000" opacity="0.4"/>')
    ic.add(f'<circle cx="{lx}" cy="152" r="48" fill="{ic.lg(CHROME, 0, 0, 1, 1)}"/>')
    ic.add(f'<circle cx="{lx}" cy="152" r="38" fill="{ic.lg(CHROME, 1, 1, 0, 0)}"/>')
    ic.add(f'<circle cx="{lx}" cy="152" r="28" fill="{ic.rg([(0, "#3a5a8a"), (0.5, "#16243a"), (1, "#05080f")], 0.4, 0.35, 0.7)}"/>')
    ic.add(f'<ellipse cx="{lx-9}" cy="{142}" rx="10" ry="6" fill="#fff" opacity="0.7"/><circle cx="{lx+10}" cy="164" r="4" fill="#9cf" opacity="0.5"/>')
    ic.add(f'<circle cx="{body_x+22}" cy="104" r="7" fill="{ic.rg(RED_B, 0.35, 0.3, 0.8)}"/>')


# ------------------------------------------------------------ libro
def book(ic):
    ic.shadow(132, 234, 84, 10)
    ic.add(f'<path d="M190,22 L206,32 L214,222 L198,214 Z" fill="{ic.lg([(0, "#fffaf0"), (1, "#d9ceb6")], 0, 0, 1, 0)}"/>')
    for x in range(194, 212, 3):
        ic.add(f'<line x1="{x}" y1="{26+(x-190)*0.6:.0f}" x2="{x+8}" y2="{216+(x-190)*0.4:.0f}" stroke="#b5a88c" stroke-width="0.6"/>')
    ic.add(f'<path d="M54,226 L198,214 L214,222 L70,236 Z" fill="#e8dcc0"/>')
    cover = "M54,30 L190,22 L198,214 L62,226 Z"
    ic.soft(f'<path d="{cover}" fill="FILL"/>', 4, 0, 4)
    ic.add(f'<path d="{cover}" fill="{ic.lg([(0, "#c0392b"), (0.5, "#8e1f16"), (1, "#5a0f0a")], 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="M40,38 L54,30 L62,226 L48,234 Z" fill="{ic.lg([(0, "#4a0a06"), (0.5, "#a3291e"), (1, "#3a0804")], 0, 0, 1, 0)}"/>')
    for y in (60, 70, 190, 200):
        ic.add(f'<path d="M42,{y+4} L56,{y-4}" stroke="{ic.lg(BRASS)}" stroke-width="4"/>')
    gold = ic.lg(BRASS, 0, 0, 1, 1)
    ic.add(f'<path d="M72,46 L176,40 L182,198 L78,206 Z" fill="none" stroke="{gold}" stroke-width="3"/>')
    ic.add(f'<path d="M80,54 L170,49 L175,190 L85,197 Z" fill="none" stroke="{gold}" stroke-width="1.2"/>')
    ic.add(f'<polygon points="{star_pts(128, 122, 34, 14, 8)}" fill="{gold}"/>')
    ic.add(f'<circle cx="128" cy="122" r="10" fill="#8e1f16" stroke="{gold}" stroke-width="2"/>')
    ic.gloss(f'<path d="{cover}" fill="FILL"/>', 0.25, 0, 0, 1, 1)


# ------------------------------------------------------------ calendario
def calendar(ic):
    ic.shadow(128, 230, 96, 10)
    for i in (2, 1):
        ic.add(f'<rect x="{38+i*2}" y="{56+i*4}" width="180" height="164" rx="8" fill="#e9e1cd" stroke="#bfb49a"/>')
    ic.soft('<rect x="38" y="54" width="180" height="164" rx="8" fill="FILL"/>', 3, 0, 3)
    ic.add(f'<rect x="38" y="54" width="180" height="164" rx="8" fill="{ic.lg(PAPER)}"/>')
    ic.add(f'<path d="M38,96 L38,62 Q38,54 46,54 L210,54 Q218,54 218,62 L218,96 Z" fill="{ic.lg(RED_B)}"/>')
    ic.gloss('<path d="M40,56 L216,56 L216,74 L40,74 Z" fill="FILL"/>', 0.5)
    ic.add(f'<path d="{text_path("DIC", 26, 128, 86, FONT_SANS_B, spacing=6)}" fill="#fff6ea"/>')
    ic.add(f'<path d="{text_path("17", 104, 128, 196)}" fill="#000" opacity="0.15" transform="translate(2,3)"/>')
    ic.add(f'<path d="{text_path("17", 104, 128, 196)}" fill="{ic.lg([(0, "#3a3a3a"), (1, "#111")])}"/>')
    for x in (78, 178):
        ic.add(f'<rect x="{x-6}" y="36" width="12" height="34" rx="6" fill="{ic.lg(CHROME, 0, 0, 1, 0)}"/>')


# ------------------------------------------------------------ telefono a disco
def rotary_phone(ic):
    ic.shadow(128, 230, 104, 12)
    body = "M58,96 L198,96 Q214,96 220,112 L238,200 Q240,216 224,216 L32,216 Q16,216 18,200 L36,112 Q42,96 58,96 Z"
    ic.soft(f'<path d="{body}" fill="FILL"/>', 4, 0, 5)
    ic.add(f'<path d="{body}" fill="{ic.lg(RED_B)}"/>')
    ic.gloss('<path d="M58,98 L198,98 Q210,98 216,112 L218,124 Q128,108 38,124 L40,112 Q46,98 58,98 Z" fill="FILL"/>', 0.7)
    # disco combinatore
    cx, cy = 128, 164
    ic.add(f'<ellipse cx="{cx}" cy="{cy+3}" rx="64" ry="42" fill="#000" opacity="0.3"/>')
    ic.add(f'<ellipse cx="{cx}" cy="{cy}" rx="64" ry="42" fill="{ic.lg(["#fff"] and [(0, "#fffaf0"), (1, "#d8cdb5")])}"/>')
    for k in range(10):
        a = math.radians(-60 + k * 28)
        hx, hy = cx + 46 * math.cos(a), cy + 30 * math.sin(a)
        ic.add(f'<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="9" ry="6.5" fill="#222" opacity="0.15"/>')
    ic.add(f'<ellipse cx="{cx}" cy="{cy}" rx="64" ry="42" fill="{ic.lg(CHROME, 0, 0, 1, 1)}" fill-opacity="0.6"/>')
    for k in range(10):
        a = math.radians(-60 + k * 28)
        hx, hy = cx + 46 * math.cos(a), cy + 30 * math.sin(a)
        ic.add(f'<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="9" ry="6.5" fill="{ic.lg([(0, "#d8cdb5"), (1, "#fffaf0")])}" stroke="#777" stroke-width="0.8"/>')
    ic.add(f'<ellipse cx="{cx}" cy="{cy}" rx="22" ry="14" fill="{ic.lg(PAPER)}" stroke="#999"/>')
    ic.add(f'<path d="M168,186 L184,200" stroke="{ic.lg(CHROME)}" stroke-width="5" stroke-linecap="round"/>')
    # cornetta
    hs = "M26,62 Q26,34 54,34 L202,34 Q230,34 230,62 L230,84 Q230,92 220,92 L196,92 Q188,92 186,84 L182,64 L74,64 L70,84 Q68,92 60,92 L36,92 Q26,92 26,84 Z"
    ic.soft(f'<path d="{hs}" fill="FILL"/>', 3, 0, 5, 0.45)
    ic.add(f'<path d="{hs}" fill="{ic.lg(RED_B)}"/>')
    ic.gloss('<path d="M34,52 Q38,38 56,38 L200,38 Q218,38 222,52 Q128,44 34,52 Z" fill="FILL"/>', 0.85)


# ------------------------------------------------------------ traliccio radio
def radio_tower(ic):
    ic.shadow(128, 234, 70, 9)
    glow = ic.blur(3)
    for r, op in ((40, 0.9), (68, 0.6), (96, 0.35)):
        for side in (-1, 1):
            a0, a1 = (-40, 40) if side == 1 else (140, 220)
            p0 = (128 + r * math.cos(math.radians(a0)), 52 + r * math.sin(math.radians(a0)))
            p1 = (128 + r * math.cos(math.radians(a1)), 52 + r * math.sin(math.radians(a1)))
            d = f"M{p0[0]:.1f},{p0[1]:.1f} A{r},{r} 0 0 1 {p1[0]:.1f},{p1[1]:.1f}"
            ic.add(f'<path d="{d}" fill="none" stroke="#3fd0ff" stroke-width="8" stroke-linecap="round" opacity="{op*0.5}" filter="{glow}"/>')
            ic.add(f'<path d="{d}" fill="none" stroke="{ic.lg([(0, "#bff3ff"), (1, "#3a9ec8")])}" stroke-width="5" stroke-linecap="round" opacity="{op}"/>')
    steel = ic.lg([(0, "#e9eef0"), (0.5, "#8e979e"), (1, "#4c545a")], 0, 0, 1, 0)
    ic.add(f'<g stroke="{steel}" stroke-width="6" stroke-linecap="round" fill="none">'
           '<path d="M128,56 L84,232 M128,56 L172,232"/></g>')
    ic.add(f'<g stroke="#8e979e" stroke-width="3" stroke-linecap="round" fill="none">'
           + "".join(f'<path d="M{128-(y-56)*0.25:.1f},{y} L{128+(y2-56)*0.25:.1f},{y2} M{128+(y-56)*0.25:.1f},{y} L{128-(y2-56)*0.25:.1f},{y2}"/>' for y, y2 in ((80, 112), (112, 150), (150, 192), (192, 232)))
           + "".join(f'<line x1="{128-(y-56)*0.25:.1f}" y1="{y}" x2="{128+(y-56)*0.25:.1f}" y2="{y}"/>' for y in (80, 112, 150, 192))
           + '</g>')
    ic.add(f'<circle cx="128" cy="50" r="18" fill="#ff3a2a" opacity="0.6" filter="{ic.blur(5)}"/>')
    ic.add(f'<circle cx="128" cy="50" r="11" fill="{ic.rg([(0, "#fff0e8"), (0.4, "#ff4a2a"), (1, "#8a0e00")], 0.4, 0.35, 0.7)}"/>')


# ------------------------------------------------------------ tavolozza
def palette(ic):
    ic.shadow(128, 226, 104, 12, 0.4)
    pal = "M128,40 Q214,36 226,104 Q232,150 196,150 Q168,148 172,176 Q176,210 128,212 Q32,214 28,128 Q26,44 128,40 Z M88,160 m-14,0 a14,11 0 1,0 28,0 a14,11 0 1,0 -28,0"
    ic.soft(f'<path d="{pal}" fill="FILL" fill-rule="evenodd"/>', 4, 0, 6, 0.4)
    ic.add(f'<path d="{pal}" fill-rule="evenodd" fill="{ic.lg([(0, "#e9b57c"), (0.6, "#c48447"), (1, "#8a5428")], 0, 0, 1, 1)}"/>')
    for k in range(7):
        ic.add(f'<path d="M{40+k*6},{80+k*14} Q128,{60+k*16} {210-k*4},{86+k*10}" fill="none" stroke="#7a4a20" stroke-opacity="0.2" stroke-width="1.5"/>')
    for (x, y, c) in ((70, 96, RED_B), (108, 70, YELLOW_E), (152, 66, TEAL_E), (192, 92, NAVY_E), (60, 134, [(0, "#fff"), (1, "#ddd")]), (134, 174, PINK_E)):
        ic.add(f'<ellipse cx="{x}" cy="{y+3}" rx="17" ry="13" fill="#000" opacity="0.25"/>')
        ic.add(f'<path d="M{x-17},{y} Q{x-18},{y-14} {x-2},{y-13} Q{x+18},{y-14} {x+17},{y+1} Q{x+14},{y+13} {x},{y+12} Q{x-16},{y+13} {x-17},{y} Z" fill="{ic.rg(c, 0.4, 0.35, 0.7)}"/>')
        ic.add(f'<ellipse cx="{x-5}" cy="{y-5}" rx="6" ry="3.5" fill="#fff" opacity="0.7"/>')
    # pennello
    ic.add('<g transform="translate(236,30) rotate(128)">')
    ic.add(f'<rect x="0" y="-6" width="120" height="12" rx="6" fill="{ic.lg(WOOD)}"/>')
    ic.add(f'<rect x="116" y="-8" width="26" height="16" rx="2" fill="{ic.lg(CHROME)}"/>')
    ic.add(f'<path d="M142,-8 Q170,-8 178,0 Q170,8 142,8 Z" fill="{ic.lg(RED_B)}"/>')
    ic.add('</g>')


# ------------------------------------------------------------ blocco tipografico
def type_block(ic):
    ic.shadow(132, 230, 96, 11)
    top = "M44,70 L176,52 L222,74 L90,94 Z"
    front = "M44,70 L90,94 L90,226 L44,200 Z"
    side = "M90,94 L222,74 L222,206 L90,226 Z"
    ic.add(f'<path d="{top}" fill="{ic.lg(WOOD_L, 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="{front}" fill="{ic.lg(WOOD, 0, 0, 1, 0)}"/>')
    ic.add(f'<path d="{side}" fill="{ic.lg([(0, "#d9a774"), (1, "#a56b3c")], 0, 0, 1, 1)}"/>')
    for k in range(8):
        ic.add(f'<path d="M{96+k*3},{100+k*16} Q160,{90+k*16} {218},{82+k*16}" fill="none" stroke="#7a4a20" stroke-opacity="0.18" stroke-width="1.5"/>')
    # lettera in rilievo sulla faccia destra
    ap = text_path("Aa", 78, 156, 190)
    m = "matrix(1,-0.15,0,1,0,23)"
    ic.add(f'<path d="{ap}" fill="#3a1a08" opacity="0.45" transform="{m} translate(3,4)"/>')
    ic.add(f'<path d="{ap}" fill="{ic.lg([(0, "#ff8a7a"), (0.5, "#c0392b"), (1, "#6a1008")])}" transform="{m}"/>')
    ic.add(f'<path d="{ap}" fill="none" stroke="#fff" stroke-opacity="0.45" stroke-width="1.2" transform="{m} translate(-1,-1)"/>')


# ------------------------------------------------------------ orologio a raggiera
def starburst_clock(ic):
    ic.shadow(128, 236, 84, 8, 0.35)
    cx, cy = 128, 120
    gold = ic.lg(BRASS, 0, 0, 1, 1)
    for k in range(24):
        a = math.radians(k * 15)
        r = 108 if k % 2 == 0 else 84
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        ic.add(f'<line x1="{cx:.1f}" y1="{cy+3:.1f}" x2="{x:.1f}" y2="{y+3:.1f}" stroke="#000" stroke-opacity="0.25" stroke-width="5"/>')
        ic.add(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{gold}" stroke-width="{4 if k % 2 == 0 else 3}" stroke-linecap="round"/>')
        if k % 2 == 0:
            ic.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{ic.rg(BRASS, 0.35, 0.3, 0.8)}"/>')
    ic.add(f'<circle cx="{cx}" cy="{cy+4}" r="56" fill="#000" opacity="0.35" filter="{ic.blur(3)}"/>')
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="56" fill="{gold}"/>')
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="48" fill="{ic.rg([(0, "#fffef6"), (0.8, "#f2e6c8"), (1, "#c9b588")], 0.45, 0.4, 0.6)}"/>')
    for k in range(12):
        a = math.radians(k * 30)
        x, y = cx + 38 * math.cos(a), cy + 38 * math.sin(a)
        ic.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{3.6 if k % 3 == 0 else 2.2}" fill="#3a2a1a"/>')
    ic.add(f'<line x1="{cx}" y1="{cy}" x2="{cx-4}" y2="{cy-28}" stroke="#2a1a10" stroke-width="5" stroke-linecap="round"/>')
    ic.add(f'<line x1="{cx}" y1="{cy}" x2="{cx+30}" y2="{cy+14}" stroke="#2a1a10" stroke-width="3.5" stroke-linecap="round"/>')
    ic.add(f'<line x1="{cx}" y1="{cy}" x2="{cx-18}" y2="{cy+32}" stroke="#d8453b" stroke-width="1.6"/>')
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="{gold}"/>')
    ic.gloss(f'<ellipse cx="{cx-10}" cy="{cy-22}" rx="34" ry="18" fill="FILL"/>', 0.55)


# ------------------------------------------------------------ televisore
def television(ic):
    ic.shadow(128, 236, 104, 10)
    for x0, x1 in ((48, 36), (208, 220)):
        ic.add(f'<path d="M{x0},200 L{x1},236" stroke="{ic.lg(WOOD)}" stroke-width="9" stroke-linecap="round"/>')
        ic.add(f'<circle cx="{x1}" cy="236" r="4" fill="{ic.lg(BRASS)}"/>')
    # antenne
    for x2, y2 in ((62, 8), (204, 14)):
        ic.add(f'<line x1="128" y1="52" x2="{x2}" y2="{y2}" stroke="{ic.lg(CHROME, 0, 0, 1, 0)}" stroke-width="4" stroke-linecap="round"/>')
        ic.add(f'<circle cx="{x2}" cy="{y2}" r="5" fill="{ic.rg(CHROME, 0.4, 0.4, 0.7)}"/>')
    ic.add(f'<path d="M104,56 Q128,36 152,56 Z" fill="{ic.lg(BLACK_B)}"/>')
    cab = '<rect x="18" y="54" width="220" height="152" rx="20" fill="FILL"/>'
    ic.soft(cab, 4, 0, 5)
    ic.add(cab.replace("FILL", ic.lg(WOOD, 0, 0, 1, 1)))
    for k in range(9):
        ic.add(f'<path d="M22,{66+k*15} Q128,{58+k*16} 234,{70+k*14}" fill="none" stroke="#3a1a08" stroke-opacity="0.15" stroke-width="2"/>')
    ic.gloss('<rect x="22" y="58" width="212" height="40" rx="18" fill="FILL"/>', 0.35)
    ic.add(f'<rect x="32" y="68" width="140" height="124" rx="30" fill="{ic.lg(BRASS, 0, 0, 1, 1)}"/>')
    ic.add(f'<rect x="40" y="76" width="124" height="108" rx="26" fill="{ic.rg([(0, "#9cc2b4"), (0.55, "#4a6e64"), (1, "#1a2a26")], 0.45, 0.4, 0.65)}"/>')
    ic.gloss('<path d="M48,90 Q100,72 156,88 L152,116 Q100,104 46,124 Z" fill="FILL"/>', 0.5)
    ic.add(f'<rect x="184" y="72" width="40" height="72" rx="6" fill="{ic.lg([(0, "#e9dcc0"), (1, "#b9a682")])}"/>')
    for y in range(78, 140, 7):
        ic.add(f'<rect x="188" y="{y}" width="32" height="3" rx="1.5" fill="#6a5434"/>')
    ic.knob(196, 168, 10, CREAM_B)
    ic.knob(216, 168, 10, CREAM_B)


# ------------------------------------------------------------ razzo
def rocket(ic):
    ic.shadow(116, 238, 60, 8, 0.3)
    ic.add('<g transform="rotate(38 128 128)">')
    ic.add(f'<path d="M100,196 Q128,276 156,196 Z" fill="#ff8a2a" filter="{ic.blur(4)}" opacity="0.9"/>')
    ic.add(f'<path d="M106,194 Q128,262 150,194 Z" fill="{ic.lg([(0, "#fff8c0"), (0.5, "#ffc040"), (1, "#ff5a1a", 0)])}"/>')
    for s in (-1, 1):
        fin = f"M{128+s*28},140 L{128+s*64},206 Q{128+s*60},212 {128+s*50},208 L{128+s*26},192 Z"
        ic.add(f'<path d="{fin}" fill="{ic.lg(RED_B, 0, 0, 1, 1)}"/>')
    body = "M128,14 Q176,70 162,196 L94,196 Q80,70 128,14 Z"
    ic.soft(f'<path d="{body}" fill="FILL"/>', 3, 3, 4, 0.35)
    ic.add(f'<path d="{body}" fill="{ic.lg(CHROME, 0, 0, 1, 0)}"/>')
    ic.add(f'<path d="M128,14 Q150,38 160,62 L96,62 Q106,38 128,14 Z" fill="{ic.lg(RED_B, 0, 0, 1, 0)}"/>')
    ic.add(f'<rect x="92" y="186" width="72" height="12" rx="4" fill="{ic.lg(CHROME_V)}"/>')
    ic.add(f'<circle cx="128" cy="112" r="24" fill="{ic.lg(BRASS, 0, 0, 1, 1)}"/>')
    ic.add(f'<circle cx="128" cy="112" r="17" fill="{ic.rg([(0, "#d9fbff"), (0.5, "#4ab3c8"), (1, "#0f3a4a")], 0.35, 0.3, 0.8)}"/>')
    ic.add(f'<ellipse cx="122" cy="105" rx="7" ry="4" fill="#fff" opacity="0.8"/>')
    ic.add(f'<path d="{"M128,150 L128,200"}" stroke="{ic.lg(RED_B, 0, 0, 1, 0)}" stroke-width="10"/>')
    ic.add('</g>')
    for (x, y, r) in ((40, 50, 8), (210, 200, 6), (60, 180, 5), (200, 40, 4)):
        ic.add(f'<path d="M{x},{y-r} Q{x},{y} {x+r},{y} Q{x},{y} {x},{y+r} Q{x},{y} {x-r},{y} Q{x},{y} {x},{y-r} Z" fill="#f5c84a"/>')


# ------------------------------------------------------------ insegna a stella (benvenuto)
def googie_star(ic, arrow=False):
    ic.shadow(128, 234, 80, 9)
    ic.soft(f'<polygon points="{star_pts(128, 122, 108, 50, 8)}" fill="FILL"/>', 5, 0, 6)
    ic.add(f'<polygon points="{star_pts(128, 122, 108, 50, 8)}" fill="{ic.lg(CHROME, 0, 0, 1, 1)}"/>')
    ic.add(f'<polygon points="{star_pts(128, 122, 96, 46, 8)}" fill="{ic.lg(YELLOW_E, 0, 0, 1, 1)}"/>')
    for k in range(16):
        a = math.pi * k / 8 - math.pi / 2
        r = 96 if k % 2 == 0 else 46
        ic.add(f'<line x1="128" y1="122" x2="{128 + r*math.cos(a):.1f}" y2="{122 + r*math.sin(a):.1f}" stroke="#a86a10" stroke-opacity="0.35"/>')
    ic.add(f'<circle cx="128" cy="122" r="36" fill="{ic.lg(CHROME, 0, 0, 1, 1)}"/>')
    ic.add(f'<circle cx="128" cy="122" r="30" fill="{ic.rg(TEAL_E, 0.38, 0.32, 0.75)}"/>')
    if arrow:
        ic.add('<path d="M128,98 L148,122 L136,122 L136,146 L120,146 L120,122 L108,122 Z" fill="#fffaf0"/>')
    else:
        ic.add(f'<polygon points="{star_pts(128, 124, 18, 8, 5)}" fill="#fffaf0"/>')
    ic.add(f'<ellipse cx="120" cy="108" rx="14" ry="7" fill="#fff" opacity="0.55"/>')


# ------------------------------------------------------------ valigia
def suitcase(ic):
    ic.shadow(128, 232, 108, 10)
    ic.add(f'<path d="M96,62 L96,40 Q96,30 106,30 L150,30 Q160,30 160,40 L160,62" fill="none" stroke="{ic.lg([(0, "#7a4a24"), (1, "#3a200c")])}" stroke-width="10"/>')
    for x in (96, 160):
        ic.add(f'<rect x="{x-7}" y="54" width="14" height="14" rx="2" fill="{ic.lg(BRASS)}"/>')
    body = '<rect x="18" y="62" width="220" height="160" rx="16" fill="FILL"/>'
    ic.soft(body, 4, 0, 5)
    ic.add(body.replace("FILL", ic.lg([(0, "#dba873"), (0.5, "#b47a46"), (1, "#7a4a24")])))
    ic.add(f'<rect x="18" y="104" width="220" height="10" fill="#5a3418" opacity="0.6"/>')
    for (x, y, sx, sy) in ((18, 62, 1, 1), (238, 62, -1, 1), (18, 222, 1, -1), (238, 222, -1, -1)):
        ic.add(f'<path d="M{x},{y+sy*34} L{x},{y+sy*14} Q{x},{y} {x+sx*14},{y} L{x+sx*34},{y} Z" fill="{ic.lg([(0, "#5a2e10"), (1, "#2a1406")])}"/>')
    for x in (64, 192):
        ic.add(f'<rect x="{x-12}" y="98" width="24" height="22" rx="3" fill="{ic.lg(BRASS, 0, 0, 1, 1)}"/>')
    # etichette di viaggio
    ic.add('<g transform="rotate(-12 86 168)">'
           f'<circle cx="86" cy="168" r="30" fill="{ic.lg(TEAL_E)}"/><circle cx="86" cy="168" r="24" fill="none" stroke="#fff" stroke-width="2"/>'
           f'<polygon points="{star_pts(86, 168, 14, 6, 5)}" fill="#fff6d0"/></g>')
    ic.add('<g transform="rotate(8 176 172)">'
           f'<rect x="146" y="146" width="62" height="44" rx="4" fill="{ic.lg(CORAL_E)}"/><rect x="152" y="152" width="50" height="32" fill="none" stroke="#fff" stroke-width="2"/>'
           f'<path d="M156,178 L170,160 L180,172 L186,166 L198,178 Z" fill="#fff6d0"/></g>')
    ic.gloss('<rect x="22" y="66" width="212" height="34" rx="12" fill="FILL"/>', 0.4)


# ------------------------------------------------------------ chiave
def skeleton_key(ic):
    ic.shadow(128, 222, 96, 10, 0.35)
    ic.add('<g transform="rotate(-38 128 128)">')
    key = ("M20,128 m-0,0 a42,42 0 1,0 84,0 a42,42 0 1,0 -84,0 Z M42,128 a20,20 0 1,0 40,0 a20,20 0 1,0 -40,0 Z"
           " M100,120 L228,120 L228,136 L218,136 L218,166 L200,166 L200,150 L188,150 L188,170 L170,170 L170,136 L100,136 Z")
    ic.soft(f'<path d="{key}" fill="FILL" fill-rule="evenodd"/>', 3, 2, 6, 0.4)
    ic.add(f'<path d="{key}" fill-rule="evenodd" fill="{ic.lg(BRASS, 0, 0, 0, 1)}" stroke="#6a4a12" stroke-width="1.2"/>')
    ic.add('<rect x="106" y="122" width="118" height="4" rx="2" fill="#fff" opacity="0.6"/>')
    ic.add(f'<path d="M30,110 A38,38 0 0 1 84,92" fill="none" stroke="#fff" stroke-opacity="0.65" stroke-width="5" stroke-linecap="round"/>')
    ic.add('</g>')


# ------------------------------------------------------------ blocchetto appunti
def notepad(ic):
    ic.shadow(128, 232, 94, 10)
    pad = "M36,40 L220,40 L220,190 Q190,198 180,228 L36,228 Z"
    ic.soft(f'<path d="{pad}" fill="FILL"/>', 4, 0, 5)
    ic.add(f'<path d="{pad}" fill="{ic.lg([(0, "#fff6b8"), (1, "#f1d65a")])}"/>')
    ic.add(f'<path d="M220,190 Q190,198 180,228 Q186,204 220,190 Z" fill="{ic.lg([(0, "#d9b630"), (1, "#fff1a0")], 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="M220,190 Q196,186 180,228 Q192,202 220,190 Z" fill="#c9a420" opacity="0.6"/>')
    for y in range(76, 220, 18):
        ic.add(f'<line x1="36" y1="{y}" x2="{220 if y < 186 else 180}" y2="{y}" stroke="#7fb6d6" stroke-width="1.5"/>')
    ic.add('<line x1="62" y1="40" x2="62" y2="228" stroke="#e57373" stroke-width="1.5"/>')
    for y, w in ((70, 120), (88, 96), (106, 132), (124, 70)):
        ic.add(f'<path d="M74,{y} q10,-6 20,0 t20,0 t20,0 t20,0 t20,0 t20,0" fill="none" stroke="#2a3a6a" stroke-width="2.2" stroke-dasharray="{w} 400"/>')
    ic.add(f'<circle cx="128" cy="44" r="14" fill="#000" opacity="0.3" transform="translate(2,4)"/>')
    ic.add(f'<circle cx="128" cy="42" r="14" fill="{ic.rg(RED_B, 0.35, 0.3, 0.8)}"/>')
    ic.add('<ellipse cx="123" cy="36" rx="5" ry="3" fill="#fff" opacity="0.8"/>')


# ------------------------------------------------------------ scatola di cartone
def cardboard_box(ic):
    ic.shadow(128, 234, 104, 10)
    left = "M24,96 L120,126 L120,236 L24,204 Z"
    right = "M120,126 L232,94 L232,204 L120,236 Z"
    ic.add(f'<path d="M24,96 L136,64 L232,94 L120,126 Z" fill="#5a3a1e"/>')
    ic.add(f'<path d="M24,96 L-2,60 L100,32 L136,64 Z" fill="{ic.lg([(0, "#e2b57c"), (1, "#c08850")], 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="M232,94 L254,58 L160,30 L136,64 Z" fill="{ic.lg([(0, "#d4a46c"), (1, "#a8733e")], 1, 0, 0, 1)}"/>')
    ic.add(f'<path d="{left}" fill="{ic.lg([(0, "#d8a86e"), (1, "#a8733e")], 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="{right}" fill="{ic.lg([(0, "#c48e56"), (1, "#8a5a2c")], 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="M24,96 L-2,132 L96,164 L120,126 Z" fill="{ic.lg([(0, "#e8bd86"), (1, "#c99560")], 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="M232,94 L254,130 L144,162 L120,126 Z" fill="{ic.lg([(0, "#d2a06a"), (1, "#a87440")], 1, 0, 0, 1)}"/>')
    ic.add(f'<path d="M158,152 L210,138 L210,186 L158,200 Z" fill="#fff4dc" opacity="0.9"/>')
    ic.add(f'<polygon points="{star_pts(184, 170, 14, 6, 5)}" fill="#d8453b"/>')
    ic.add(f'<path d="M60,186 L84,194" stroke="#5a3a1e" stroke-width="3" opacity="0.5"/>')


# ------------------------------------------------------------ cammei (utenti)
def cameos(ic):
    ic.shadow(128, 232, 104, 10)
    def cameo(cx, cy, s, bg):
        ic.add(f'<g transform="translate({cx},{cy}) scale({s})">')
        ic.soft('<ellipse cx="0" cy="0" rx="58" ry="74" fill="FILL"/>', 4, 0, 5)
        ic.add(f'<ellipse cx="0" cy="0" rx="58" ry="74" fill="{ic.lg(BRASS, 0, 0, 1, 1)}"/>')
        ic.add(f'<ellipse cx="0" cy="0" rx="48" ry="64" fill="{ic.rg(bg, 0.4, 0.35, 0.8)}"/>')
        clip = ic.clip('<ellipse cx="0" cy="0" rx="48" ry="64"/>')
        ic.add(f'<g clip-path="{clip}" fill="{ic.lg([(0, "#fffaf0"), (1, "#e6d8b8")])}">'
               '<path d="M-6,-46 Q20,-48 22,-22 Q22,-10 18,-4 L24,6 L16,8 Q18,20 4,22 L4,32 Q36,36 44,70 L-44,70 Q-40,36 -12,30 Q-16,18 -20,6 Q-30,-14 -22,-34 Q-16,-46 -6,-46 Z"/></g>')
        ic.gloss('<ellipse cx="-12" cy="-30" rx="28" ry="20" fill="FILL"/>', 0.35)
        ic.add('</g>')
    cameo(168, 104, 0.85, TEAL_E)
    cameo(96, 136, 1.0, CORAL_E)


# ------------------------------------------------------------ salvagente
def life_ring(ic):
    ic.shadow(128, 234, 90, 10)
    cx, cy, R, r = 128, 124, 100, 46
    ring = f"M{cx-R},{cy} a{R},{R} 0 1,0 {2*R},0 a{R},{R} 0 1,0 {-2*R},0 Z M{cx-r},{cy} a{r},{r} 0 1,0 {2*r},0 a{r},{r} 0 1,0 {-2*r},0 Z"
    ic.soft(f'<path d="{ring}" fill="FILL" fill-rule="evenodd"/>', 5, 0, 6)
    ic.add(f'<path d="{ring}" fill-rule="evenodd" fill="#fbf6ea"/>')
    clip = ic.clip(f'<path d="{ring}" fill-rule="evenodd" clip-rule="evenodd"/>')
    segs = "".join(f'<path d="M{cx},{cy} L{cx+150*math.cos(math.radians(a)):.1f},{cy+150*math.sin(math.radians(a)):.1f} A150,150 0 0 1 {cx+150*math.cos(math.radians(a+45)):.1f},{cy+150*math.sin(math.radians(a+45)):.1f} Z"/>' for a in (-112, -22, 68, 158))
    ic.add(f'<g clip-path="{clip}"><g fill="#d8392b">{segs}</g>')
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="{(R+r)/2}" fill="none" stroke="{ic.rg([(0, "#fff", 0.0), (0.62, "#fff", 0.0), (0.7, "#fff", 0.55), (0.8, "#000", 0), (0.98, "#000", 0.4)], 0.5, 0.5, 0.5)}" stroke-width="{R-r}"/>')
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{ic.rg([(0.4, "#000", 0.35), (0.5, "#000", 0), (0.85, "#000", 0), (1, "#000", 0.4)], 0.5, 0.5, 0.5)}"/>')
    ic.add(f'<ellipse cx="{cx-40}" cy="{cy-62}" rx="34" ry="14" fill="#fff" opacity="0.6" transform="rotate(-30 {cx-40} {cy-62})"/></g>')
    # corda
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="{(R+r)/2+2}" fill="none" stroke="#e8d9a8" stroke-width="5" stroke-dasharray="22 50" stroke-dashoffset="10"/>')


# ------------------------------------------------------------ hard disk
def hard_drive(ic):
    ic.shadow(128, 214, 110, 14)
    top = "M24,104 L150,72 L234,110 L108,146 Z"
    ic.add(f'<path d="M24,104 L108,146 L108,192 L24,150 Z" fill="{ic.lg([(0, "#8e979e"), (1, "#4c545a")])}"/>')
    ic.add(f'<path d="M108,146 L234,110 L234,156 L108,192 Z" fill="{ic.lg([(0, "#c3c9cd"), (1, "#6c757c")])}"/>')
    ic.add(f'<path d="{top}" fill="{ic.lg(CHROME, 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="M62,104 L146,82 L194,104 L110,128 Z" fill="{ic.lg([(0, "#fffaf0"), (1, "#e6d8b8")], 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="M86,104 L144,90 L162,98 L104,113 Z" fill="#d8453b"/>')
    for (x, y) in ((40, 104), (150, 78), (220, 110), (108, 138)):
        ic.add(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3" fill="{ic.lg(CHROME_V)}" stroke="#555" stroke-width="0.6"/>')
    for k in range(6):
        x = 124 + k * 10
        ic.add(f'<path d="M{x},{160 - k*2.8:.1f} L{x},{174 - k*2.8:.1f}" stroke="#333" stroke-width="3" stroke-linecap="round"/>')
    ic.add(f'<circle cx="214" cy="140" r="5" fill="{ic.rg([(0, "#eaffd0"), (0.5, "#6ad02a"), (1, "#1a5a00")], 0.4, 0.4, 0.6)}"/>')


# ------------------------------------------------------------ clessidra
def hourglass(ic):
    ic.shadow(128, 236, 72, 9)
    glass = "M74,40 L182,40 Q182,100 138,128 Q182,156 182,216 L74,216 Q74,156 118,128 Q74,100 74,40 Z"
    ic.add(f'<path d="{glass}" fill="{ic.lg([(0, "#dff3ff", 0.6), (0.5, "#a8d0e6", 0.35), (1, "#dff3ff", 0.6)], 0, 0, 1, 0)}"/>')
    ic.add(f'<path d="M92,72 L164,72 Q154,106 128,120 Q102,106 92,72 Z" fill="{ic.lg([(0, "#f8d79a"), (1, "#d9a050")])}"/>')
    ic.add('<rect x="126" y="120" width="4" height="60" fill="#e8b870"/>')
    ic.add(f'<path d="M82,212 Q96,170 128,168 Q160,170 174,212 Z" fill="{ic.lg([(0, "#f8d79a"), (1, "#c98a40")])}"/>')
    ic.add(f'<path d="{glass}" fill="none" stroke="#fff" stroke-opacity="0.8" stroke-width="2"/>')
    ic.gloss('<path d="M84,46 Q86,90 112,116 Q94,92 92,46 Z" fill="FILL"/>', 0.9)
    ic.gloss('<path d="M84,210 Q86,170 108,146 Q94,170 92,210 Z" fill="FILL"/>', 0.7)
    for x in (66, 190):
        ic.add(f'<rect x="{x-5}" y="34" width="10" height="190" rx="5" fill="{ic.lg(WOOD, 0, 0, 1, 0)}"/>')
    for y in (22, 216):
        ic.add(f'<rect x="48" y="{y}" width="160" height="20" rx="6" fill="{ic.lg(WOOD)}"/>')
        ic.add(f'<rect x="52" y="{y+2}" width="152" height="5" rx="2.5" fill="#fff" opacity="0.3"/>')


# ------------------------------------------------------------ quaderno a spirale (log)
def ledger(ic):
    ic.shadow(132, 234, 86, 9)
    ic.soft('<rect x="52" y="26" width="168" height="204" rx="6" fill="FILL"/>', 4, 0, 5)
    ic.add(f'<rect x="52" y="26" width="168" height="204" rx="6" fill="{ic.lg(PAPER, 0, 0, 1, 1)}" stroke="#c8bfa8"/>')
    ic.add('<rect x="52" y="26" width="168" height="30" fill="#2f4b6e" opacity="0.15"/>')
    for i, y in enumerate(range(68, 222, 16)):
        ic.add(f'<line x1="70" y1="{y}" x2="206" y2="{y}" stroke="#7fb6d6" stroke-width="1.2"/>')
        ic.add(f'<rect x="80" y="{y-9}" width="{[96,70,110,60,88,104,50,92,76,40][i%10]}" height="4" rx="2" fill="#3a3a5a" opacity="0.6"/>')
    ic.add('<line x1="74" y1="26" x2="74" y2="230" stroke="#e57373" stroke-width="1.5"/>')
    for y in range(40, 224, 18):
        ic.add(f'<circle cx="60" cy="{y}" r="5" fill="#333"/>')
        ic.add(f'<path d="M60,{y} Q36,{y-2} 40,{y-12} Q48,{y-16} 62,{y-6}" fill="none" stroke="{ic.lg(CHROME, 0, 0, 1, 0)}" stroke-width="4" stroke-linecap="round"/>')


# ------------------------------------------------------------ ventaglio colori (temi)
def swatch_fan(ic):
    ic.shadow(128, 232, 90, 10)
    colors = [NAVY_E, TEAL_E, YELLOW_E, CORAL_E, RED_B, PINK_E]
    for i, c in enumerate(colors):
        rot = -50 + i * 20
        ic.add(f'<g transform="rotate({rot} 128 210)">')
        card = '<rect x="104" y="26" width="48" height="196" rx="10" fill="FILL"/>'
        ic.soft(card, 3, 2, 3, 0.35)
        ic.add(card.replace("FILL", ic.lg([(0, "#fffdf6"), (1, "#e4dcc8")], 0, 0, 1, 0)))
        ic.add(f'<rect x="110" y="32" width="36" height="110" rx="6" fill="{ic.lg(c, 0, 0, 1, 1)}"/>')
        ic.add('<rect x="110" y="150" width="28" height="4" rx="2" fill="#999"/>')
        ic.add('</g>')
    ic.add(f'<circle cx="128" cy="210" r="10" fill="{ic.rg(BRASS, 0.35, 0.3, 0.8)}"/>')


# ------------------------------------------------------------ radio a valvole
def tube_radio(ic):
    ic.shadow(128, 232, 108, 11)
    body = "M18,92 Q18,30 128,28 Q238,30 238,92 L238,206 Q238,222 222,222 L34,222 Q18,222 18,206 Z"
    ic.soft(f'<path d="{body}" fill="FILL"/>', 4, 0, 5)
    ic.add(f'<path d="{body}" fill="{ic.lg([(0, "#f58a7a"), (0.35, "#c0392b"), (1, "#5a0f0a")])}"/>')
    ic.gloss('<path d="M30,86 Q32,38 128,36 Q224,38 226,86 Q128,62 30,86 Z" fill="FILL"/>', 0.7)
    # quadrante
    ic.add(f'<path d="M44,118 Q44,72 128,70 Q212,72 212,118 Z" fill="{ic.lg(BRASS, 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="M52,114 Q52,80 128,78 Q204,80 204,114 Z" fill="{ic.lg([(0, "#fff4d0"), (1, "#e9c97a")])}"/>')
    for k in range(13):
        a = math.radians(200 + k * 11.6)
        x1, y1 = 128 + 70 * math.cos(a), 128 + 46 * math.sin(a)
        x2, y2 = 128 + 62 * math.cos(a), 128 + 40 * math.sin(a)
        ic.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#5a3a10" stroke-width="1.6"/>')
    ic.add('<line x1="128" y1="114" x2="150" y2="82" stroke="#c0392b" stroke-width="2.4"/>')
    # griglia
    ic.add(f'<rect x="44" y="128" width="168" height="62" rx="8" fill="{ic.lg([(0, "#e9dcc0"), (1, "#b9a682")])}"/>')
    for y in range(134, 186, 8):
        ic.add(f'<rect x="48" y="{y}" width="160" height="4" rx="2" fill="{ic.lg(CHROME, 0, 0, 1, 0)}"/>')
    ic.knob(66, 204, 12, CREAM_B)
    ic.knob(190, 204, 12, CREAM_B)


# ------------------------------------------------------------ pulsante di accensione
def power_button(ic):
    ic.shadow(128, 228, 84, 10)
    ic.add(f'<circle cx="128" cy="124" r="100" fill="#000" opacity="0.35" filter="{ic.blur(4)}" transform="translate(0,5)"/>')
    ic.add(f'<circle cx="128" cy="124" r="100" fill="{ic.lg(CHROME, 0, 0, 1, 1)}"/>')
    ic.add(f'<circle cx="128" cy="124" r="86" fill="{ic.lg(CHROME, 1, 1, 0, 0)}"/>')
    ic.add(f'<circle cx="128" cy="124" r="76" fill="{ic.rg(RED_B, 0.4, 0.32, 0.75)}"/>')
    sym = '<path d="M98,92 A44,44 0 1 0 158,92" fill="none" stroke-width="14" stroke-linecap="round"/><line x1="128" y1="70" x2="128" y2="120" stroke-width="14" stroke-linecap="round"/>'
    ic.add(f'<g stroke="#5a0a04" opacity="0.6" transform="translate(0,2)">{sym}</g><g stroke="#fff4ea">{sym}</g>')
    ic.gloss('<ellipse cx="128" cy="84" rx="58" ry="32" fill="FILL"/>', 0.6)


# ------------------------------------------------------------ atomo (menu)
def atom_menu(ic):
    ic.shadow(128, 232, 80, 9, 0.35)
    cx, cy = 128, 122
    for rot in (0, 60, 120):
        ic.add(f'<ellipse cx="{cx}" cy="{cy+3}" rx="104" ry="34" fill="none" stroke="#000" stroke-opacity="0.25" stroke-width="9" transform="rotate({rot} {cx} {cy})"/>')
        ic.add(f'<ellipse cx="{cx}" cy="{cy}" rx="104" ry="34" fill="none" stroke="{ic.lg(CHROME, 0, 0, 1, 1)}" stroke-width="8" transform="rotate({rot} {cx} {cy})"/>')
        a = math.radians(rot)
        ex, ey = cx + 104 * math.cos(a), cy + 104 * math.sin(a)
        ic.add(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="12" fill="{ic.rg(TEAL_E, 0.35, 0.3, 0.8)}"/>')
    ic.add(f'<circle cx="{cx}" cy="{cy}" r="32" fill="{ic.rg(RED_B, 0.38, 0.32, 0.75)}"/>')
    ic.add(f'<ellipse cx="{cx-9}" cy="{cy-13}" rx="13" ry="7" fill="#fff" opacity="0.65"/>')


# ------------------------------------------------------------ valvola termoionica (driver)
def vacuum_tube(ic):
    ic.shadow(128, 236, 60, 8)
    for x in (100, 116, 140, 156):
        ic.add(f'<rect x="{x-2.5}" y="206" width="5" height="26" fill="{ic.lg(CHROME, 0, 0, 1, 0)}"/>')
    ic.add(f'<rect x="78" y="176" width="100" height="36" rx="8" fill="{ic.lg(BLACK_B, 0, 0, 1, 0)}"/>')
    ic.add(f'<ellipse cx="128" cy="140" rx="40" ry="40" fill="#ff7a1a" opacity="0.55" filter="{ic.blur(10)}"/>')
    ic.add(f'<path d="M84,178 L84,70 Q84,22 128,18 Q172,22 172,70 L172,178 Z" fill="{ic.lg([(0, "#cfe8f0", 0.45), (0.5, "#9cc6d6", 0.15), (1, "#cfe8f0", 0.45)], 0, 0, 1, 0)}"/>')
    ic.add(f'<rect x="104" y="80" width="48" height="84" fill="{ic.lg([(0, "#9aa3aa"), (0.5, "#5a646a"), (1, "#3a4246")], 0, 0, 1, 0)}"/>')
    ic.add(f'<rect x="112" y="88" width="32" height="68" fill="#2a2f33"/>')
    ic.add(f'<rect x="120" y="96" width="16" height="52" fill="#ffb040" filter="{ic.blur(3)}"/><rect x="124" y="98" width="8" height="48" fill="#fff0c0"/>')
    for y in (80, 164):
        ic.add(f'<rect x="96" y="{y-2}" width="64" height="4" fill="#8e979e"/>')
    ic.add(f'<path d="M100,40 Q128,24 156,40 L156,56 Q128,44 100,56 Z" fill="{ic.lg(CHROME, 0, 0, 1, 1)}" opacity="0.8"/>')
    ic.add(f'<path d="M84,178 L84,70 Q84,22 128,18 Q172,22 172,70 L172,178" fill="none" stroke="#fff" stroke-opacity="0.7" stroke-width="2"/>')
    ic.gloss('<path d="M92,170 L92,70 Q94,34 118,26 Q100,44 100,72 L100,170 Z" fill="FILL"/>', 0.9)


# ------------------------------------------------------------ ventilatore? scanner semplificato
def flatbed(ic):
    ic.shadow(128, 226, 110, 10)
    ic.add(f'<path d="M30,108 L72,40 L226,40 L226,108 Z" fill="{ic.lg([(0, "#dfe3e0"), (1, "#8f9996")])}"/>')
    ic.add(f'<path d="M44,104 L80,48 L216,48 L216,104 Z" fill="#2a2f33"/>')
    ic.add(f'<rect x="40" y="96" width="176" height="8" fill="#7affc0" filter="{ic.blur(3)}"/>')
    body = '<rect x="18" y="104" width="220" height="104" rx="12" fill="FILL"/>'
    ic.soft(body, 4, 0, 5)
    ic.add(body.replace("FILL", ic.lg(CREAM_B)))
    ic.gloss('<rect x="22" y="108" width="212" height="24" rx="10" fill="FILL"/>', 0.6)
    ic.add(f'<rect x="40" y="150" width="140" height="10" rx="5" fill="#2a2f33"/>')
    ic.add(f'<circle cx="206" cy="176" r="8" fill="{ic.rg([(0, "#eaffd0"), (0.5, "#6ad02a"), (1, "#1a5a00")], 0.4, 0.4, 0.6)}"/>')


# ------------------------------------------------------------ calcolatrice meccanica a tastiera completa
SAGE = [(0, "#c9dccf"), (0.5, "#9fbaa8"), (1, "#6f8c7a")]
SAGE_D = [(0, "#9fb8a8"), (1, "#5c7666")]


def _hammertone(ic, shape, seed=5):
    i = ic._id("ht")
    ic.defs.append(f'<filter id="{i}" x="0" y="0" width="100%" height="100%">'
                   f'<feTurbulence type="fractalNoise" baseFrequency="0.35" numOctaves="2" seed="{seed}"/>'
                   '<feColorMatrix values="0 0 0 0 0.2  0 0 0 0 0.3  0 0 0 0 0.25  0 0 0 1.3 -0.5"/></filter>')
    clip = ic.clip(shape.replace("FILL", "#000"))
    ic.add(f'<g clip-path="{clip}" opacity="0.35"><rect width="256" height="256" filter="url(#{i})"/></g>')


def _quad(p, u, v):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p  # TL, TR, BR, BL
    tx, ty = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
    bx, by = x3 + (x2 - x3) * u, y3 + (y2 - y3) * u
    return tx + (bx - tx) * v, ty + (by - ty) * v


def calculator_full(ic):
    ic.shadow(132, 236, 116, 12, 0.5)
    # blocco posteriore che regge il carrello
    rear = "M40,96 L236,78 L236,116 L194,96 L24,106 Z"
    ic.add(f'<path d="{rear}" fill="{ic.lg(SAGE_D)}"/>')
    # fianco destro
    side = "M194,96 L236,116 L238,214 L202,228 Z"
    ic.add(f'<path d="{side}" fill="{ic.lg(SAGE_D, 0, 0, 1, 0)}"/>')
    _hammertone(ic, f'<path d="{side}" fill="FILL"/>', 9)
    # frontale basso con targhetta
    lip = "M28,222 L202,206 L202,228 L30,244 Z"
    ic.add(f'<path d="{lip}" fill="{ic.lg(SAGE_D)}"/>')
    ic.add(f'<path d="M94,226 L140,222 L140,232 L94,236 Z" fill="{ic.lg(CHROME, 0, 0, 1, 0)}"/>')
    # piano tastiera
    deck_pts = [(24, 106), (194, 94), (202, 206), (28, 222)]
    deck = "M" + " L".join(f"{x},{y}" for x, y in deck_pts) + " Z"
    ic.soft(f'<path d="{deck}" fill="FILL"/>', 3, 0, 3, 0.3)
    ic.add(f'<path d="{deck}" fill="{ic.lg(SAGE, 0, 0, 1, 1)}"/>')
    _hammertone(ic, f'<path d="{deck}" fill="FILL"/>', 3)
    ic.add(f'<path d="{deck}" fill="none" stroke="#e8f2ea" stroke-opacity="0.6" stroke-width="1.5"/>')
    # placca interna scura dove escono i tasti
    inner = [_quad(deck_pts, u, v) for u, v in ((0.06, 0.05), (0.92, 0.05), (0.92, 0.93), (0.06, 0.93))]
    ic.add('<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in inner) + f' Z" fill="{ic.lg([(0, "#7d9686"), (1, "#56705f")])}"/>')
    # tasti
    cols, rows = 8, 8
    for r in range(rows):
        for c in range(cols):
            u = 0.12 + c * (0.74 / (cols - 1))
            v = 0.12 + r * (0.76 / (rows - 1))
            x, y = _quad(deck_pts, u, v)
            rr = 5.6 + r * 0.25
            if r == rows - 1:
                face = RED_B
            elif (c // 3) % 2 == 0:
                face = [(0, "#fffaf0"), (0.6, "#efe4c8"), (1, "#bfae88")]
            else:
                face = [(0, "#6a6a6a"), (0.5, "#222"), (1, "#000")]
            ic.add(f'<ellipse cx="{x+1:.1f}" cy="{y+2.6:.1f}" rx="{rr:.1f}" ry="{rr*0.9:.1f}" fill="#1a2a20" opacity="0.45"/>')
            ic.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="{ic.rg(face, 0.4, 0.3, 0.75)}"/>')
            if r < rows - 1:
                dot = "#222" if (c // 3) % 2 == 0 else "#f2ead6"
                ic.add(f'<rect x="{x-1.4:.1f}" y="{y-2:.1f}" width="2.8" height="4" rx="1" fill="{dot}" opacity="0.8"/>')
    # grande tasto rosso
    bx, by = _quad(deck_pts, 0.95, 0.9)
    ic.add(f'<circle cx="{bx+1:.1f}" cy="{by+3:.1f}" r="11" fill="#1a2a20" opacity="0.45"/>')
    ic.add(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="11" fill="{ic.rg(RED_B, 0.38, 0.3, 0.75)}"/>')
    ic.add(f'<ellipse cx="{bx-3:.1f}" cy="{by-4:.1f}" rx="5" ry="3" fill="#fff" opacity="0.6"/>')
    # carrello superiore
    ic.add('<g transform="translate(0,10)">')
    top = "M60,50 L244,34 L238,26 L56,42 Z"
    front = "M60,50 L244,34 L246,74 L62,92 Z"
    ic.soft(f'<path d="{front}" fill="FILL"/>', 3, 0, 5, 0.45)
    ic.add(f'<path d="{top}" fill="{ic.lg([(0, "#d9e8dd"), (1, "#a9c2b1")])}"/>')
    ic.add(f'<path d="{front}" fill="{ic.lg(SAGE)}"/>')
    _hammertone(ic, f'<path d="{front}" fill="FILL"/>', 13)
    ic.add(f'<line x1="60" y1="51" x2="244" y2="35" stroke="#eef6f0" stroke-opacity="0.8" stroke-width="1.5"/>')
    for row, (t0, n, y0) in enumerate(((0.06, 16, 58), (0.45, 8, 50))):
        for k in range(n):
            t = t0 + k * (0.88 - t0) / (n - 1 if n > 1 else 1) if row == 0 else t0 + k * 0.06
            x = 60 + (244 - 60) * t
            y = y0 + (34 - 50) * t + (0 if row == 0 else 0) + (14 if row == 0 else 0)
            ic.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="7" height="7" fill="#1d2622"/><rect x="{x+2.2:.1f}" y="{y+1.6:.1f}" width="2.6" height="3.8" fill="#f2f2e8"/>')
    ic.add(f'<line x1="68" y1="{86}" x2="236" y2="{71}" stroke="#2b3a32" stroke-width="2"/>')
    # manovella del carrello
    ic.add(f'<rect x="243" y="50" width="8" height="14" fill="{ic.lg(CHROME, 0, 0, 1, 0)}"/>')
    ic.add(f'<path d="M246,62 L254,72" stroke="{ic.lg(CHROME)}" stroke-width="4" stroke-linecap="round"/>')
    ic.add(f'<rect x="240" y="70" width="16" height="8" rx="4" fill="{ic.lg(BLACK_B)}" transform="rotate(20 248 74)"/>')
    ic.add('</g>')
    # manovella laterale
    ic.add(f'<ellipse cx="219" cy="170" rx="13" ry="18" fill="{ic.lg(SAGE)}" stroke="#4d6656" stroke-width="1.2"/>')
    ic.add(f'<ellipse cx="221" cy="170" rx="8" ry="11" fill="{ic.lg(CHROME, 0, 0, 1, 1)}"/>')
    ic.add(f'<path d="M222,172 L236,198" stroke="{ic.lg(CHROME, 0, 0, 1, 0)}" stroke-width="5" stroke-linecap="round"/>')
    ic.add(f'<path d="M232,190 Q236,186 244,204 Q248,216 242,220 Q236,222 230,208 Z" fill="{ic.lg(BLACK_B, 0, 0, 1, 0)}"/>')
    ic.add(f'<path d="M236,194 Q240,200 242,212" stroke="#fff" stroke-opacity="0.45" stroke-width="1.5" fill="none"/>')
    # pomello zigrinato a sinistra
    ic.add(f'<rect x="12" y="212" width="16" height="22" rx="3" fill="{ic.lg(BLACK_B, 0, 0, 1, 0)}"/>')
    for k in range(5):
        ic.add(f'<line x1="{14+k*3}" y1="213" x2="{14+k*3}" y2="233" stroke="#666" stroke-width="0.8"/>')
