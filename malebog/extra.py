"""Nye tegneelementer til side 11-20: hav, fisk, hval, regnbue, ark, due, frugt,
fyrtårn, høne og kyllinger, lygte, svampe, ugle, pindsvin, snegl, mariehøne,
kirsebærblomst, ahornblad, snefnug m.m."""
import math
import random
from geo import *
from land import puff_d


# ------------------------------------------------------------------ vand
def sea_waves(x0, x1, y, amp=40, period=260, rows=3, gap=90, seed=0):
    """Rækker af krøllede bølger (hvert bølgebjerg ender i en lille spiral)."""
    rng = random.Random(seed)
    o = ""
    for r in range(rows):
        yy = y + r * gap
        off = (r % 2) * period / 2
        x = x0 - off
        while x < x1:
            a = amp * rng.uniform(0.8, 1.15)
            p = period * rng.uniform(0.9, 1.1)
            # bølgekam med krølle
            d = (f"M{x:.0f},{yy:.0f} C{x + p*0.25:.0f},{yy:.0f} {x + p*0.35:.0f},{yy - a*1.6:.0f} {x + p*0.62:.0f},{yy - a*1.5:.0f} "
                 f"C{x + p*0.78:.0f},{yy - a*1.45:.0f} {x + p*0.82:.0f},{yy - a*0.8:.0f} {x + p*0.7:.0f},{yy - a*0.7:.0f} "
                 f"C{x + p*0.6:.0f},{yy - a*0.65:.0f} {x + p*0.6:.0f},{yy - a*1.0:.0f} {x + p*0.68:.0f},{yy - a*1.05:.0f}")
            o += Ln(d, SWD)
            o += Ln(f"M{x + p*0.72:.0f},{yy - a*0.9:.0f} C{x + p*0.85:.0f},{yy - a*0.4:.0f} {x + p*0.9:.0f},{yy:.0f} {x + p:.0f},{yy:.0f}", SWD)
            x += p
    return o


def fish(x, y, s=1.0, flip=False, rot=0, seed=0):
    """Fisk med skæl, finner og stribet hale. Vender mod venstre."""
    rng = random.Random(seed)
    o = ""
    # hale
    o += P("M95,0 C130,-20 150,-55 175,-70 C170,-30 168,0 178,62 C150,48 128,18 95,0Z")
    for k in range(4):
        o += Ln(f"M110,{-4 + k*3} Q140,{-40 + k*28} 165,{-55 + k*36}", 2.2)
    # rygfinne og bugfinne
    o += P("M-30,-52 C-10,-95 40,-100 70,-60 C40,-50 5,-48 -30,-52Z", SWD)
    o += P("M10,48 C25,80 55,80 70,52Z", SWD)
    for k in range(4):
        o += Ln(f"M{-20 + k*22},-54 L{-5 + k*22},-85", 2.0)
    # krop
    body = [(-120, 0), (-100, -35), (-50, -58), (20, -55), (80, -28), (105, 0), (80, 28), (20, 52), (-50, 52), (-100, 32)]
    o += P(smooth(body, closed=True))
    # gælle og skæl
    o += Ln("M-62,-44 Q-40,0 -62,42")
    for row in range(-2, 3):
        for col in range(4):
            cx = -30 + col * 30 + (15 if row % 2 else 0)
            cy = row * 20
            if ((cx - 10) / 85) ** 2 + (cy / 42) ** 2 > 0.85:
                continue
            o += Ln(f"M{cx},{cy-12} A13,13 0 0 1 {cx},{cy+12}", 2.0)
    o += Ci(-88, -12, 11, sw=2.4) + Ci(-90, -13, 5, sw=1.2, fill=INK)
    o += Ln("M-118,6 Q-108,12 -98,8", 2.2)
    o += P("M-55,14 C-40,30 -20,32 -10,22 C-25,20 -40,18 -55,14Z", 2.2)
    return g(o, x, y, s, rot, flip)


def whale(x, y, s=1.0, flip=False):
    """Venlig hval med vandsprøjt, vender mod venstre. (x,y)=midten."""
    o = ""
    # sprøjt
    for (dx, dy, k) in ((-40, -160, 1), (0, -175, 0), (40, -160, -1)):
        o += Ln(f"M-150,-95 Q{-150 + dx*0.6:.0f},{-130:.0f} {-150 + dx*1.6:.0f},{dy - 40:.0f}", SWD)
        o += Ci(-150 + dx * 1.6 + k * 12, dy - 55, 13, sw=SWD)
    # hale
    o += P("M220,-10 C260,-40 270,-100 260,-140 C300,-120 340,-130 370,-150 C360,-90 320,-60 280,-50 C300,-40 320,0 300,40 C270,10 250,0 220,10Z")
    # krop
    body = [(-280, 20), (-260, -60), (-180, -110), (-60, -120), (80, -90), (200, -40), (240, 0), (200, 40),
            (80, 80), (-80, 95), (-220, 80)]
    o += P(smooth(body, closed=True))
    # bug med furer
    o += Ln(smooth([(-270, 40), (-180, 70), (-60, 84), (60, 74), (180, 40)]))
    for k in range(6):
        x0 = -220 + k * 60
        o += Ln(f"M{x0},{58 + min(k, 3) * 6} Q{x0 + 20},{74 + min(k, 3) * 4} {x0 + 40},{76 + min(k, 3) * 2}", 2.2)
    # luffe
    o += P("M-60,40 C-40,90 0,130 40,140 C30,100 10,60 -10,40Z", SWD)
    # øje, mund
    o += Ci(-190, -20, 13, sw=2.4) + Ci(-192, -22, 6, sw=1.2, fill=INK)
    o += Ln("M-268,28 Q-230,40 -200,28", SWD)
    # pletter
    for (px, py, r) in ((-80, -70, 18), (-30, -88, 12), (40, -70, 15), (90, -55, 10), (-120, -50, 10)):
        o += Ci(px, py, r, sw=2.2)
    return g(o, x, y, s, 0, flip)


def starfish(x, y, R, rot=0):
    pts = []
    for k in range(10):
        r = R if k % 2 == 0 else R * 0.45
        pts.append(polar(x, y, r, rot - 90 + 36 * k))
    o = P(smooth(pts, closed=True), SWD)
    for k in range(5):
        tip = polar(x, y, R * 0.7, rot - 90 + 72 * k)
        for t in (0.35, 0.6, 0.85):
            p = lerp((x, y), tip, t)
            o += Ci(p[0], p[1], R * 0.06, sw=1.8)
    return o


