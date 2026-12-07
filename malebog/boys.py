"""Drengeudgave: samme 20 vers og naturtegninger, men med maskiner (traktor, rendegraver,
dumper, bulldozer, gravko, gummiged) sat ind i landskabet.
Byg: python3 boys.py && node topdf.js malebog-maskiner.html malebog-maskiner.pdf"""
import random
import render
import pages2
import pages3
from geo import *
from land import ray_fan, cloud, sun, hill_fields, pine, leafy_tree
from machines import *
from build import VERSES
from pages2 import tline, grasses, page_info
from render import frame_page, html_doc

CURRENT = [""]
_orig_plaque = render.plaque


def plaque_with_machines(*a, **k):
    """Maskinerne tegnes oven på naturtegningen, men under verspladen."""
    svg, box = _orig_plaque(*a, **k)
    return CURRENT[0] + svg, box


pages2.plaque = plaque_with_machines
pages3.plaque = plaque_with_machines


def rig(tx, ty, s, cargo="hay", gap=720, flip=False, seed=0):
    """Traktor med vogn bagefter."""
    if not flip:
        return trailer(tx + gap * s, ty, s, cargo=cargo, seed=seed) + tractor(tx, ty, s)
    return trailer(tx - gap * s, ty, s, flip=True, cargo=cargo, seed=seed) + tractor(tx, ty, s, flip=True)


def dirt(x, y, w, h=60, seed=0):
    """Jordbunke til gravemaskinen."""
    rng = random.Random(seed)
    pts = [(x - w / 2, y)] + [(x - w / 2 + w * t, y - h * math.sin(math.pi * t) * rng.uniform(0.85, 1.1)) for t in (0.2, 0.4, 0.6, 0.8)] + [(x + w / 2, y)]
    o = P(smooth(pts) + "Z", SWD)
    for _ in range(8):
        o += Ci(rng.uniform(x - w * 0.35, x + w * 0.35), y - rng.uniform(8, h * 0.6), 6, sw=1.8)
    return o


OVERLAY = {
    "page_sl23": lambda: rig(1300, 1370, 0.55, "hay"),
    "page_sl121": lambda: dirt(420, 2580, 420, 110) + dump_truck(1500, 2640, 0.65, flip=True, seed=1) + excavator(650, 2620, 0.75),
    "page_es40": lambda: dirt(1620, 2800, 520, 130, seed=2) + bulldozer(1000, 2830, 1.0),
    "page_matt6": lambda: tractor(330, 1480, 0.5),
    "page_klag3": lambda: rig(700, 2420, 0.75, "hay", seed=3),
    "page_joh3": lambda: backhoe(440, 2830, 0.65) + dump_truck(1620, 2830, 0.55, flip=True, seed=4),
    "page_fil4": lambda: wheel_loader(1080, 2850, 0.85),
    "page_joh15": lambda: rig(620, 2850, 0.75, "grapes", seed=5),
    "page_sl19": lambda: dirt(330, 2780, 420, 120, seed=6) + excavator(680, 2810, 0.8) + dump_truck(1560, 2830, 0.62, seed=7),
    "page_matt11": lambda: tractor(1330, 2160, 0.62),
    "page_gen1": lambda: bulldozer(1050, 1670, 0.55),
    "page_gen9": lambda: rig(820, 2800, 0.62, "hay", seed=8),
    "page_sl1": lambda: rig(1300, 1780, 0.5, "apples", seed=9),
    "page_sl46": lambda: wheel_loader(1300, 1500, 0.4),
    "page_sl91": lambda: tractor(640, 1680, 0.62),
    "page_sl119": lambda: tractor(1150, 1880, 0.42),
    "page_sl139": lambda: dirt(1760, 1840, 340, 90, seed=10) + backhoe(1430, 1850, 0.6),
    "page_pred3": lambda: (tractor(620, 1720, 0.34) + rig(1260, 1720, 0.3, "hay")
                           + rig(330, 2850, 0.3, "apples", seed=11) + snowplow(1520, 2850, 0.42)),
    "page_matt6b": lambda: rig(700, 2350, 0.6, "hay", seed=12),
    "page_gal5": lambda: rig(520, 2850, 0.75, "fruit", seed=13),
}


def page_cover_boys():
    a = ray_fan(1050, 1150, 300, 2300, 44)
    a += sun(1050, 380, 120)
    a += cloud(420, 420, 380, 100, seed=1) + cloud(1700, 440, 380, 100, seed=2)
    cx, cy = 1050, 1150
    rng = random.Random(1)
    for i in range(36):
        t = 360 * i / 36
        p = polar(cx, cy, 560, t)
        for side in (1, -1):
            b = Blade(p, polar(p[0], p[1], 150, t + 90 + side * 55), 72, bend=side * 0.1)
            a += b.shape() + b.midrib()
    a += Ci(cx, cy, 520, sw=6) + Ci(cx, cy, 500, sw=3)
    a += tline(1050, 1060, "MALEBOG", "big", 210)
    a += tline(1050, 1210, "Tyve elskede bibelvers", "script", 86)
    a += tline(1050, 1310, "med maskiner og natur", "script", 70)
    a += Ln("M850,1380 L1250,1380", 3) + tline(1050, 1470, "BIBELEN 1992", "ref", 70)
    a += hill_fields([(110, 1900), (600, 1800), (1100, 1880), (1600, 1790), (1990, 1860)], 2860, seed=3, rows=3)
    a += pine(1700, 1840, 260) + pine(1820, 1850, 220) + leafy_tree(330, 1880, 260, seed=2)
    a += dirt(330, 2390, 420, 110, seed=1) + excavator(560, 2420, 0.62)
    a += dump_truck(1530, 2420, 0.55, flip=True, seed=3)
    a += P("M420,2480 H1680 Q1720,2480 1720,2520 V2700 Q1720,2740 1680,2740 H420 Q380,2740 380,2700 V2520 Q380,2480 420,2480Z", 6)
    a += tline(1050, 2570, "Denne malebog tilhører:", "script", 64) + Ln("M500,2680 L1600,2680", 3)
    return frame_page(a)


def build():
    svgs = [page_cover_boys()]
    real_basket = pages3.basket
    for f, _, _ in VERSES:
        CURRENT[0] = OVERLAY.get(f.__name__, lambda: "")()
        # på frugtsiden erstatter traktorvognen kurven
        pages3.basket = (lambda *a, **k: "") if f.__name__ == "page_gal5" else real_basket
        svgs.append(f())
    pages3.basket = real_basket
    CURRENT[0] = ""
    svgs.append(page_info([(r, t) for _, r, t in VERSES]))
    return svgs


if __name__ == "__main__":
    svgs = build()
    html = html_doc(svgs).replace("<title>Malebog – Tyve elskede bibelvers</title>",
                                  "<title>Malebog med maskiner – Tyve elskede bibelvers</title>")
    open("malebog-maskiner.html", "w", encoding="utf-8").write(html)
    print(len(svgs), "sider")
