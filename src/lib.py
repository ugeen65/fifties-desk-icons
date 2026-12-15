"""Piccola libreria per icone SVG realistiche (materiali, ombre, riflessi)."""
import math
from functools import lru_cache

FONT_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FONT_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# ---------------------------------------------------------------- materiali (stops)
CHROME = [(0, "#ffffff"), (0.2, "#e3e7ea"), (0.46, "#9ba4ab"), (0.54, "#6c757c"), (0.72, "#c8cdd1"), (1, "#f4f6f7")]
CHROME_V = [(0, "#fbfcfc"), (0.45, "#c9ced2"), (0.5, "#8e979e"), (0.8, "#d4d8db"), (1, "#7d868d")]
BRASS = [(0, "#fff3c4"), (0.25, "#e8c46a"), (0.55, "#a8782a"), (0.75, "#e2bb5c"), (1, "#7a5418")]
CREAM_B = [(0, "#fffaf0"), (0.55, "#f0e2c2"), (1, "#c7b089")]
RED_B = [(0, "#ff9a88"), (0.3, "#e3412f"), (1, "#7d140b")]
TEAL_E = [(0, "#b9f1e8"), (0.35, "#55c2b4"), (1, "#1d655d")]
MINT_E = [(0, "#e6fbf4"), (0.4, "#a6e0cf"), (1, "#5e9f8d")]
WOOD = [(0, "#c98b58"), (0.5, "#9a5f36"), (1, "#5c3219")]
WOOD_L = [(0, "#e8bf8c"), (1, "#b47c4c")]
PAPER = [(0, "#ffffff"), (1, "#ece7dc")]
YELLOW_E = [(0, "#fff0b0"), (0.4, "#f5c84a"), (1, "#b07a12")]
CORAL_E = [(0, "#ffc2b2"), (0.4, "#f07a60"), (1, "#a63a25")]
NAVY_E = [(0, "#8fb3d9"), (0.4, "#3c6496"), (1, "#16294a")]
BLACK_B = [(0, "#6a6a6a"), (0.35, "#2a2a2a"), (1, "#050505")]
PINK_E = [(0, "#ffe2dc"), (0.4, "#f6aaa0"), (1, "#b8665c")]


class Icon:
    def __init__(self, size=256):
        self.size = size
        self.defs = []
        self.body = []
        self.n = 0

    def _id(self, p="g"):
        self.n += 1
        return f"{p}{self.n}"

    def lg(self, stops, x1=0, y1=0, x2=0, y2=1, user=False):
        i = self._id()
        u = ' gradientUnits="userSpaceOnUse"' if user else ""
        st = "".join(self._stop(s) for s in stops)
        self.defs.append(f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{u}>{st}</linearGradient>')
        return f"url(#{i})"

    def rg(self, stops, cx=0.5, cy=0.5, r=0.5, fx=None, fy=None, user=False):
        i = self._id()
        u = ' gradientUnits="userSpaceOnUse"' if user else ""
        f = f' fx="{fx}" fy="{fy}"' if fx is not None else ""
        st = "".join(self._stop(s) for s in stops)
        self.defs.append(f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}"{f}{u}>{st}</radialGradient>')
        return f"url(#{i})"

    @staticmethod
    def _stop(s):
        op = f' stop-opacity="{s[2]}"' if len(s) > 2 else ""
        return f'<stop offset="{s[0]}" stop-color="{s[1]}"{op}/>'

    def clip(self, inner):
        i = self._id("c")
        self.defs.append(f'<clipPath id="{i}">{inner}</clipPath>')
        return f"url(#{i})"

    def blur(self, sd):
        i = self._id("f")
        self.defs.append(f'<filter id="{i}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{sd}"/></filter>')
        return f"url(#{i})"

    def add(self, *s):
        self.body.extend(s)
        return self

    # ------------------------------------------------ helpers
    def shadow(self, cx, cy, rx, ry, op=0.5):
        f = self.rg([(0, "#000", op), (0.6, "#000", op * 0.45), (1, "#000", 0)])
        self.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{f}"/>')

    def soft(self, shape, sd=4, dx=0, dy=5, op=0.35):
        """Ombra sfocata della forma data (stringa SVG senza fill)."""
        self.add(f'<g transform="translate({dx},{dy})" opacity="{op}" filter="{self.blur(sd)}">{shape.replace("FILL", "#000")}</g>')

    def gloss(self, shape, op=0.75, x1=0, y1=0, x2=0, y2=1):
        f = self.lg([(0, "#fff", op), (1, "#fff", 0)], x1, y1, x2, y2)
        self.add(shape.replace("FILL", f))

    def knob(self, cx, cy, r, face=None):
        self.add(f'<circle cx="{cx}" cy="{cy+r*0.12:.1f}" r="{r}" fill="#000" opacity="0.3"/>')
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{self.lg(CHROME, 0, 0, 1, 1)}" stroke="#555" stroke-width="0.8"/>')
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r*0.72:.1f}" fill="{self.rg(face or BLACK_B, 0.4, 0.35, 0.7)}"/>')
        self.add(f'<ellipse cx="{cx-r*0.2:.1f}" cy="{cy-r*0.3:.1f}" rx="{r*0.38:.1f}" ry="{r*0.22:.1f}" fill="#fff" opacity="0.45"/>')

    def svg(self):
        s = self.size
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{s}" height="{s}" viewBox="0 0 256 256">'
                f'<defs>{"".join(self.defs)}</defs>{"".join(self.body)}</svg>\n')