def shell(x, y, R, rot=0):
    o = ""
    pts = [polar(0, 0, R * (0.75 + 0.25 * math.cos(math.radians(a) * 6) ** 2), a) for a in range(-170, -9, 8)]
    d = "M0,0 " + " ".join("L" + f2(p) for p in pts) + "Z"
    o += P(smooth([(0, 0)] + pts + [(0, 0)]), SWD)
    for a in range(-160, -15, 24):
        o += Ln(f"M0,0 L{f2(polar(0, 0, R * 0.92, a))}", 2.2)
    o += P(f"M{-R*0.25:.0f},0 L{R*0.25:.0f},0 L{R*0.15:.0f},{R*0.2:.0f} L{-R*0.15:.0f},{R*0.2:.0f}Z", SWD)
    return g(o, x, y, 1, rot)


def seaweed(x, y, h, seed=0, w=34):
    rng = random.Random(seed)
    pts = [(x + math.sin(t * 5 + seed) * 40 * t, y - h * t) for t in [k / 10 for k in range(11)]]
    return tapered_stem(pts, w, 8, sw=SWD)


# ------------------------------------------------------------------ himmel
def rainbow(cx, cy, r0, r1, bands=6):
    o = ""
    step = (r1 - r0) / bands
    for k in range(bands):
        ro = r1 - k * step
        ri = ro - step
        o += P(f"M{cx - ro:.0f},{cy:.0f} A{ro:.0f},{ro:.0f} 0 0 1 {cx + ro:.0f},{cy:.0f} L{cx + ri:.0f},{cy:.0f} "
               f"A{ri:.0f},{ri:.0f} 0 0 0 {cx - ri:.0f},{cy:.0f}Z", SW if k == 0 else SWD)
    return o


def raindrops(x0, x1, y0, y1, n, seed=0, size=22):
    rng = random.Random(seed)
    o = ""
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        s = size * rng.uniform(0.8, 1.2)
        o += P(f"M{x:.0f},{y - s*1.6:.0f} C{x + s*0.2:.0f},{y - s*0.8:.0f} {x + s:.0f},{y - s*0.2:.0f} {x + s*0.9:.0f},{y + s*0.4:.0f} "
               f"A{s*0.95:.0f},{s*0.95:.0f} 0 0 1 {x - s*0.9:.0f},{y + s*0.4:.0f} C{x - s:.0f},{y - s*0.2:.0f} {x - s*0.2:.0f},{y - s*0.8:.0f} {x:.0f},{y - s*1.6:.0f}Z", 2.6)
    return o


def snowflake(x, y, R, rot=0):
    o = ""
    for k in range(6):
        a = rot + 60 * k
        tip = polar(x, y, R, a)
        o += Ln(f"M{x:.0f},{y:.0f} L{f2(tip)}", SWD)
        for t, l in ((0.45, 0.32), (0.72, 0.24)):
            p = polar(x, y, R * t, a)
            for side in (-1, 1):
                o += Ln(f"M{f2(p)} L{f2(polar(p[0], p[1], R * l, a + side * 45))}", 2.4)
    o += Ci(x, y, R * 0.12, sw=2.4)
    return o


# ------------------------------------------------------------------ ark og due
def ark(x, y, s=1.0):
    """Noas ark: skrog med planker, hus med tag og vindue. (x,y) = vandlinje-midte."""
    o = ""
    # hus
    o += P("M-200,-150 L200,-150 L200,-20 L-200,-20Z")
    for k in range(1, 5):
        o += Ln(f"M-200,{-150 + k*26} L200,{-150 + k*26}", 2.2)
    o += P("M-240,-150 L0,-280 L240,-150Z")
    for k in range(1, 4):
        o += Ln(f"M{-240 + k*48},{-150 - k*26} L{240 - k*48},{-150 - k*26}", 2.2)
    o += P("M-60,-130 L60,-130 L60,-60 L-60,-60Z", SWD) + Ln("M0,-130 L0,-60 M-60,-95 L60,-95", SWD)
    o += P("M120,-120 L170,-120 L170,-20 L120,-20Z", SWD)
    # skrog
    hull = "M-420,-60 C-380,-30 -340,-20 -300,-20 L300,-20 C340,-20 380,-30 420,-60 C400,40 340,90 250,100 L-250,100 C-340,90 -400,40 -420,-60Z"
    o += P(hull)
    for k, yy in enumerate((10, 45, 75)):
        o += Ln(f"M{-360 + k*40},{yy} L{360 - k*40},{yy}", 2.6)
    for xx in (-250, -120, 0, 120, 250):
        o += Ln(f"M{xx},-20 L{xx},100", 2.2)
    for xx in range(-300, 320, 60):
        o += Ci(xx, -2, 6, sw=1.8)
    return g(o, x, y, s)


def olive_sprig(base, tip, n=6, leaf_w=26):
    o = Ln(f"M{f2(base)} L{f2(tip)}", SWD)
    L = math.dist(base, tip)
    ang = math.degrees(math.atan2(tip[1] - base[1], tip[0] - base[0]))
    for k in range(n):
        t = 0.25 + 0.7 * k / max(1, n - 1)
        p = lerp(base, tip, t)
        side = 1 if k % 2 else -1
        q = polar(p[0], p[1], L * 0.32, ang + side * 40)
        o += Blade(p, q, leaf_w, bend=side * 0.06, profile="lance").shape(2.6)
    o += Blade(tip, polar(tip[0], tip[1], L * 0.3, ang), leaf_w, profile="lance").shape(2.6)
    o += El(*lerp(base, tip, 0.55), 11, 8, ang, sw=2.2)
    return o


