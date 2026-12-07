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
from machines3d import tractor34, dump_truck34, bulldozer34, extent34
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


# ---------------------------------------------------------------- maskiner og deres pladsbehov
# udstrækning ved skala 1, vendt mod venstre: (x0, x1, y0) relativt til (x, y) ved jorden
EXT = {
    "tractor": (-345, 385, -590), "trailer": (-400, 275, -430), "bulldozer": (-425, 405, -610),
    "excavator": (-640, 400, -720), "backhoe": (-505, 665, -670), "dump_truck": (-405, 585, -520),
    "wheel_loader": (-565, 440, -690), "snowplow": (-445, 385, -590),
}
FN = {"tractor": tractor, "trailer": trailer, "bulldozer": bulldozer, "excavator": excavator, "backhoe": backhoe,
      "dump_truck": dump_truck, "wheel_loader": wheel_loader, "snowplow": snowplow}


FN.update({"tractor34": tractor34, "dump_truck34": dump_truck34, "bulldozer34": bulldozer34})


def machine(kind, x, y, s, flip=False, **kw):
    if kind.endswith("34"):
        x0, x1, y0, y1 = extent34(kind, flip)
        zone = (x + x0 * s, y + y0 * s, x + x1 * s, y + y1 * s)
        return FN[kind](x, y, s, flip=flip, **kw), [zone]
    x0, x1, y0 = EXT[kind]
    if flip:
        x0, x1 = -x1, -x0
    zone = (x + x0 * s, y + y0 * s, x + x1 * s, y + 10)
    return FN[kind](x, y, s, flip=flip, **kw), [zone]


def rig(tx, ty, s, cargo="hay", gap=720, flip=False, seed=0):
    """Traktor med vogn bagefter."""
    t, z1 = machine("tractor", tx, ty, s, flip)
    v, z2 = machine("trailer", tx + (-gap if flip else gap) * s, ty, s, flip, cargo=cargo, seed=seed)
    return v + t, z1 + z2


def dirt(x, y, w, h=60, seed=0):
    """Jordbunke til gravemaskinen."""
    rng = random.Random(seed)
    pts = [(x - w / 2, y)] + [(x - w / 2 + w * t, y - h * math.sin(math.pi * t) * rng.uniform(0.85, 1.1)) for t in (0.2, 0.4, 0.6, 0.8)] + [(x + w / 2, y)]
    o = P(smooth(pts) + "Z", SWD)
    for _ in range(8):
        o += Ci(rng.uniform(x - w * 0.35, x + w * 0.35), y - rng.uniform(8, h * 0.6), 6, sw=1.8)
    return o, [(x - w / 2, y - h, x + w / 2, y + 10)]


def road(pts, w=150):
    """Grusvej under maskinerne: to kanter og stiplet midte, hvid udfyldning."""
    from geo import smooth as sm
    d = sm(pts)
    o = (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 11}" stroke-linecap="round"/>'
         f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round"/>'
         f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="26 30"/>')
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return o, [(min(xs) - w / 2, min(ys) - w / 2, max(xs) + w / 2, max(ys) + w / 2)]


def combine(*parts):
    svg, zones = "", []
    for p in parts:
        svg += p[0]
        zones += p[1]
    return svg, zones


# ---------------------------------------------------------------- natur der viger for maskinerne
ZONES = []
MARGIN = 10


def _hit(x, y, r):
    for (x0, y0, x1, y1) in ZONES:
        cx = min(max(x, x0), x1)
        cy = min(max(y, y0), y1)
        if (cx - x) ** 2 + (cy - y) ** 2 < (r + MARGIN) ** 2:
            return True
    return False


def _dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


