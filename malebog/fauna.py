"""Dyr: sangfugl, ørn, får, sommerfugl, flyvende fugl."""
import math
import random
from geo import *


def songbird(x, y, s=1.0, flip=False, rot=0, perched=True):
    """Lille sangfugl (rødkælk-agtig), vender mod venstre. (x,y) = fødder."""
    o = ""
    # hale
    for (tx, ty, w) in ((225, -70, 34), (232, -50, 34), (222, -30, 32)):
        b = Blade((95, -40), (tx, ty), w, bend=0.04, profile="feather")
        o += b.shape() + b.midrib(0.1, 0.9, sw=2.2)
    # ben
    if perched:
        for lx in (-5, 30):
            o += Ln(f"M{lx},10 L{lx-6},48 M{lx-6},48 l-18,8 M{lx-6},48 l4,14 M{lx-6},48 l16,6", SWD)
    # krop
    body = [(-96, -60), (-82, -88), (-50, -100), (-15, -90), (35, -72), (95, -52), (120, -38),
            (95, -10), (50, 18), (0, 24), (-48, 10), (-80, -14), (-98, -40)]
    o += P(smooth(body, closed=True))
    # bryst-markering
    o += Ln(smooth([(-92, -48), (-70, -50), (-48, -35), (-35, -5), (-20, 18)]))
    # vinge
    wing = [(-30, -62), (10, -78), (60, -70), (110, -52), (150, -36), (110, -22), (55, -12), (5, -20), (-28, -40)]
    o += P(smooth(wing, closed=True))
    for k, (bx, by) in enumerate(((40, -30), (70, -34), (100, -38))):
        b = Blade((bx - 30, by + 4), (bx + 52, by - 2), 18, 0.05, "feather")
        o += b.shape(SWD)
    o += Ln("M-15,-55 A14,14 0 0 0 10,-52 A14,14 0 0 0 35,-55 A14,14 0 0 0 60,-58", 2.4)
    o += Ln("M-5,-38 A14,14 0 0 0 20,-36 A14,14 0 0 0 45,-40", 2.4)
    # næb og øje
    o += P("M-96,-62 L-138,-54 L-97,-44 Z", SWD)
    o += Ln("M-97,-53 L-128,-53", 2.2)
    o += Ci(-68, -70, 9, sw=2.2, fill=INK) + Ci(-65, -73, 3, sw=1, fill="#fff")
    o += Ln("M-82,-80 Q-68,-86 -54,-80", 2.2)
    return g(o, x, y, s, rot, flip)


def flying_bird(x, y, s=1.0, flip=False):
    d = smooth([(-70, 4), (-48, -20), (-22, -22), (0, 4)]) + smooth([(0, 4), (22, -22), (48, -20), (70, 4)], start_cmd=False)
    d += " " + smooth([(70, 4), (40, -6), (14, 2), (0, 16)], start_cmd=False) + smooth([(0, 16), (-14, 2), (-40, -6), (-70, 4)], start_cmd=False) + "Z"
    return g(P(d, SWD), x, y, s, 0, flip)