def dove(x, y, s=1.0, flip=False, sprig=True):
    """Flyvende due med olivenkvist i næbbet, vender mod venstre."""
    o = ""
    # bagerste vinge
    for i in range(6):
        b = Blade((20 + i * 12, -30), (60 + i * 30, -190 + i * 18), 44, bend=0.08, profile="feather")
        o += b.shape(SWD) + b.midrib(0.1, 0.85, 2.0)
    # hale
    for i in range(5):
        b = Blade((110, 10), (250, -40 + i * 26), 40, bend=0.02, profile="feather")
        o += b.shape(SWD)
    # krop
    body = [(-130, -10), (-110, -40), (-60, -50), (20, -40), (100, -15), (130, 10), (90, 30), (0, 40), (-80, 30), (-120, 15)]
    o += P(smooth(body, closed=True))
    # forreste vinge
    for i in range(7):
        b = Blade((-30 + i * 14, -30), (-120 + i * 34, -230 + abs(i - 2) * 14), 50, bend=-0.06, profile="feather")
        o += b.shape() + b.midrib(0.1, 0.85, 2.0)
    o += P(smooth([(-60, -40), (-20, -90), (40, -95), (80, -45), (20, -25)], closed=True), SWD)
    for k in range(3):
        o += Ln(f"M{-30 + k*30},-55 A14,14 0 0 0 {-5 + k*30},-60", 2.0)
    # hoved
    o += Ci(-120, -45, 38)
    o += P("M-156,-50 L-185,-40 L-155,-32Z", SWD)
    o += Ci(-128, -52, 7, sw=1.5, fill=INK)
    if sprig:
        o += olive_sprig((-175, -38), (-290, 30), n=5, leaf_w=22)
    return g(o, x, y, s, 0, flip)


# ------------------------------------------------------------------ frugt
def apple(x, y, r, rot=0, leaf_side=1):
    o = ""
    d = (f"M0,{-r*0.72:.0f} C{r*0.45:.0f},{-r*1.08:.0f} {r*1.08:.0f},{-r*0.8:.0f} {r*1.0:.0f},{-r*0.05:.0f} "
         f"C{r*0.95:.0f},{r*0.65:.0f} {r*0.45:.0f},{r*1.0:.0f} 0,{r*0.88:.0f} "
         f"C{-r*0.45:.0f},{r*1.0:.0f} {-r*0.95:.0f},{r*0.65:.0f} {-r*1.0:.0f},{-r*0.05:.0f} "
         f"C{-r*1.08:.0f},{-r*0.8:.0f} {-r*0.45:.0f},{-r*1.08:.0f} 0,{-r*0.72:.0f}Z")
    o += P(d)
    o += Ln(f"M{-r*0.62:.0f},{-r*0.35:.0f} Q{-r*0.7:.0f},{r*0.1:.0f} {-r*0.45:.0f},{r*0.45:.0f}", 2.4)
    o += Ln(f"M0,{-r*0.72:.0f} Q{r*0.05:.0f},{-r*1.0:.0f} {r*0.12:.0f},{-r*1.22:.0f}", SWD)
    b = Blade((r * 0.08, -r * 0.98), (leaf_side * r * 0.75, -r * 1.3), r * 0.42, bend=leaf_side * 0.12)
    o += b.shape(SWD) + b.midrib(sw=2.0)
    return g(o, x, y, 1, rot)


def pear(x, y, r, rot=0):
    d = (f"M0,{-r*1.3:.0f} C{r*0.35:.0f},{-r*1.3:.0f} {r*0.4:.0f},{-r*0.7:.0f} {r*0.55:.0f},{-r*0.35:.0f} "
         f"C{r*1.05:.0f},{r*0.05:.0f} {r*1.0:.0f},{r*0.95:.0f} 0,{r*0.95:.0f} "
         f"C{-r*1.0:.0f},{r*0.95:.0f} {-r*1.05:.0f},{r*0.05:.0f} {-r*0.55:.0f},{-r*0.35:.0f} "
         f"C{-r*0.4:.0f},{-r*0.7:.0f} {-r*0.35:.0f},{-r*1.3:.0f} 0,{-r*1.3:.0f}Z")
    o = P(d)
    o += Ln(f"M{-r*0.5:.0f},{r*0.05:.0f} Q{-r*0.6:.0f},{r*0.45:.0f} {-r*0.3:.0f},{r*0.7:.0f}", 2.4)
    o += Ln(f"M0,{-r*1.3:.0f} Q{-r*0.05:.0f},{-r*1.55:.0f} {r*0.1:.0f},{-r*1.65:.0f}", SWD)
    b = Blade((r * 0.02, -r * 1.45), (r * 0.6, -r * 1.75), r * 0.35, bend=0.12)
    o += b.shape(SWD) + b.midrib(sw=2.0)
    for (px, py) in ((r * 0.3, r * 0.3), (r * 0.5, -r * 0.05), (r * 0.15, r * 0.6), (-r * 0.15, -r * 0.4)):
        o += Ci(px, py, 3.5, sw=1.6, fill=INK)
    return g(o, x, y, 1, rot)


def cherries(x, y, r, rot=0):
    o = ""
    top = (r * 0.4, -r * 3.0)
    for dx in (-r * 0.9, r * 0.95):
        o += Ln(f"M{dx:.0f},{-r*0.9:.0f} Q{dx*0.6:.0f},{-r*2.0:.0f} {f2(top)}", SWD)
    for dx in (-r * 0.9, r * 0.95):
        o += Ci(dx, 0, r)
        o += Ln(f"M{dx - r*0.55:.0f},{-r*0.2:.0f} A{r*0.6:.0f},{r*0.6:.0f} 0 0 1 {dx - r*0.1:.0f},{-r*0.62:.0f}", 2.4)
    b = Blade(top, (top[0] + r * 1.6, top[1] - r * 0.4), r * 0.8, bend=0.1)
    o += b.shape(SWD) + b.midrib(sw=2.0) + b.veins(3, sw=1.8)
    return g(o, x, y, 1, rot)


def strawberry(x, y, r, rot=0):
    d = (f"M0,{-r*0.75:.0f} C{r*0.7:.0f},{-r*0.95:.0f} {r*1.05:.0f},{-r*0.5:.0f} {r*0.9:.0f},{-r*0.05:.0f} "
         f"C{r*0.75:.0f},{r*0.55:.0f} {r*0.3:.0f},{r*1.05:.0f} 0,{r*1.15:.0f} "
         f"C{-r*0.3:.0f},{r*1.05:.0f} {-r*0.75:.0f},{r*0.55:.0f} {-r*0.9:.0f},{-r*0.05:.0f} "
         f"C{-r*1.05:.0f},{-r*0.5:.0f} {-r*0.7:.0f},{-r*0.95:.0f} 0,{-r*0.75:.0f}Z")
    o = P(d)
    for row in range(5):
        for col in range(-3, 4):
            px = col * r * 0.3 + (r * 0.15 if row % 2 else 0)
            py = -r * 0.45 + row * r * 0.32
            if (px / (r * 0.8)) ** 2 + ((py - r * 0.05) / (r * 0.95)) ** 2 > 0.7:
                continue
            o += El(px, py, 4.5, 7, 0, sw=1.6)
    for k in range(5):
        a = -90 + (k - 2) * 38
        b = Blade((0, -r * 0.8), polar(0, -r * 0.8, r * 0.7, a + 180 + (k - 2) * -10 if False else a - 180 + 180), r * 0.3, profile="lance")
        o += b.shape(SWD)
    o += Ln(f"M0,{-r*0.85:.0f} L{r*0.05:.0f},{-r*1.25:.0f}", SWD)
    return g(o, x, y, 1, rot)