SIZE = {  # funktion -> (x, y, r) ud fra argumenterne
    "daisy": lambda a, k: (a[0], a[1], a[2]),
    "rose": lambda a, k: (a[0], a[1], a[2]),
    "anemone": lambda a, k: (a[0], a[1], a[2]),
    "sunflower": lambda a, k: (a[0], a[1], a[2] * 1.2),
    "tulip": lambda a, k: (a[0], a[1], a[2]),
    "sheep": lambda a, k: (a[0], a[1] - 20 * a[2], 210 * (a[2] if len(a) > 2 else 1)),
    "butterfly": lambda a, k: (a[0], a[1], 140 * (a[2] if len(a) > 2 else 1)),
    "bee": lambda a, k: (a[0], a[1], 60 * (a[2] if len(a) > 2 else 1)),
    "stone": lambda a, k: (a[0], a[1], a[2] / 2),
    "grass_tuft": lambda a, k: (a[0], a[1] - a[2] / 2, a[2] / 2 + 30),
    "cattail": lambda a, k: (a[0], a[1] - a[2] / 2, a[2] / 2),
    "mushroom": lambda a, k: (a[0], a[1] - a[2] / 2, max(a[2], a[3]) / 2 + 10),
    "leaf": lambda a, k: ((a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2, _dist(a[0], a[1]) / 2),
    "fern": lambda a, k: ((a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2, _dist(a[0], a[1]) / 2),
    "hedgehog": lambda a, k: (a[0], a[1] - 80 * (a[2] if len(a) > 2 else 1), 190 * (a[2] if len(a) > 2 else 1)),
    "snail": lambda a, k: (a[0], a[1] - 100 * (a[2] if len(a) > 2 else 1), 180 * (a[2] if len(a) > 2 else 1)),
    "ladybug": lambda a, k: (a[0], a[1], 80 * (a[2] if len(a) > 2 else 1)),
    "chick": lambda a, k: (a[0], a[1], 90 * (a[2] if len(a) > 2 else 1)),
    "berries": lambda a, k: ((a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2, _dist(a[0], a[1]) / 2),
    "wheat": lambda a, k: ((a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2, _dist(a[0], a[1]) / 2),
    "egg": lambda a, k: (a[0], a[1], a[2]),
    "seaweed": lambda a, k: (a[0], a[1] - a[2] / 2, a[2] / 2),
    "snowflake": lambda a, k: (a[0], a[1], a[2]),
    "maple_leaf": lambda a, k: (a[0], a[1], a[2]),
    "firefly": lambda a, k: (a[0], a[1], 40),
    "grape_cluster": lambda a, k: (a[0], a[1] + 150 * (a[2] if len(a) > 2 else 1), 150 * (a[2] if len(a) > 2 else 1)),
    "grape_leaf": lambda a, k: (a[0], a[1], a[2]),
    "apple": lambda a, k: (a[0], a[1], a[2]),
    "pear": lambda a, k: (a[0], a[1], a[2]),
    "plum": lambda a, k: (a[0], a[1], a[2]),
    "lemon": lambda a, k: (a[0], a[1], a[2]),
    "songbird": lambda a, k: (a[0], a[1] - 50 * (a[2] if len(a) > 2 else 1), 130 * (a[2] if len(a) > 2 else 1)),
    # træer: kun hvis selve foden står, hvor maskinen skal stå
    "pine": lambda a, k: (a[0], a[1] - 20, 20),
    "leafy_tree": lambda a, k: (a[0], a[1] - 20, 20),
}


ANIMALS = {"sheep", "butterfly", "bee", "hedgehog", "snail", "ladybug", "chick", "songbird", "firefly", "egg"}


def _guard(fn, sizer, name):
    # Dyr fjernes, hvis bare en del af dem ville stå bag en maskine. Planter fjernes kun, hvis
    # de stort set er dækket; ellers står de naturligt bag maskinen og titter frem.
    f = 1.0 if name in ANIMALS else 0.4
    def wrapped(*a, **k):
        if ZONES:
            try:
                x, y, r = sizer(a, k)
                if _hit(x, y, r * f):
                    return ""
            except Exception:
                pass
        return fn(*a, **k)
    return wrapped


for mod in (pages2, pages3):
    for name, sizer in SIZE.items():
        if hasattr(mod, name):
            setattr(mod, name, _guard(getattr(mod, name), sizer, name))


M = machine
OVERLAY = {
    "page_sl23": lambda: combine(rig(1240, 1330, 0.5, "hay"), M("tractor34", 1560, 2640, 0.85)),
    "page_sl121": lambda: combine(dirt(450, 2250, 260, 80), M("excavator", 760, 2260, 0.55),
                                  M("dump_truck34", 960, 2700, 0.72, seed=1)),
    "page_es40": lambda: combine(dirt(1620, 2840, 360, 120, seed=2), M("bulldozer34", 980, 2760, 1.15)),
    "page_matt6": lambda: M("tractor", 790, 1430, 0.58),
    "page_klag3": lambda: M("tractor34", 1000, 2620, 1.05),
    "page_joh3": lambda: combine(M("backhoe", 720, 2840, 0.62), M("dump_truck", 1470, 2840, 0.55, flip=True, seed=4)),
    "page_fil4": lambda: M("wheel_loader", 950, 2850, 0.75),
    "page_joh15": lambda: rig(560, 2850, 0.75, "grapes", seed=5),
    "page_sl19": lambda: combine(dirt(280, 2830, 280, 100, seed=6), M("excavator", 640, 2830, 0.72),
                                 M("dump_truck34", 1480, 2740, 0.68, seed=7)),
    "page_matt11": lambda: M("tractor34", 1500, 2090, 0.72),
    "page_gen1": lambda: M("bulldozer", 1050, 1650, 0.55),
    "page_gen9": lambda: rig(860, 2660, 0.58, "hay", seed=8),
    "page_sl1": lambda: rig(1270, 1660, 0.55, "apples", seed=9),
    "page_sl46": lambda: M("dump_truck", 1830, 1465, 0.31, seed=14),
    "page_sl91": lambda: M("tractor34", 880, 1450, 0.6),
    "page_sl119": lambda: M("tractor", 1110, 1880, 0.5),
    "page_sl139": lambda: combine(dirt(1780, 1830, 300, 90, seed=10), M("backhoe", 1400, 1840, 0.65)),
    "page_pred3": lambda: combine(M("tractor", 880, 1720, 0.34), rig(1300, 1725, 0.24, "hay"),
                                  M("tractor", 280, 2850, 0.34), M("snowplow", 1520, 2850, 0.46)),
    "page_matt6b": lambda: rig(760, 2290, 0.62, "hay", seed=12),
    "page_gal5": lambda: rig(500, 2850, 0.8, "fruit", seed=13),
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
    a += dirt(330, 2390, 420, 110, seed=1)[0] + excavator(560, 2420, 0.62)
    a += dump_truck(1530, 2420, 0.55, flip=True, seed=3)
    a += P("M420,2480 H1680 Q1720,2480 1720,2520 V2700 Q1720,2740 1680,2740 H420 Q380,2740 380,2700 V2520 Q380,2480 420,2480Z", 6)
    a += tline(1050, 2570, "Denne malebog tilhører:", "script", 64) + Ln("M500,2680 L1600,2680", 3)
    return frame_page(a)


def build():
    svgs = [page_cover_boys()]
    real_basket = pages3.basket
    for f, _, _ in VERSES:
        svg, zones = OVERLAY.get(f.__name__, lambda: ("", []))()
        CURRENT[0] = svg
        ZONES[:] = zones
        # på frugtsiden erstatter traktorvognen kurven
        pages3.basket = (lambda *a, **k: "") if f.__name__ == "page_gal5" else real_basket
        svgs.append(f())
    pages3.basket = real_basket
    CURRENT[0] = ""
    ZONES[:] = []
    svgs.append(page_info([(r, t) for _, r, t in VERSES]))
    return svgs


if __name__ == "__main__":
    svgs = build()
    html = html_doc(svgs).replace("<title>Malebog – Tyve elskede bibelvers</title>",
                                  "<title>Malebog med maskiner – Tyve elskede bibelvers</title>")
    open("malebog-maskiner.html", "w", encoding="utf-8").write(html)
    print(len(svgs), "sider")
