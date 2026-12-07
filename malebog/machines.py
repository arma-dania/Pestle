"""Maskiner til drengeudgaven: traktor, vogn, bulldozer, gravko, rendegraver,
dumper og gummiged. Alle vender mod venstre; (x, y) = midt under hjulene/bælterne."""
import math
import random
from geo import *


def rr(x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    return (f"M{x + r:.0f},{y:.0f} H{x + w - r:.0f} Q{x + w:.0f},{y:.0f} {x + w:.0f},{y + r:.0f} V{y + h - r:.0f} "
            f"Q{x + w:.0f},{y + h:.0f} {x + w - r:.0f},{y + h:.0f} H{x + r:.0f} Q{x:.0f},{y + h:.0f} {x:.0f},{y + h - r:.0f} "
            f"V{y + r:.0f} Q{x:.0f},{y:.0f} {x + r:.0f},{y:.0f}Z")


def poly(pts):
    return "M" + " L".join(f2(p) for p in pts) + "Z"


def wheel(cx, cy, r, lugs=True):
    o = ""
    if lugs:
        n = max(12, int(r / 9))
        for k in range(n):
            a = 360 * k / n
            p = [polar(cx, cy, r * 0.93, a - 5), polar(cx, cy, r * 1.06, a - 3), polar(cx, cy, r * 1.06, a + 6),
                 polar(cx, cy, r * 0.93, a + 8)]
            o += P(poly(p), 2.4)
    o += Ci(cx, cy, r)
    o += Ci(cx, cy, r * 0.62, sw=SWD) + Ci(cx, cy, r * 0.52, sw=2.4)
    o += Ci(cx, cy, r * 0.22, sw=SWD)
    for k in range(6):
        p = polar(cx, cy, r * 0.37, 60 * k + 15)
        o += Ci(p[0], p[1], r * 0.045, sw=1.8, fill=INK)
    for k in range(int(max(8, r / 12))):
        a = 360 * k / max(8, r / 12)
        o += Ln(f"M{f2(polar(cx, cy, r * 0.66, a))} L{f2(polar(cx, cy, r * 0.9, a + 12))}", 2.0)
    return o


def smoke(x, y, s=1.0):
    o = ""
    for k, (dx, dy, r) in enumerate(((0, 0, 22), (18, -40, 30), (45, -88, 38), (80, -140, 44))):
        o += Ci(x + dx * s, y + dy * s, r * s, sw=2.6)
    return o


def window(x, y, w, h, r=14, cross=False):
    o = P(rr(x, y, w, h, r), SWD)
    o += Ln(f"M{x + w*0.15:.0f},{y + h*0.75:.0f} L{x + w*0.4:.0f},{y + h*0.2:.0f} M{x + w*0.3:.0f},{y + h*0.85:.0f} L{x + w*0.5:.0f},{y + h*0.45:.0f}", 2.0)
    if cross:
        o += Ln(f"M{x + w/2:.0f},{y:.0f} L{x + w/2:.0f},{y + h:.0f}", 2.4)
    return o


def lamp(x, y, r=18):
    return Ci(x, y, r, sw=SWD) + Ci(x, y, r * 0.5, sw=2.0)


def track(x0, x1, y_top, h, wheels=5):
    """Larvefod: afrundet bånd med ruller og slidbanemønster."""
    r = h / 2
    o = P(rr(x0, y_top, x1 - x0, h, r))
    o += P(rr(x0 + 18, y_top + 18, x1 - x0 - 36, h - 36, r - 18), SWD)
    n = int((x1 - x0) / 28)
    for k in range(n + 1):
        xx = x0 + r * 0.6 + (x1 - x0 - r * 1.2) * k / n
        o += Ln(f"M{xx:.0f},{y_top + 2:.0f} L{xx:.0f},{y_top + 16:.0f} M{xx:.0f},{y_top + h - 16:.0f} L{xx:.0f},{y_top + h - 2:.0f}", 2.2)
    o += wheel(x0 + r, y_top + r, r * 0.62, lugs=False) + wheel(x1 - r, y_top + r, r * 0.62, lugs=False)
    for k in range(1, wheels - 1):
        xx = x0 + r + (x1 - x0 - 2 * r) * k / (wheels - 1)
        o += Ci(xx, y_top + r + r * 0.12, r * 0.36, sw=SWD) + Ci(xx, y_top + r + r * 0.12, r * 0.12, sw=2.0)
    return o


# ------------------------------------------------------------------ traktor
def tractor(x, y, s=1.0, flip=False, lights=False):
    o = ""
    # udstødning og røg
    o += P(rr(-140, -400, 26, 190, 10), SWD) + P(rr(-146, -412, 38, 26, 8), SWD)
    o += smoke(-120, -440, 0.9)
    # motorhjelm
    o += P(rr(-320, -260, 360, 140, 30))
    o += P(rr(-330, -250, 40, 120, 12), SWD)  # front/kølergrill
    for k in range(5):
        o += Ln(f"M-322,{-236 + k*22} L-298,{-236 + k*22}", 2.0)
    for k in range(4):
        o += Ln(f"M{-260 + k*50},-235 L{-260 + k*50},-200", 2.4)
    o += lamp(-300, -280, 20)
    o += P(rr(-180, -205, 210, 40, 12), 2.4)
    # førerhus
    o += P("M10,-120 L10,-470 L250,-470 L270,-120Z")
    o += P(rr(-10, -500, 290, 40, 14))
    o += window(35, -440, 95, 170, 14) + window(150, -440, 95, 170, 14)
    o += Ln("M95,-300 L60,-250 M80,-300 Q95,-310 110,-300", 2.6)  # rat
    o += P(rr(0, -165, 280, 40, 10), SWD)
    o += Ln("M40,-120 L40,-60 M-20,-60 L70,-60", SWD)  # trin
    o += lamp(230, -520, 16)
    # skærm over baghjul
    o += P("M-40,-200 A190,190 0 0 1 340,-200 L340,-170 A160,160 0 0 0 -10,-170Z")
    # hjul
    o += wheel(150, -165, 165)
    o += wheel(-230, -85, 85)
    # trækkrog
    o += P(rr(300, -110, 70, 26, 8), SWD)
    if lights:
        for a in (192, 200, 208):
            pass
    return g(o, x, y, s, 0, flip)


def trailer(x, y, s=1.0, flip=False, cargo="hay", seed=0):
    """Vogn der hænger bag en traktor; (x,y) = midt under hjulene. Trækstang peger mod venstre."""
    rng = random.Random(seed)
    o = ""
    # last
    if cargo == "hay":
        for row in range(2):
            for k in range(4 - row):
                bx = -190 + k * 110 + row * 55
                by = -330 - row * 90
                o += P(rr(bx, by, 110, 90, 12))
                for j in range(3):
                    o += Ln(f"M{bx + 15 + j*30},{by + 12} q6,30 0,66", 2.0)
                o += Ln(f"M{bx + 35},{by} L{bx + 35},{by + 90} M{bx + 75},{by} L{bx + 75},{by + 90}", 2.4)
    elif cargo in ("apples", "fruit"):
        from extra import apple, pear, plum, lemon
        for k in range(14):
            fx = -200 + (k % 5) * 95 + (40 if (k // 5) % 2 else 0) + rng.uniform(-10, 10)
            fy = -280 - (k // 5) * 60 + rng.uniform(-8, 8)
            if fx > 230:
                continue
            kind = k % 4 if cargo == "fruit" else 0
            o += (apple(fx, fy, 48, rot=rng.uniform(-20, 20), leaf_side=rng.choice((-1, 1))) if kind == 0 else
                  pear(fx, fy, 42) if kind == 1 else plum(fx, fy, 42) if kind == 2 else lemon(fx, fy, 42, rot=20))
    elif cargo == "logs":
        for row in range(3):
            for k in range(4 - row):
                cx = -150 + k * 100 + row * 50
                cy = -290 - row * 80
                o += P(rr(-230, cy - 40, 480, 80, 40), SWD) if k == 0 else ""
                o += Ci(cx + 330 - 100, cy, 40, sw=SWD) + Ci(cx + 330 - 100, cy, 22, sw=2.0) + Ci(cx + 330 - 100, cy, 8, sw=1.8)
    elif cargo == "stones":
        for k in range(10):
            sx = -180 + (k % 5) * 90 + rng.uniform(-10, 10)
            sy = -280 - (k // 5) * 60
            o += P(puff_rock(sx, sy, 55, 40, seed + k), SWD)
    elif cargo == "grapes":
        for k in range(3):
            bx = -200 + k * 145
            o += P(rr(bx, -340, 135, 110, 8), SWD)
            for j in range(3):
                o += Ln(f"M{bx},{-340 + j*36 + 18} L{bx + 135},{-340 + j*36 + 18}", 2.0)
            for j in range(4):
                o += Ci(bx + 25 + j * 28, -350, 16, sw=2.2)
    # kasse
    o += P(rr(-240, -240, 500, 130, 14))
    for k in range(1, 5):
        o += Ln(f"M{-240 + k*100},-240 L{-240 + k*100},-110", 2.4)
    o += Ln("M-240,-175 L260,-175", 2.4)
    o += P(rr(-250, -112, 520, 30, 8), SWD)
    # trækstang
    o += P(poly([(-250, -95), (-380, -80), (-380, -64), (-250, -78)]), SWD)
    o += Ci(-385, -72, 14, sw=SWD)
    o += wheel(-110, -75, 75) + wheel(130, -75, 75)
    return g(o, x, y, s, 0, flip)


def puff_rock(cx, cy, rx, ry, seed):
    rng = random.Random(seed)
    pts = [(cx + rx * math.cos(2 * math.pi * k / 7) * rng.uniform(0.8, 1.1),
            cy + ry * math.sin(2 * math.pi * k / 7) * rng.uniform(0.8, 1.1)) for k in range(7)]
    return smooth(pts, closed=True)


# ------------------------------------------------------------------ bulldozer
def bulldozer(x, y, s=1.0, flip=False):
    o = ""
    # udstødning
    o += P(rr(-60, -470, 24, 170, 8), SWD) + smoke(-48, -500, 0.8)
    # krop
    o += P(poly([(-230, -170), (-230, -320), (-40, -340), (40, -340), (40, -170)]))
    for k in range(6):
        o += Ln(f"M{-210 + k*32},-310 L{-210 + k*32},-200", 2.4)
    o += lamp(-200, -350, 18)
    # førerhus
    o += P(poly([(30, -170), (30, -560), (270, -560), (300, -170)]))
    o += P(rr(10, -590, 310, 36, 12))
    o += window(60, -530, 100, 200, 12) + window(180, -530, 95, 200, 12)
    o += Ln("M120,-330 L95,-280", 2.6)
    # ripper bagpå
    o += P(poly([(300, -230), (390, -220), (400, -60), (370, -30), (360, -200), (300, -200)]), SWD)
    # skrabeblad med armene
    o += P(poly([(-230, -200), (-330, -120), (-320, -90), (-230, -150)]), SWD)
    o += P(poly([(-230, -110), (-330, -60), (-320, -35), (-230, -75)]), SWD)
    o += P("M-330,-330 Q-420,-180 -350,0 L-300,0 Q-360,-170 -290,-320Z")
    for k in range(4):
        o += Ln(f"M{-344 + k*6},{-280 + k*70} L{-306 + k*4},{-280 + k*70}", 2.2)
    # larvefod
    o += track(-260, 340, -180, 180, wheels=6)
    return g(o, x, y, s, 0, flip)


# ------------------------------------------------------------------ gravko
def excavator(x, y, s=1.0, flip=False, dig=0.0):
    """Gravemaskine på larvefødder; armen strækker sig mod venstre."""
    o = ""
    # overvogn
    o += P(rr(-120, -380, 420, 180, 24))
    for k in range(6):
        o += Ln(f"M{130 + k*25},-350 L{130 + k*25},-240", 2.4)
    o += P(rr(240, -420, 20, 50, 6), SWD) + smoke(250, -440, 0.7)
    o += P(poly([(-120, -200), (300, -200), (300, -170), (-120, -170)]), SWD)
    # førerhus
    o += P(poly([(-120, -380), (-120, -640), (60, -640), (90, -380)]))
    o += window(-95, -610, 150, 200, 14)
    o += lamp(-100, -660, 14)
    # arme: bom og stang (kraftige)
    b0 = (40, -330)
    b1 = (-300, -660 + dig * 150)
    b2 = (-480, -250 + dig * 120)
    def beam(p, q, w0, w1):
        L = math.dist(p, q)
        nx, ny = -(q[1] - p[1]) / L, (q[0] - p[0]) / L
        return poly([(p[0] + nx * w0, p[1] + ny * w0), (q[0] + nx * w1, q[1] + ny * w1),
                     (q[0] - nx * w1, q[1] - ny * w1), (p[0] - nx * w0, p[1] - ny * w0)])
    o += P(beam(b0, b1, 42, 30)) + Ln(f"M{f2(lerp(b0, b1, 0.15))} L{f2(lerp(b0, b1, 0.85))}", 2.0)
    o += P(beam(b1, b2, 30, 22))
    o += Ci(*b0, 20, sw=SWD) + Ci(*b1, 22, sw=SWD) + Ci(*b1, 8, sw=2.0)
    # hydraulik-cylindre
    c0, c1 = (-60, -230), lerp(b0, b1, 0.6)
    o += P(beam(c0, lerp(c0, c1, 0.55), 14, 14), 2.6) + P(beam(lerp(c0, c1, 0.5), c1, 8, 8), 2.4)
    c2, c3 = (b1[0] + 50, b1[1] - 50), (b2[0] + 40, b2[1] - 60)
    o += P(beam(c2, lerp(c2, c3, 0.55), 13, 13), 2.6) + P(beam(lerp(c2, c3, 0.5), c3, 7, 7), 2.4)
    # skovl med tænder
    bx, by = b2
    o += P(f"M{bx + 20},{by - 10} Q{bx + 40},{by + 120} {bx - 60},{by + 190} L{bx - 140},{by + 150} Q{bx - 120},{by + 40} {bx - 30},{by - 20}Z")
    for k in range(4):
        tx = bx - 60 - k * 22
        ty = by + 186 - k * 11
        o += P(poly([(tx, ty), (tx - 18, ty + 26), (tx - 26, ty - 4)]), 2.2)
    o += Ci(bx, by, 16, sw=SWD)
    # larvefod
    o += P(rr(-60, -175, 300, 30, 8), SWD)
    o += track(-200, 380, -150, 150, wheels=6)
    return g(o, x, y, s, 0, flip)


# ------------------------------------------------------------------ rendegraver
def backhoe(x, y, s=1.0, flip=False):
    """Rendegraver: frontlæsser foran (venstre), graveaggregat bagpå (højre)."""
    o = ""
    # graveaggregat bag (sammenfoldet)
    o += P(poly([(330, -230), (390, -250), (560, -560), (510, -590)]))
    o += Ci(360, -240, 16, sw=SWD) + Ci(535, -575, 18, sw=SWD)
    o += P(poly([(520, -590), (560, -560), (650, -300), (610, -280)]))
    o += P(f"M600,-300 Q640,-200 600,-130 L540,-150 Q560,-220 560,-290Z")
    for k in range(3):
        o += P(poly([(548 + k*18, -150 + k*6), (535 + k*18, -118 + k*6), (530 + k*18, -150 + k*6)]), 2.0)
    o += P(poly([(330, -140), (420, -140), (440, -20), (400, -20), (390, -110), (330, -110)]), SWD)  # støtteben
    o += P(rr(380, -26, 90, 22, 6), SWD)
    # krop
    o += P(rr(-260, -270, 600, 140, 24))
    o += P(rr(-80, -310, 30, 60, 8), SWD) + smoke(-66, -330, 0.6)
    for k in range(4):
        o += Ln(f"M{-230 + k*40},-250 L{-230 + k*40},-180", 2.4)
    o += lamp(-240, -290, 16)
    # førerhus
    o += P(poly([(0, -270), (0, -600), (300, -600), (320, -270)]))
    o += P(rr(-20, -630, 360, 36, 12))
    o += window(25, -570, 120, 240, 12) + window(165, -570, 125, 240, 12)
    o += lamp(20, -650, 14) + lamp(300, -650, 14)
    # frontlæsser
    o += P(poly([(-60, -250), (-20, -230), (-330, -110), (-360, -140)]))
    o += P(poly([(-120, -300), (-90, -280), (-300, -160), (-320, -190)]), 2.6)
    o += P("M-310,-210 L-470,-210 Q-500,-130 -470,-40 L-300,-40 Q-320,-110 -310,-210Z")
    for k in range(3):
        o += Ln(f"M-470,{-180 + k*45} L-310,{-180 + k*45}", 2.2)
    # hjul
    o += wheel(200, -120, 120)
    o += wheel(-160, -90, 90)
    return g(o, x, y, s, 0, flip)


# ------------------------------------------------------------------ dumper
def dump_truck(x, y, s=1.0, flip=False, load=True, seed=0):
    o = ""
    rng = random.Random(seed)
    # lad (tippet en smule) med last
    ld = poly([(-60, -200), (520, -200), (560, -470), (-40, -440)])
    if load:
        for k in range(9):
            sx = -10 + k * 62 + rng.uniform(-10, 10)
            o += P(puff_rock(sx, -460 - rng.uniform(0, 40), 50, 34, seed + k), SWD)
    o += P(ld)
    for k in range(1, 5):
        xx = -50 + k * 115
        o += Ln(f"M{xx},-205 L{xx + 4 + k*3},-435", 2.6)
    o += Ln("M-48,-300 L540,-320", 2.4)
    o += P(poly([(-40, -440), (-120, -470), (-110, -430), (-40, -410)]), SWD)  # skærm over førerhus
    # chassis
    o += P(rr(-380, -210, 960, 50, 12))
    # førerhus (foran til venstre)
    o += P("M-380,-170 L-380,-360 Q-380,-430 -320,-440 L-120,-440 L-80,-170Z")
    o += window(-340, -410, 160, 130, 14)
    o += P(rr(-400, -230, 40, 70, 10), SWD)
    o += lamp(-385, -200, 16)
    for k in range(4):
        o += Ln(f"M-396,{-222 + k*14} L-366,{-222 + k*14}", 1.8)
    o += P(rr(-150, -470, 20, 50, 6), SWD)
    # hjul
    o += wheel(-260, -105, 105) + wheel(280, -105, 105) + wheel(470, -105, 105)
    return g(o, x, y, s, 0, flip)


# ------------------------------------------------------------------ gummiged / læssemaskine
def wheel_loader(x, y, s=1.0, flip=False):
    o = ""
    # bagkrop
    o += P(rr(40, -330, 360, 190, 26))
    for k in range(5):
        o += Ln(f"M{240 + k*28},-300 L{240 + k*28},-180", 2.4)
    o += P(rr(330, -400, 24, 80, 6), SWD) + smoke(342, -420, 0.7)
    o += P(rr(380, -200, 50, 40, 10), SWD)
    # førerhus
    o += P(poly([(40, -330), (40, -620), (230, -620), (250, -330)]))
    o += P(rr(20, -650, 250, 34, 12))
    o += window(70, -590, 140, 230, 12)
    o += lamp(40, -670, 14)
    # forvogn med løftearme og skovl
    o += P(rr(-200, -280, 260, 130, 20))
    o += Ci(30, -210, 20, sw=SWD)
    o += P(poly([(-40, -280), (0, -260), (-330, -400), (-360, -380)]))
    o += P(poly([(-60, -200), (-30, -180), (-300, -300), (-320, -330)]), 2.6)
    o += P("M-320,-470 L-520,-450 Q-560,-370 -520,-280 L-330,-300 Q-350,-380 -320,-470Z")
    for k in range(3):
        o += Ln(f"M{-505 - k*4},{-420 + k*45} L-335,{-430 + k*45}", 2.2)
    o += wheel(240, -130, 130) + wheel(-140, -130, 130)
    return g(o, x, y, s, 0, flip)


# ------------------------------------------------------------------ mobilkran (ekstra)
def snowplow(x, y, s=1.0, flip=False):
    """Traktor med sneplov foran."""
    o = tractor(0, 0, 1.0)
    o += P("M-340,-260 Q-440,-150 -380,0 L-330,0 Q-380,-140 -300,-250Z")
    for k in range(3):
        o += Ln(f"M{-385 + k*6},{-200 + k*60} L{-345 + k*4},{-200 + k*60}", 2.2)
    return g(o, x, y, s, 0, flip)