def plum(x, y, r, rot=0):
    o = El(0, 0, r * 0.85, r, 0)
    o += Ln(f"M0,{-r*0.98:.0f} Q{r*0.35:.0f},0 0,{r*0.98:.0f}", 2.4)
    o += Ln(f"M{-r*0.5:.0f},{-r*0.4:.0f} Q{-r*0.6:.0f},0 {-r*0.45:.0f},{r*0.35:.0f}", 2.2)
    o += Ln(f"M0,{-r:.0f} L{r*0.1:.0f},{-r*1.3:.0f}", SWD)
    b = Blade((r * 0.08, -r * 1.2), (-r * 0.6, -r * 1.55), r * 0.38, bend=-0.12)
    o += b.shape(SWD) + b.midrib(sw=2.0)
    return g(o, x, y, 1, rot)


def lemon(x, y, r, rot=0):
    d = (f"M{-r*1.2:.0f},0 C{-r*1.05:.0f},{-r*0.15:.0f} {-r*0.9:.0f},{-r*0.75:.0f} 0,{-r*0.75:.0f} "
         f"C{r*0.9:.0f},{-r*0.75:.0f} {r*1.05:.0f},{-r*0.15:.0f} {r*1.2:.0f},0 "
         f"C{r*1.05:.0f},{r*0.15:.0f} {r*0.9:.0f},{r*0.75:.0f} 0,{r*0.75:.0f} "
         f"C{-r*0.9:.0f},{r*0.75:.0f} {-r*1.05:.0f},{r*0.15:.0f} {-r*1.2:.0f},0Z")
    o = P(d)
    rng = random.Random(int(x + y))
    for _ in range(9):
        px, py = rng.uniform(-r * 0.7, r * 0.7), rng.uniform(-r * 0.4, r * 0.4)
        o += Ci(px, py, 3, sw=1.4, fill=INK)
    b = Blade((-r * 0.2, -r * 0.72), (r * 0.6, -r * 1.25), r * 0.45, bend=0.1)
    o += b.shape(SWD) + b.midrib(sw=2.0)
    return g(o, x, y, 1, rot)


def orange_half(x, y, r):
    o = Ci(x, y, r) + Ci(x, y, r * 0.84, sw=SWD)
    for k in range(10):
        a = 36 * k
        p0 = polar(x, y, r * 0.12, a + 4)
        p1 = polar(x, y, r * 0.78, a + 4)
        p2 = polar(x, y, r * 0.78, a + 32)
        p3 = polar(x, y, r * 0.12, a + 32)
        o += P(f"M{f2(p0)} L{f2(p1)} A{r*0.78:.0f},{r*0.78:.0f} 0 0 1 {f2(p2)} L{f2(p3)}Z", 2.2)
    return o


def banana_bunch(x, y, s=1.0, rot=0):
    o = ""
    for k in range(3):
        dy = k * 28
        d = (f"M-20,{dy - 10} C40,{dy - 40} 140,{dy - 30} 200,{dy - 110} C215,{dy - 100} 215,{dy - 85} 210,{dy - 75} "
             f"C150,{dy + 10} 40,{dy + 30} -20,{dy + 14}Z")
        o += P(d)
        o += Ln(f"M0,{dy} C60,{dy - 6} 140,{dy - 20} 200,{dy - 90}", 2.2)
    o += P("M-50,-20 L-10,-20 L-10,60 L-50,60Z", SWD)
    return g(o, x, y, s, rot)


# ------------------------------------------------------------------ fyrtårn og klipper
def lighthouse(x, base, h, w=170):
    """Stribet fyrtårn. (x, base) = fod."""
    o = ""
    top_w = w * 0.62
    ty = base - h
    # tårn i bånd
    bands = 6
    for k in range(bands):
        y0 = base - h * 0.82 * k / bands
        y1 = base - h * 0.82 * (k + 1) / bands
        w0 = w - (w - top_w) * k / bands
        w1 = w - (w - top_w) * (k + 1) / bands
        o += P(f"M{x - w0/2:.0f},{y0:.0f} L{x - w1/2:.0f},{y1:.0f} L{x + w1/2:.0f},{y1:.0f} L{x + w0/2:.0f},{y0:.0f}Z", SWD if k else SW)
    y82 = base - h * 0.82
    # dør og vinduer
    o += P(f"M{x - 28:.0f},{base:.0f} L{x - 28:.0f},{base - 80:.0f} A28,28 0 0 1 {x + 28:.0f},{base - 80:.0f} L{x + 28:.0f},{base:.0f}Z", SWD)
    for k in (2, 4):
        yy = base - h * 0.82 * (k + 0.5) / bands
        o += P(f"M{x - 18:.0f},{yy + 24:.0f} L{x - 18:.0f},{yy - 14:.0f} A18,18 0 0 1 {x + 18:.0f},{yy - 14:.0f} L{x + 18:.0f},{yy + 24:.0f}Z", SWD)
    # galleri
    o += P(f"M{x - top_w*0.75:.0f},{y82:.0f} L{x + top_w*0.75:.0f},{y82:.0f} L{x + top_w*0.75:.0f},{y82 - 22:.0f} L{x - top_w*0.75:.0f},{y82 - 22:.0f}Z", SWD)
    for k in range(7):
        xx = x - top_w * 0.7 + k * top_w * 1.4 / 6
        o += Ln(f"M{xx:.0f},{y82 - 22:.0f} L{xx:.0f},{y82 - 60:.0f}", 2.4)
    o += Ln(f"M{x - top_w*0.75:.0f},{y82 - 60:.0f} L{x + top_w*0.75:.0f},{y82 - 60:.0f}", SWD)
    # lanternehus
    lw = top_w * 0.5
    o += P(f"M{x - lw:.0f},{y82 - 22:.0f} L{x - lw:.0f},{y82 - 120:.0f} L{x + lw:.0f},{y82 - 120:.0f} L{x + lw:.0f},{y82 - 22:.0f}Z", SWD)
    o += Ln(f"M{x:.0f},{y82 - 22:.0f} L{x:.0f},{y82 - 120:.0f}", 2.4)
    o += P(f"M{x - lw - 20:.0f},{y82 - 120:.0f} Q{x:.0f},{y82 - 210:.0f} {x + lw + 20:.0f},{y82 - 120:.0f}Z", SWD)
    o += Ci(x, y82 - 192, 12, sw=SWD)
    return o, (x, y82 - 70)