def eagle(x, y, s=1.0):
    def wing():
        o = ""
        # håndsvingfjer
        hand = (520, -120)
        for i in range(7):
            a = -48 + i * 13
            base = polar(hand[0], hand[1], 40, a)
            tip = polar(hand[0], hand[1], 260 - abs(i - 3) * 14, a)
            b = Blade(base, tip, 52, bend=0.05, profile="feather")
            o += b.shape() + b.midrib(0.05, 0.92, sw=2.2)
        # armsvingfjer
        for i in range(10):
            bx = 120 + i * 42
            by = -30 - i * 6
            b = Blade((bx, by - 20), (bx + 26, by + 150 - i * 4), 64, bend=-0.03, profile="feather")
            o += b.shape() + b.midrib(0.1, 0.9, sw=2.2)
        # vingens overside
        cov = [(30, -70), (150, -150), (320, -195), (470, -200), (580, -150), (585, -80), (520, -40),
               (400, -20), (260, 0), (120, 10), (40, -10)]
        o += P(smooth(cov, closed=True))
        # rækker af dækfjer
        for row, (y0, x0, x1, r) in enumerate(((-120, 110, 520, 30), (-75, 90, 540, 34), (-28, 80, 500, 36))):
            d = ""
            xx = x0
            while xx < x1:
                yy = y0 + (xx - 80) * 0.06 - row * 4 - (0.00055 * (xx - 330) ** 2 if row == 0 else 0)
                d += f"M{xx:.0f},{yy:.0f} A{r},{r} 0 0 0 {xx + 2*r - 6:.0f},{yy - 4:.0f} "
                xx += 2 * r - 6
            o += Ln(d, 2.6)
        return o
    o = wing() + f'<g transform="scale(-1,1)">{wing()}</g>'
    # hale
    for i in range(7):
        a = 90 + (i - 3) * 9
        b = Blade((0, 120), polar(0, 120, 250 - abs(i - 3) * 10, a), 62, 0, "feather")
        o += b.shape() + b.midrib(0.1, 0.9, sw=2.2)
    # krop
    body = [(0, -150), (55, -130), (80, -60), (75, 40), (45, 150), (0, 175), (-45, 150), (-75, 40), (-80, -60), (-55, -130)]
    o += P(smooth(body, closed=True))
    for row in range(6):
        yy = -70 + row * 38
        n = 3 if row % 2 == 0 else 4
        w = 120 - row * 8
        d = ""
        for k in range(n):
            xx = -w / 2 + k * w / n + (0 if row % 2 == 0 else -w / (2 * n))
            d += f"M{xx:.0f},{yy} A{w/n/2:.0f},{w/n/2:.0f} 0 0 0 {xx + w/n:.0f},{yy} "
        o += Ln(d, 2.4)
    # kløer
    for side in (-1, 1):
        o += P(f"M{side*30},150 L{side*36},195 L{side*20},204 L{side*14},196 L{side*6},205 L{side*4},160Z", SWD)
    # hoved
    head = [(0, -300), (50, -285), (72, -235), (66, -180), (48, -138), (30, -150), (16, -128), (0, -150),
            (-16, -128), (-30, -150), (-48, -138), (-66, -180), (-72, -235), (-50, -285)]
    o += P(smooth(head, closed=True))
    o += Ln("M-55,-265 Q-40,-275 -20,-268 M55,-265 Q40,-275 20,-268", 2.4)
    for side in (-1, 1):
        o += El(side * 36, -228, 13, 10, 0, sw=SWD) + Ci(side * 36, -228, 6, sw=1.5, fill=INK)
        o += Ln(f"M{side*62},-246 Q{side*38},-252 {side*18},-238", SW)
    beak = [(-22, -235), (0, -246), (22, -235), (24, -200), (12, -170), (0, -152), (-12, -170), (-24, -200)]
    o += P(smooth(beak, closed=True))
    o += Ln("M-20,-205 Q0,-196 20,-205", 2.4) + Ln("M-6,-214 Q-3,-210 -1,-214 M6,-214 Q3,-210 1,-214", 2.2)
    return g(o, x, y, s)


def sheep(x, y, s=1.0, flip=False, lying=False, seed=0):
    rng = random.Random(seed)
    o = ""
    if not lying:
        for lx, ln in ((-80, 0), (-45, 6), (55, 0), (90, 6)):
            o += P(f"M{lx-13},30 C{lx-14},80 {lx-10},120 {lx-11},{150+ln} L{lx+11},{150+ln} C{lx+10},120 {lx+14},80 {lx+13},30Z", SWD)
            o += P(f"M{lx-12},{132+ln} L{lx+12},{132+ln} L{lx+13},{152+ln} L{lx-13},{152+ln}Z", SWD, INK)
    else:
        o += P("M-110,70 Q-60,92 0,86 L-4,100 Q-60,104 -112,86Z", SWD) + P("M40,80 Q90,92 130,74 L132,88 Q90,104 38,94Z", SWD)
    # uld-krop
    pts = []
    n = 20
    for k in range(n):
        a = 2 * math.pi * k / n
        pts.append((150 * math.cos(a) * (1 + rng.uniform(-0.03, 0.03)), 92 * math.sin(a) * (1 + rng.uniform(-0.03, 0.03)) - 10))
    d = f"M{f2(pts[0])}"
    for k in range(n):
        q = pts[(k + 1) % n]
        ch = math.dist(pts[k], q)
        d += f" A{ch*0.6:.1f},{ch*0.6:.1f} 0 1 1 {f2(q)}"
    o += P(d + "Z")
    # uldkrøller
    for row in range(4):
        for col in range(6):
            cx = -105 + col * 42 + (21 if row % 2 else 0)
            cy = -62 + row * 38
            if (cx / 140) ** 2 + ((cy + 10) / 80) ** 2 > 0.8:
                continue
            o += Ln(f"M{cx-10},{cy+4} a11,11 0 1 1 14,8 a6,6 0 1 1 -6,-8", 2.4)
    # hoved (profil mod venstre)
    o += P(smooth([(-170, -95), (-118, -90), (-92, -78)], start_cmd=True) + " L-104,-62 " +
           smooth([(-104, -62), (-130, -70), (-168, -80)], start_cmd=False) + "Z", SWD)  # øre
    head = [(-120, -110), (-160, -120), (-200, -100), (-228, -60), (-245, -25), (-238, -5), (-212, 2),
            (-180, -6), (-145, -30), (-118, -60)]
    o += P(smooth(head, closed=True))
    o += P(d_puff(-158, -112, 34, 20, 8, seed), SWD)
    o += El(-195, -68, 9, 6, -20, sw=SWD) + Ci(-196, -68, 4, sw=1.5, fill=INK)
    o += Ln("M-206,-76 Q-196,-82 -184,-76", 2.4)
    o += Ln("M-236,-22 q4,-6 9,-2", 2.6) + Ln("M-240,-8 Q-226,0 -214,-6", 2.6)
    return g(o, x, y, s, 0, flip)