@lru_cache(None)
def _font(path):
    from fontTools.ttLib import TTFont
    f = TTFont(path)
    return f, f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm


def text_path(txt, size, x, y, font=FONT_SERIF_B, anchor="middle", spacing=0):
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    f, gs, cmap, upm = _font(font)
    s = size / upm
    names = [cmap[ord(c)] for c in txt]
    adv = sum(f["hmtx"][g][0] for g in names) * s + spacing * (len(txt) - 1)
    cx = x - adv / 2 if anchor == "middle" else x
    pen = SVGPathPen(gs)
    for g in names:
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        cx += f["hmtx"][g][0] * s + spacing
    return pen.getCommands()


def star_pts(cx, cy, ro, ri, n, rot=0):
    pts = []
    for i in range(2 * n):
        r = ro if i % 2 == 0 else ri
        a = math.pi * i / n - math.pi / 2 + rot
        pts.append(f"{cx + r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}")
    return " ".join(pts)


def gear_path(cx, cy, ro, ri, n, tw=0.45):
    d = []
    for i in range(n):
        a0 = 2 * math.pi * i / n
        step = 2 * math.pi / n
        pts = [(ri, a0), (ro, a0 + step * (0.5 - tw / 2) + step * 0.06), (ro, a0 + step * (0.5 + tw / 2) - step * 0.06), (ri, a0 + step)]
        pts = [(ri, a0), (ro, a0 + step * 0.18), (ro, a0 + step * 0.5), (ri, a0 + step * 0.68)]
        for j, (r, a) in enumerate(pts):
            d.append(("M" if i == 0 and j == 0 else "L") + f"{cx + r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}")
    return " ".join(d) + " Z"


def scallop_rect(x, y, w, h, r=3.2):
    """Rettangolo con bordo dentellato tipo foto anni '50."""
    d = [f"M{x},{y}"]
    n = max(2, int(w / (2 * r)))
    step = w / n
    for i in range(n):
        d.append(f"A{step/2:.2f},{step/2:.2f} 0 0 1 {x+step*(i+1):.2f},{y}")
    n2 = max(2, int(h / (2 * r)))
    step2 = h / n2
    for i in range(n2):
        d.append(f"A{step2/2:.2f},{step2/2:.2f} 0 0 1 {x+w},{y+step2*(i+1):.2f}")
    for i in range(n):
        d.append(f"A{step/2:.2f},{step/2:.2f} 0 0 1 {x+w-step*(i+1):.2f},{y+h}")
    for i in range(n2):
        d.append(f"A{step2/2:.2f},{step2/2:.2f} 0 0 1 {x},{y+h-step2*(i+1):.2f}")
    return " ".join(d) + " Z"