def light_beams(x, y, L, angs, spread=9):
    o = ""
    for a in angs:
        p1 = polar(x, y, L, a - spread)
        p2 = polar(x, y, L, a + spread)
        o += P(f"M{x:.0f},{y:.0f} L{f2(p1)} L{f2(p2)}Z", SWD)
    return o


def rock(points, seed=0, cracks=3):
    rng = random.Random(seed)
    o = P(smooth(points, closed=True))
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    for _ in range(cracks):
        x = rng.uniform(min(xs) + 40, max(xs) - 40)
        y = rng.uniform(min(ys) + 30, max(ys) - 30)
        o += Ln(f"M{x:.0f},{y:.0f} l{rng.uniform(-40, 40):.0f},{rng.uniform(20, 50):.0f} l{rng.uniform(-30, 30):.0f},{rng.uniform(15, 40):.0f}", 2.4)
    return o


# ------------------------------------------------------------------ høne og kyllinger
def hen(x, y, s=1.0, flip=False, wings_out=True):
    """Rugende høne set fra siden, vender mod venstre; vingen er bredt ud som ly. (x,y) = bund midt."""
    o = ""
    # hale (opadvendte buede fjer)
    for i in range(6):
        b = Blade((140, -150), (200 + i * 22, -330 + i * 30), 58, bend=0.18, profile="feather")
        o += b.shape() + b.midrib(0.1, 0.85, 2.0)
    # krop (bred, rund – sidder ned)
    body = [(-150, -150), (-120, -90), (-60, -40), (40, -10), (160, -30), (220, -100), (200, -170), (140, -200),
            (40, -210), (-60, -220), (-120, -230)]
    o += P(smooth(body, closed=True))
    for row in range(3):
        for col in range(4):
            cx = -110 + col * 30 + row * 14
            cy = -170 + row * 30
            o += Ln(f"M{cx-12},{cy} A13,13 0 0 0 {cx+12},{cy}", 2.0)
    # hals og hoved
    o += P(smooth([(-155, -200), (-175, -270), (-160, -330), (-115, -350), (-80, -320), (-80, -260), (-95, -205), (-130, -185)], closed=True))
    o += P("M-150,-342 C-165,-385 -135,-392 -128,-362 C-122,-398 -95,-398 -100,-360 C-84,-388 -62,-372 -80,-336Z", SWD)
    o += P("M-172,-312 L-212,-298 L-170,-288Z", SWD)
    o += P("M-166,-286 C-176,-252 -142,-248 -146,-284Z", SWD)
    o += Ci(-138, -310, 9, sw=2.2) + Ci(-139, -311, 4, sw=1, fill=INK)
    # løftet vinge: tre rækker fjer som en vifte bagud/udad
    if wings_out:
        pivot = (-20, -190)
        for row, (L, w, sw_) in enumerate(((270, 60, SW), (205, 54, SWD), (140, 48, SWD))):
            for i in range(8):
                a = 50 + i * 17 - row * 4
                tip = polar(pivot[0] + 60, pivot[1] + 20, L, a)
                b = Blade((pivot[0] + 40 + row * 10, pivot[1] + row * 12), tip, w, bend=0.06, profile="feather")
                o += b.shape(sw_) + (b.midrib(0.15, 0.85, 1.8) if row == 0 else "")
        o += P(smooth([(-60, -230), (20, -260), (110, -240), (130, -200), (60, -170), (-30, -170)], closed=True), SWD)
        for k in range(3):
            o += Ln(f"M{-20 + k*40},-215 A16,16 0 0 0 {12 + k*40},-215", 2.0)
    return g(o, x, y, s, 0, flip)


def chick(x, y, s=1.0, flip=False, rot=0):
    o = ""
    for lx in (-8, 18):
        o += Ln(f"M{lx},30 L{lx - 4},56 M{lx - 4},56 l-14,4 M{lx - 4},56 l10,4", SWD)
    o += P(d_fluff(10, 0, 58, 44, 12))
    o += P(d_fluff(-38, -48, 34, 32, 9))
    o += P("M-70,-50 L-92,-42 L-70,-36Z", 2.4)
    o += Ci(-48, -56, 5.5, sw=1.2, fill=INK)
    o += P("M10,-8 C30,-20 60,-10 62,14 C40,10 20,8 10,-8Z", 2.4)
    o += Ln("M-30,-80 q-4,-14 6,-20 M-38,-78 q-12,-10 -6,-22", 2.2)
    return g(o, x, y, s, rot, flip)


def d_fluff(cx, cy, rx, ry, n):
    pts = [(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n)]
    d = f"M{f2(pts[0])}"
    for k in range(n):
        q = pts[(k + 1) % n]
        ch = math.dist(pts[k], q)
        d += f" A{ch*0.62:.1f},{ch*0.62:.1f} 0 0 1 {f2(q)}"
    return d + "Z"


def egg(x, y, r, rot=0):
    d = (f"M0,{-r*1.3:.0f} C{r*0.8:.0f},{-r*1.3:.0f} {r:.0f},{r*0.2:.0f} {r:.0f},{r*0.3:.0f} "
         f"C{r:.0f},{r*1.0:.0f} {r*0.5:.0f},{r:.0f} 0,{r:.0f} C{-r*0.5:.0f},{r:.0f} {-r:.0f},{r*1.0:.0f} {-r:.0f},{r*0.3:.0f} "
         f"C{-r:.0f},{r*0.2:.0f} {-r*0.8:.0f},{-r*1.3:.0f} 0,{-r*1.3:.0f}Z")
    return g(P(d, SWD) + Ln(f"M{-r*0.5:.0f},{-r*0.3:.0f} Q{-r*0.6:.0f},0 {-r*0.45:.0f},{r*0.3:.0f}", 2.0), x, y, 1, rot)


