"""Fælles opsætning: sideramme, tekstpanel, skrifttyper og PDF-udskrivning."""
import os
from fontTools.ttLib import TTFont
from prims import INK, path, line

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 2100, 2970            # A4 i 0,1 mm
FX0, FY0, FX1, FY1 = 110, 110, 1990, 2860   # ramme

FONTS = {
    "big": ("Lilita One", "lilita-one-latin-400-normal.woff"),
    "script": ("Kalam", "kalam-latin-700-normal.woff"),
    "ref": ("Amatic SC", "amatic-sc-latin-700-normal.woff"),
}


class Metric:
    def __init__(self, fn):
        f = TTFont(os.path.join(HERE, "fonts", fn))
        self.cmap = f.getBestCmap()
        self.hm = f["hmtx"]
        self.upm = f["head"].unitsPerEm

    def width(self, text, size, ls=0.0):
        tot = 0
        for c in text:
            g = self.cmap.get(ord(c))
            tot += self.hm[g][0] if g else self.upm * 0.5
        return tot * size / self.upm + ls * size * len(text)


METRIC = {k: Metric(v[1]) for k, v in FONTS.items()}
LH = {"big": 1.02, "script": 1.18}
LS = {"big": 0.02, "script": 0.0, "ref": 0.12}


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def panel(x, y, w, h, r=36, lines=(), ref="", big_ratio=2.0, fill_w=0.84, fill_h=0.80, shape="rect"):
    """Tegner et tekstpanel med dobbelt kant og placerer verset i det."""
    o = ""
    if shape == "rect":
        o += path(f"M{x+r},{y} H{x+w-r} Q{x+w},{y} {x+w},{y+r} V{y+h-r} Q{x+w},{y+h} {x+w-r},{y+h} "
                  f"H{x+r} Q{x},{y+h} {x},{y+h-r} V{y+r} Q{x},{y} {x+r},{y}Z", sw=6)
        i = 18
        o += line(f"M{x+r+i-8},{y+i} H{x+w-r-i+8} Q{x+w-i},{y+i} {x+w-i},{y+r+i-8} V{y+h-r-i+8} "
                  f"Q{x+w-i},{y+h-i} {x+w-r-i+8},{y+h-i} H{x+r+i-8} Q{x+i},{y+h-i} {x+i},{y+h-r-i+8} "
                  f"V{y+r+i-8} Q{x+i},{y+i} {x+r+i-8},{y+i}Z", sw=3)
    elif shape == "oval":
        cx, cy = x + w / 2, y + h / 2
        o += f'<ellipse cx="{cx}" cy="{cy}" rx="{w/2}" ry="{h/2}" fill="#fff" stroke="{INK}" stroke-width="6"/>'
        o += f'<ellipse cx="{cx}" cy="{cy}" rx="{w/2-18}" ry="{h/2-18}" fill="none" stroke="{INK}" stroke-width="3"/>'
    o += verse_text(x, y, w, h, lines, ref, big_ratio, fill_w, fill_h)
    return o


def verse_text(x, y, w, h, lines, ref, big_ratio=2.0, fill_w=0.84, fill_h=0.80):
    avail_w = w * fill_w
    ref_size = 0
    # største størrelse pr. stil, som linjerne kan rumme i bredden
    fit = {}
    for txt, st in lines:
        unit = METRIC[st].width(txt, 1.0, LS[st])
        fit[st] = min(fit.get(st, 1e9), avail_w / unit)

    def sizes(K):
        sc = min(K, fit.get("script", 1e9))
        bg = min(K * big_ratio, fit.get("big", 1e9))
        return sc, bg

    def total_h(K):
        sc, bg = sizes(K)
        rs = max(sc * 0.95, 46)
        return sum((bg * LH["big"] if st == "big" else sc * LH["script"]) for _, st in lines) + rs * 1.5

    lo, hi = 10, 400
    for _ in range(40):
        mid = (lo + hi) / 2
        if total_h(mid) <= h * fill_h:
            lo = mid
        else:
            hi = mid
    sc, bg = sizes(lo)
    ref_size = max(sc * 0.95, 46)
    th = total_h(lo)
    cy = y + (h - th) / 2
    cx = x + w / 2
    o = ""
    for txt, st in lines:
        size = bg if st == "big" else sc
        lh = size * LH[st]
        base = cy + lh * (0.80 if st == "big" else 0.78)
        fam = FONTS[st][0]
        if st == "big":
            o += (f'<text x="{cx:.1f}" y="{base:.1f}" text-anchor="middle" font-family="{fam}" font-size="{size:.1f}" '
                  f'letter-spacing="{LS[st]*size:.1f}" fill="#fff" stroke="{INK}" stroke-width="{max(3.2, size*0.028):.1f}" '
                  f'stroke-linejoin="round" paint-order="stroke">{esc(txt)}</text>')
        else:
            o += (f'<text x="{cx:.1f}" y="{base:.1f}" text-anchor="middle" font-family="{fam}" font-size="{size:.1f}" '
                  f'fill="{INK}">{esc(txt)}</text>')
        cy += lh
    cy += ref_size * 0.45
    o += (f'<text x="{cx:.1f}" y="{cy + ref_size*0.85:.1f}" text-anchor="middle" font-family="{FONTS["ref"][0]}" '
          f'font-size="{ref_size:.1f}" letter-spacing="{LS["ref"]*ref_size:.1f}" fill="{INK}">{esc(ref)}</text>')
    # små ornamenter om henvisningen
    rw = METRIC["ref"].width(ref, ref_size, LS["ref"]) / 2 + 40
    yy = cy + ref_size * 0.55
    o += line(f"M{cx-rw-90:.0f},{yy:.0f} L{cx-rw:.0f},{yy:.0f} M{cx+rw:.0f},{yy:.0f} L{cx+rw+90:.0f},{yy:.0f}", sw=3)
    o += (f'<circle cx="{cx-rw-100:.0f}" cy="{yy:.0f}" r="6" fill="{INK}"/>'
          f'<circle cx="{cx+rw+100:.0f}" cy="{yy:.0f}" r="6" fill="{INK}"/>')
    return o