def d_puff(cx, cy, rx, ry, n, seed=0):
    rng = random.Random(seed)
    pts = [(cx + rx * math.cos(2 * math.pi * k / n) * (1 + rng.uniform(-0.05, 0.05)),
            cy + ry * math.sin(2 * math.pi * k / n) * (1 + rng.uniform(-0.05, 0.05))) for k in range(n)]
    d = f"M{f2(pts[0])}"
    for k in range(n):
        q = pts[(k + 1) % n]
        ch = math.dist(pts[k], q)
        d += f" A{ch*0.6:.1f},{ch*0.6:.1f} 0 1 1 {f2(q)}"
    return d + "Z"


def butterfly(x, y, s=1.0, rot=0, seed=0):
    def half():
        o = ""
        up = [(4, -6), (30, -70), (80, -120), (140, -132), (168, -110), (160, -60), (130, -20), (70, -2), (4, 0)]
        o += P(smooth(up, closed=True))
        inner = [(14, -10), (38, -62), (82, -100), (130, -108), (146, -92), (140, -58), (114, -28), (66, -12)]
        o += Ln(smooth(inner + [inner[0]]), 2.6)
        for (px, py) in ((80, -98), (118, -102), (142, -80), (134, -46), (100, -24)):
            o += Ln(f"M6,-4 Q{px*0.5:.0f},{py*0.55:.0f} {px},{py}", 2.2)
        for (px, py, r) in ((150, -112, 8), (158, -84, 8), (152, -54, 7), (126, -126, 7)):
            o += Ci(px, py, r, sw=2.2)
        o += Ci(92, -70, 15, sw=2.6) + Ci(92, -70, 7, sw=2.2)
        lo = [(4, 4), (60, 6), (110, 30), (120, 70), (96, 104), (60, 112), (30, 86), (12, 40)]
        o += P(smooth(lo, closed=True))
        o += Ln(smooth([(14, 12), (60, 16), (96, 40), (102, 70), (84, 92), (56, 96), (34, 74), (20, 36)]), 2.6)
        for (px, py) in ((100, 50), (90, 86), (56, 96)):
            o += Ln(f"M6,6 Q{px*0.5:.0f},{py*0.5:.0f} {px},{py}", 2.2)
        o += Ci(72, 60, 11, sw=2.4)
        return o
    h = half()
    o = h + f'<g transform="scale(-1,1)">{h}</g>'
    o += El(0, 10, 9, 52, 0) + Ci(0, -48, 11)
    for k in range(5):
        o += Ln(f"M-8,{-20 + k*14} Q0,{-14 + k*14} 8,{-20 + k*14}", 2.2)
    o += Ln("M-4,-56 C-14,-90 -30,-110 -44,-116 M4,-56 C14,-90 30,-110 44,-116", 2.6)
    o += Ci(-44, -116, 6, sw=2, fill=INK) + Ci(44, -116, 6, sw=2, fill=INK)
    return g(o, x, y, s, rot)


def bee(x, y, s=1.0, rot=0):
    o = ""
    for side in (-1, 1):
        o += El(side * 10 - 6, -34, 22, 34, side * 30, sw=SWD)
    o += El(0, 0, 44, 30)
    for xx in (-12, 8, 26):
        o += Ln(f"M{xx},-28 Q{xx+6},0 {xx},28", SWD)
    o += Ci(-46, -4, 18) + Ci(-52, -8, 4, sw=1.5, fill=INK)
    o += Ln("M-52,-20 Q-62,-40 -70,-44 M-44,-22 Q-48,-42 -54,-48", 2.2)
    o += P("M44,-4 L60,0 L44,6Z", SWD)
    return g(o, x, y, s, rot)