def fence(x0, x1, y, h=170, gap=120):
    o = ""
    o += P(f"M{x0:.0f},{y - h*0.7:.0f} L{x1:.0f},{y - h*0.7:.0f} L{x1:.0f},{y - h*0.55:.0f} L{x0:.0f},{y - h*0.55:.0f}Z", SWD)
    o += P(f"M{x0:.0f},{y - h*0.35:.0f} L{x1:.0f},{y - h*0.35:.0f} L{x1:.0f},{y - h*0.2:.0f} L{x0:.0f},{y - h*0.2:.0f}Z", SWD)
    x = x0 + 30
    while x < x1:
        o += P(f"M{x - 18:.0f},{y:.0f} L{x - 18:.0f},{y - h + 18:.0f} L{x:.0f},{y - h:.0f} L{x + 18:.0f},{y - h + 18:.0f} L{x + 18:.0f},{y:.0f}Z", SWD)
        o += Ln(f"M{x - 6:.0f},{y - h*0.85:.0f} L{x - 4:.0f},{y - h*0.6:.0f}", 1.8)
        x += gap
    return o


# ------------------------------------------------------------------ skovsti om natten
def lantern(x, y, s=1.0):
    """Gammeldags lygte med flamme og håndtag. (x,y) = bunden."""
    o = ""
    o += P("M-70,0 L70,0 L80,-30 L-80,-30Z", SWD)
    o += P("M-60,-30 L-60,-210 L60,-210 L60,-30Z")
    o += Ln("M-20,-30 L-20,-210 M20,-30 L20,-210", 2.6)
    o += Ln("M-60,-120 L60,-120", 2.6)
    # flamme
    o += P("M0,-170 C30,-140 28,-95 0,-80 C-28,-95 -30,-140 0,-170Z", SWD)
    o += P("M0,-140 C12,-125 10,-100 0,-92 C-10,-100 -12,-125 0,-140Z", 2.2)
    o += P("M-80,-210 L80,-210 L50,-270 L-50,-270Z", SWD)
    o += P("M-30,-270 L30,-270 L20,-295 L-20,-295Z", SWD)
    o += Ln("M-35,-295 C-40,-370 40,-370 35,-295", SW)
    # glødende ring
    for r in (150, 195):
        o += Ln(f"M{-r},-140 A{r},{r * 0.9} 0 0 1 {r},-140", 2.0)
    return g(o, x, y, s)


def mushroom(x, y, h, cap_w, kind=0, seed=0):
    """kind 0: fluesvamp med prikker, 1: glat brun, 2: høj spids."""
    rng = random.Random(seed)
    o = ""
    sw_ = cap_w * 0.22
    o += P(f"M{x - sw_:.0f},{y:.0f} Q{x - sw_*0.8:.0f},{y - h*0.5:.0f} {x - sw_*0.7:.0f},{y - h:.0f} L{x + sw_*0.7:.0f},{y - h:.0f} "
           f"Q{x + sw_*0.8:.0f},{y - h*0.5:.0f} {x + sw_:.0f},{y:.0f}Z", SWD)
    if kind == 0:
        o += P(f"M{x - sw_*0.9:.0f},{y - h*0.55:.0f} Q{x:.0f},{y - h*0.45:.0f} {x + sw_*0.9:.0f},{y - h*0.55:.0f} "
               f"L{x + sw_*1.3:.0f},{y - h*0.62:.0f} Q{x:.0f},{y - h*0.52:.0f} {x - sw_*1.3:.0f},{y - h*0.62:.0f}Z", 2.4)
    ch = cap_w * (0.55 if kind != 2 else 0.9)
    cy = y - h
    o += P(f"M{x - cap_w/2:.0f},{cy:.0f} C{x - cap_w/2:.0f},{cy - ch:.0f} {x + cap_w/2:.0f},{cy - ch:.0f} {x + cap_w/2:.0f},{cy:.0f} "
           f"Q{x:.0f},{cy + cap_w*0.1:.0f} {x - cap_w/2:.0f},{cy:.0f}Z")
    for k in range(7):
        xx = x - cap_w * 0.4 + k * cap_w * 0.8 / 6
        o += Ln(f"M{xx:.0f},{cy + cap_w*0.035:.0f} L{x + (xx - x)*0.8:.0f},{cy + cap_w*0.075:.0f}", 1.8)
    if kind == 0:
        for _ in range(6):
            a = rng.uniform(200, 340)
            rr = rng.uniform(0.25, 0.75)
            px = x + math.cos(math.radians(a)) * cap_w * 0.42 * rr * 1.2
            py = cy - ch * 0.6 * rr * abs(math.sin(math.radians(a))) - 10
            o += Ci(px, py, cap_w * rng.uniform(0.05, 0.075), sw=2.4)
    else:
        o += Ln(f"M{x - cap_w*0.32:.0f},{cy - ch*0.2:.0f} Q{x - cap_w*0.28:.0f},{cy - ch*0.55:.0f} {x - cap_w*0.08:.0f},{cy - ch*0.68:.0f}", 2.4)
    return o


def owl(x, y, s=1.0):
    """Ugle på en gren. (x,y) = fødderne."""
    o = ""
    body = [(0, -300), (70, -290), (110, -230), (120, -130), (100, -40), (50, 0), (-50, 0), (-100, -40), (-120, -130),
            (-110, -230), (-70, -290)]
    o += P(smooth(body, closed=True))
    # ører
    o += P("M-95,-255 L-120,-335 L-55,-285Z", SWD) + P("M95,-255 L120,-335 L55,-285Z", SWD)
    # bryst-felt med fjer-v'er
    o += P(smooth([(-70, -150), (-40, -175), (40, -175), (70, -150), (75, -70), (40, -20), (-40, -20), (-75, -70)], closed=True), SWD)
    for row in range(5):
        for col in range(-2, 3):
            cx = col * 26 + (13 if row % 2 else 0)
            cy = -150 + row * 26
            if abs(cx) > 60 - row * 2:
                continue
            o += Ln(f"M{cx - 8},{cy} L{cx},{cy + 9} L{cx + 8},{cy}", 2.0)
    # vinger
    for side in (-1, 1):
        o += P(smooth([(side * 95, -200), (side * 135, -140), (side * 130, -60), (side * 95, -25), (side * 80, -110)], closed=True), SWD)
        for k in range(3):
            o += Ln(f"M{side * 100},{-170 + k*40} Q{side * 120},{-140 + k*40} {side * 115},{-110 + k*40}", 2.0)
    # ansigt
    for side in (-1, 1):
        o += Ci(side * 48, -225, 46, sw=SWD) + Ci(side * 48, -225, 26, sw=2.4) + Ci(side * 48, -225, 12, sw=1.5, fill=INK)
        o += Ci(side * 44, -230, 4, sw=1, fill="#fff")
    o += P("M-12,-200 L12,-200 L0,-170Z", SWD)
    # fødder
    for side in (-1, 1):
        for k in (-1, 0, 1):
            o += Ln(f"M{side*30 + k*10},-2 l{k*4},16", SWD)
    return g(o, x, y, s)