def frame_page(art, fore="", frame=True):
    clip = f'<clipPath id="c"><rect x="{FX0}" y="{FY0}" width="{FX1-FX0}" height="{FY1-FY0}" rx="28"/></clipPath>'
    body = f'<defs>{clip}</defs><g clip-path="url(#c)">{art}{fore}</g>'
    if frame:
        body += (f'<rect x="{FX0}" y="{FY0}" width="{FX1-FX0}" height="{FY1-FY0}" rx="28" fill="none" '
                 f'stroke="{INK}" stroke-width="7"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="210mm" height="297mm">{body}</svg>'


def html_doc(svgs):
    faces = "".join(
        f"@font-face{{font-family:'{fam}';src:url('fonts/{fn}') format('woff');}}" for fam, fn in FONTS.values())
    pages = "".join(f'<section class="page">{s}</section>' for s in svgs)
    return f"""<!DOCTYPE html><html lang="da"><head><meta charset="utf-8"><title>Malebog – Tyve elskede bibelvers</title>
<style>{faces}
@page{{size:A4;margin:0}} html,body{{margin:0;padding:0;background:#fff}}
.page{{width:210mm;height:297mm;page-break-after:always;overflow:hidden}}
.page svg{{display:block}}
</style></head><body>{pages}</body></html>"""


def plaque(cx, cy, lines, ref, size=52, big=1.45, pad=55, minw=0, shape="rect"):
    """Lille tekstplade: verset står småt, så der er mest plads til at male."""
    sz = {"script": size, "big": size * big}
    widths = [METRIC[st].width(t, sz[st], LS[st]) for t, st in lines]
    refsz = size * 0.92
    tw = max(widths + [METRIC["ref"].width(ref, refsz, LS["ref"]) + 260, minw])
    hts = [sz[st] * LH[st] for _, st in lines]
    th = sum(hts) + refsz * 1.45
    w, h = tw + pad * 2, th + pad * 1.4
    x, y = cx - w / 2, cy - h / 2
    r = 34
    o = path(f"M{x+r},{y} H{x+w-r} Q{x+w},{y} {x+w},{y+r} V{y+h-r} Q{x+w},{y+h} {x+w-r},{y+h} "
             f"H{x+r} Q{x},{y+h} {x},{y+h-r} V{y+r} Q{x},{y} {x+r},{y}Z", sw=5.5)
    i = 14
    o += line(f"M{x+r},{y+i} H{x+w-r} Q{x+w-i},{y+i} {x+w-i},{y+r} V{y+h-r} Q{x+w-i},{y+h-i} {x+w-r},{y+h-i} "
              f"H{x+r} Q{x+i},{y+h-i} {x+i},{y+h-r} V{y+r} Q{x+i},{y+i} {x+r},{y+i}Z", sw=2.6)
    yy = y + (h - th) / 2
    for (t, st), lh in zip(lines, hts):
        s = sz[st]
        base = yy + lh * (0.80 if st == "big" else 0.78)
        if st == "big":
            o += (f'<text x="{cx:.1f}" y="{base:.1f}" text-anchor="middle" font-family="{FONTS["big"][0]}" font-size="{s:.1f}" '
                  f'letter-spacing="{LS["big"]*s:.1f}" fill="#fff" stroke="{INK}" stroke-width="{max(2.8, s*0.035):.1f}" '
                  f'stroke-linejoin="round">{esc(t)}</text>')
        else:
            o += f'<text x="{cx:.1f}" y="{base:.1f}" text-anchor="middle" font-family="{FONTS["script"][0]}" font-size="{s:.1f}" fill="{INK}">{esc(t)}</text>'
        yy += lh
    ry = yy + refsz * 1.0
    o += (f'<text x="{cx:.1f}" y="{ry:.1f}" text-anchor="middle" font-family="{FONTS["ref"][0]}" font-size="{refsz:.1f}" '
          f'letter-spacing="{LS["ref"]*refsz:.1f}" fill="{INK}">{esc(ref)}</text>')
    rw = METRIC["ref"].width(ref, refsz, LS["ref"]) / 2 + 28
    ly = ry - refsz * 0.3
    o += line(f"M{cx-rw-80:.0f},{ly:.0f} L{cx-rw:.0f},{ly:.0f} M{cx+rw:.0f},{ly:.0f} L{cx+rw+80:.0f},{ly:.0f}", sw=2.6)
    return o, (x, y, w, h)