def firefly(x, y, s=1.0):
    o = El(0, 0, 14, 8, 0, sw=2.2) + Ci(-16, 0, 6, sw=2) + El(8, 0, 9, 7, 0, sw=2)
    o += El(-2, -10, 12, 6, -30, sw=1.8) + El(2, -10, 12, 6, 30, sw=1.8)
    for a in range(0, 360, 45):
        p0 = polar(10, 0, 20, a)
        p1 = polar(10, 0, 30, a)
        o += Ln(f"M{f2(p0)} L{f2(p1)}", 1.8)
    return g(o, x, y, s)


# ------------------------------------------------------------------ have-dyr
def hedgehog(x, y, s=1.0, flip=False):
    """Pindsvin, vender mod venstre. (x,y) = fødder."""
    o = ""
    rng = random.Random(5)
    # pigge-kappe
    pts = []
    for k in range(29):
        a = 190 + k * (165 / 28)
        r = 175 if k % 2 == 0 else 128
        pts.append(polar(20, -40, r, a))
    o += P("M" + " L".join(f2(p) for p in pts) + f" L{f2(polar(20, -40, 100, 355))} L-100,-20Z")
    for k in range(1, 28, 2):
        a = 190 + k * (165 / 28)
        o += Ln(f"M{f2(polar(20, -40, 60, a))} L{f2(polar(20, -40, 118, a))}", 1.8)
    # krop og hoved
    o += P("M-110,-30 C-140,-40 -180,-25 -210,-10 C-220,0 -200,10 -180,10 C-140,14 -60,20 30,20 C100,20 160,10 190,-20 "
           "C160,-30 60,-10 -10,-10 C-60,-10 -90,-20 -110,-30Z")
    o += Ci(-212, -6, 9, sw=2.2, fill=INK)
    o += Ci(-150, -26, 6, sw=1.5, fill=INK)
    o += Ln("M-120,-50 q10,-20 28,-12", 2.4)
    for lx in (-100, 80):
        o += P(f"M{lx - 14},18 L{lx - 18},44 L{lx + 18},44 L{lx + 14},18Z", 2.4)
    return g(o, x, y, s, 0, flip)


def snail(x, y, s=1.0, flip=False):
    o = ""
    o += P("M-170,0 C-180,-30 -160,-60 -130,-60 L-120,-30 L120,-20 C160,-20 190,0 160,10 L-150,10 C-165,10 -170,5 -170,0Z")
    o += Ln("M-150,-58 L-175,-120 M-130,-60 L-140,-125", SWD)
    o += Ci(-175, -125, 9, sw=2.2, fill=INK) + Ci(-140, -130, 9, sw=2.2, fill=INK)
    o += Ln("M-160,-25 Q-150,-15 -138,-22", 2.2)
    # skal-spiral
    o += Ci(20, -110, 115)
    pts = []
    for k in range(70):
        t = k / 69
        a = t * 3.1 * 2 * math.pi
        r = 105 * (1 - t) + 6
        pts.append((20 + r * math.cos(a), -110 + r * math.sin(a)))
    o += Ln(smooth(pts), SWD)
    return g(o, x, y, s, 0, flip)


def ladybug(x, y, s=1.0, rot=0):
    o = Ci(0, -48, 24) + Ln("M-10,-68 Q-18,-90 -30,-92 M10,-68 Q18,-90 30,-92", 2.2)
    o += El(0, 10, 58, 64, 0)
    o += Ln("M0,-52 L0,72", SWD)
    for (px, py, r) in ((-26, -14, 11), (26, -14, 11), (-32, 26, 12), (32, 26, 12), (-14, 52, 8), (14, 52, 8)):
        o += Ci(px, py, r, sw=2.2)
    for side in (-1, 1):
        for k in range(3):
            o += Ln(f"M{side*55},{-10 + k*30} l{side*22},{-6 + k*8}", 2.4)
    return g(o, x, y, s, rot)


# ------------------------------------------------------------------ blomster/blade
def blossom(x, y, r, rot=0):
    """Femtallig kirsebær-/æbleblomst med kløft i kronbladene."""
    o = ""
    for k in range(5):
        a = rot + 72 * k - 90
        c = polar(x, y, r * 0.55, a)
        p0 = polar(x, y, r * 0.12, a - 30)
        p1 = polar(x, y, r * 0.12, a + 30)
        tip_l = polar(x, y, r, a - 14)
        tip_r = polar(x, y, r, a + 14)
        notch = polar(x, y, r * 0.86, a)
        side_l = polar(x, y, r * 0.75, a - 40)
        side_r = polar(x, y, r * 0.75, a + 40)
        o += P(f"M{f2(p0)} Q{f2(side_l)} {f2(tip_l)} Q{f2(notch)} {f2(notch)} Q{f2(notch)} {f2(tip_r)} Q{f2(side_r)} {f2(p1)}Z")
        o += Ln(f"M{f2(polar(x, y, r*0.2, a))} L{f2(polar(x, y, r*0.6, a))}", 2.0)
    o += Ci(x, y, r * 0.2, sw=SWD)
    for k in range(8):
        p = polar(x, y, r * 0.36, rot + 45 * k + 20)
        o += Ln(f"M{f2(polar(x, y, r*0.2, rot + 45*k + 20))} L{f2(p)}", 1.8) + Ci(p[0], p[1], 4, sw=1.6, fill=INK)
    return o


def blossom_branch(points, w0, w1, flowers, buds=(), leaves=()):
    o = tapered_stem(points, w0, w1)
    for (bx, by, ang, L) in leaves:
        b = Blade((bx, by), polar(bx, by, L, ang), L * 0.42, bend=0.1)
        o += b.shape(SWD) + b.midrib(sw=2.0) + b.veins(3, sw=1.6)
    for (bx, by, ang) in buds:
        o += El(*polar(bx, by, 18, ang), 14, 22, ang + 90, sw=SWD)
    for (fx, fy, r, rot) in flowers:
        o += blossom(fx, fy, r, rot)
    return o


def maple_leaf(x, y, R, rot=0):
    """Ahornblad (efterår)."""
    tips = [(-90, 1.0), (-45, 0.62), (-20, 0.9), (20, 0.55), (60, 0.78), (115, 0.4)]
    pts = []
    for k in range(5):
        a = -90 + (k - 2) * 52
        L = (1.0, 0.85, 0.6)[abs(k - 2)]
        pts.append(polar(0, 0, R * L, a))
        pts.append(polar(0, 0, R * L * 0.45, a + 26))
    pts = pts[:-1]
    d = "M0,{:.0f} ".format(R * 0.15)
    d += " ".join("L" + f2(p) for p in [polar(0, 0, R * 0.3, 150)] + pts + [polar(0, 0, R * 0.3, 30)]) + "Z"
    o = P(d, SWD)
    o += Ln(f"M0,{R*0.15:.0f} L0,{R*0.55:.0f}", SWD)
    for k in range(5):
        a = -90 + (k - 2) * 52
        L = (1.0, 0.85, 0.6)[abs(k - 2)]
        o += Ln(f"M0,{R*0.1:.0f} L{f2(polar(0, 0, R * L * 0.85, a))}", 2.0)
    return g(o, x, y, 1, rot)


def heart_shape(cx, cy, s, sw=SW):
    pts = []
    for k in range(80):
        t = 2 * math.pi * k / 80
        xx = 16 * math.sin(t) ** 3
        yy = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + xx * s, cy - yy * s))
    return P(smooth(pts, closed=True), sw)


def basket(cx, top, w, h):
    """Flettet kurv. top = kantens y."""
    o = ""
    o += Ln(f"M{cx - w*0.42:.0f},{top:.0f} C{cx - w*0.45:.0f},{top - h*1.3:.0f} {cx + w*0.45:.0f},{top - h*1.3:.0f} {cx + w*0.42:.0f},{top:.0f}", 26)
    o += Ln(f"M{cx - w*0.42:.0f},{top:.0f} C{cx - w*0.45:.0f},{top - h*1.3:.0f} {cx + w*0.45:.0f},{top - h*1.3:.0f} {cx + w*0.42:.0f},{top:.0f}", 0.1)
    body = f"M{cx - w/2:.0f},{top:.0f} L{cx + w/2:.0f},{top:.0f} L{cx + w*0.38:.0f},{top + h:.0f} L{cx - w*0.38:.0f},{top + h:.0f}Z"
    o += P(body)
    rows = 5
    for r in range(rows):
        y0 = top + h * (r + 0.15) / rows
        y1 = top + h * (r + 0.85) / rows
        frac = (r + 0.5) / rows
        half = w / 2 - (w * 0.12) * frac
        n = 9
        for k in range(n):
            x0 = cx - half + 2 * half * k / n
            x1 = cx - half + 2 * half * (k + 1) / n
            dy = 8 if (k + r) % 2 else -8
            o += Ln(f"M{x0 + 6:.0f},{(y0 + y1)/2:.0f} Q{(x0 + x1)/2:.0f},{(y0 + y1)/2 + dy:.0f} {x1 - 6:.0f},{(y0 + y1)/2:.0f}", 2.2)
    o += P(f"M{cx - w/2 - 20:.0f},{top - 22:.0f} L{cx + w/2 + 20:.0f},{top - 22:.0f} L{cx + w/2 + 20:.0f},{top + 22:.0f} L{cx - w/2 - 20:.0f},{top + 22:.0f}Z", SWD)
    for k in range(14):
        xx = cx - w / 2 - 10 + k * (w + 20) / 13
        o += Ln(f"M{xx:.0f},{top - 22:.0f} L{xx + 14:.0f},{top + 22:.0f}", 2.0)
    return o


def label_banner(cx, cy, text, size=46, font="Kalam"):
    """Lille bånd med et ord (til frugterne)."""
    from render import METRIC, esc
    w = METRIC["script"].width(text, size) + 50
    h = size * 1.25
    x0, x1 = cx - w / 2, cx + w / 2
    o = P(f"M{x0 - 34:.0f},{cy - h/2 + 10:.0f} L{x0:.0f},{cy - h/2 + 10:.0f} L{x0:.0f},{cy + h/2 + 10:.0f} L{x0 - 34:.0f},{cy + h/2 + 10:.0f} L{x0 - 18:.0f},{cy + 10:.0f}Z", 2.6)
    o += P(f"M{x1 + 34:.0f},{cy - h/2 + 10:.0f} L{x1:.0f},{cy - h/2 + 10:.0f} L{x1:.0f},{cy + h/2 + 10:.0f} L{x1 + 34:.0f},{cy + h/2 + 10:.0f} L{x1 + 18:.0f},{cy + 10:.0f}Z", 2.6)
    o += P(f"M{x0:.0f},{cy - h/2:.0f} L{x1:.0f},{cy - h/2:.0f} L{x1:.0f},{cy + h/2:.0f} L{x0:.0f},{cy + h/2:.0f}Z", SWD)
    o += (f'<text x="{cx:.1f}" y="{cy + size*0.33:.1f}" text-anchor="middle" font-family="{font}" font-size="{size}" '
          f'fill="{INK}">{esc(text)}</text>')
    return o


def pomegranate(x, y, r):
    o = P(f"M{x - r*0.25:.0f},{y - r*0.9:.0f} L{x - r*0.32:.0f},{y - r*1.2:.0f} L{x - r*0.12:.0f},{y - r*1.05:.0f} L{x:.0f},{y - r*1.25:.0f} "
          f"L{x + r*0.12:.0f},{y - r*1.05:.0f} L{x + r*0.32:.0f},{y - r*1.2:.0f} L{x + r*0.25:.0f},{y - r*0.9:.0f}Z", SWD)
    o += Ci(x, y, r)
    o += Ln(f"M{x - r*0.6:.0f},{y - r*0.3:.0f} Q{x - r*0.7:.0f},{y + r*0.1:.0f} {x - r*0.45:.0f},{y + r*0.5:.0f}", 2.4)
    o += Ln(f"M{x - r*0.25:.0f},{y - r*0.88:.0f} Q{x:.0f},{y - r*0.8:.0f} {x + r*0.25:.0f},{y - r*0.88:.0f}", 2.2)
    b = Blade((x + r * 0.1, y - r * 1.15), (x + r * 0.8, y - r * 1.45), r * 0.38, bend=0.12)
    return b.shape(SWD) + b.midrib(sw=2.0) + o
