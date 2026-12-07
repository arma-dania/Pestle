"""Malesider v2: tætte, detaljerede kompositioner + lille versplade.
Bibeltekst: Bibelen 1992 (Det Danske Bibelselskab)."""
import math
import random
from geo import *
from flora import *
from fauna import *
from land import *
from render import plaque, frame_page, FONTS, METRIC, esc

S, B = "script", "big"


def cattail(x, y, h, lean=0, leafy=True):
    tip = (x + lean, y - h)
    o = ""
    if leafy:
        o += Blade((x, y), (x - lean * 0.6 - 40, y - h * 0.75), 34, -0.15, "blade").shape(SWD)
        o += Blade((x, y), (x + lean * 0.3 + 50, y - h * 0.6), 30, 0.12, "blade").shape(SWD)
    o += Ln(f"M{x},{y} Q{x + lean*0.3:.0f},{y - h*0.5:.0f} {f2(tip)}", SW)
    c = lerp((x, y), tip, 0.8)
    o += El(c[0], c[1], 20, h * 0.12, math.degrees(math.atan2(lean, h)))
    return o


def flower_row(x0, x1, y, seed, sizes=(110, 170), kinds=("daisy", "rose", "anemone"), n=6, leaves=True):
    rng = random.Random(seed)
    o = ""
    items = []
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / n + rng.uniform(-50, 50)
        items.append((y + rng.uniform(-60, 60), x, rng.choice(kinds), rng.uniform(*sizes)))
    for (yy, x, k, r) in sorted(items):
        if leaves:
            for side in (-1, 1):
                o += leaf((x, yy + r * 0.6), (x + side * r * 1.3, yy + r * 0.25 + rng.uniform(-30, 30)), r * 0.55,
                          bend=side * 0.12, veins=3)
        if k == "daisy":
            o += daisy(x, yy, r, rot=rng.uniform(0, 30), seed=rng.randint(0, 99))
        elif k == "rose":
            o += rose(x, yy, r * 0.85, rot=rng.uniform(0, 70), seed=rng.randint(0, 99))
        elif k == "anemone":
            o += anemone(x, yy, r * 0.85, rot=rng.uniform(0, 60), seed=rng.randint(0, 99))
        else:
            o += sunflower(x, yy, r * 1.1, rot=rng.uniform(0, 20), seed=rng.randint(0, 99))
    return o


def grasses(x0, x1, y0, y1, n, seed, h=(90, 150)):
    rng = random.Random(seed)
    return "".join(grass_tuft(rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(*h), n=rng.randint(6, 10),
                              seed=rng.randint(0, 999)) for _ in range(n))


# =========================================================== 1. Salme 23,1-2
def page_sl23():
    a = ""
    a += sun(300, 320, 120)
    a += cloud(1720, 600, 420, 110, seed=3)
    a += flying_bird(1650, 300, 0.9) + flying_bird(1780, 360, 0.7) + flying_bird(1540, 380, 0.6)
    a += hill_fields([(110, 930), (450, 840), (900, 900), (1400, 800), (1990, 880)], 1500, seed=2, rows=3)
    a += leafy_tree(560, 900, 260, seed=3) + leafy_tree(1500, 830, 220, seed=4)
    a += P(smooth([(110, 1330), (600, 1180), (1200, 1250), (1990, 1130)]) + " L1990,2860 L110,2860Z")
    # bækken
    left = [(980, 1235), (900, 1380), (1000, 1560), (760, 1780), (480, 1960), (330, 2250), (110, 2420)]
    right = [(110, 2860), (620, 2860), (690, 2500), (880, 2150), (1180, 1900), (1240, 1650), (1130, 1450), (1080, 1225)]
    a += P(smooth(left) + " L" + f2(right[0]) + smooth(right, start_cmd=False) + "Z")
    for (x0, x1, y, rows) in ((960, 1100, 1330, 2), (900, 1150, 1600, 2), (650, 1000, 1880, 2), (380, 760, 2150, 3), (150, 600, 2500, 4)):
        a += waves_band(x0, x1, y, amp=12, period=80, rows=rows, gap=40)
    for i, (sx, sy, w) in enumerate(((1250, 1700, 110), (1210, 1830, 80), (900, 2200, 130), (720, 2420, 110),
                                     (450, 1900, 100), (290, 2150, 120), (850, 1420, 70))):
        a += stone(sx, sy, w, w * 0.55, seed=i)
    for (x, y, h, ln) in ((320, 2200, 300, -30), (380, 2230, 250, 40), (980, 2240, 320, 20), (1040, 2260, 260, -40)):
        a += cattail(x, y, h, ln)
    a += sheep(620, 1460, 0.95, flip=True, lying=True, seed=5)
    a += grasses(1200, 1950, 1350, 2700, 9, seed=7)
    a += sheep(1560, 1620, 1.05, seed=2)
    a += sheep(1450, 2250, 1.75, seed=4)
    a += sheep(1830, 2000, 0.8, flip=True, seed=6)
    a += butterfly(1050, 2500, 0.8, rot=-15)
    a += flower_row(700, 1990, 2760, seed=11, n=6, sizes=(120, 160))
    p, _ = plaque(1050, 330, [("Herren er min hyrde, jeg lider ingen nød,", S),
                              ("han lader mig ligge i grønne enge,", S),
                              ("han leder mig til det stille vand.", S)], "SALME 23,1-2", size=46)
    return frame_page(a + p)


# =========================================================== 7. Filipperbrevet 4,4
def page_fil4():
    a = ""
    rng = random.Random(44)
    a += berries((140, 1350), (420, 1050), seed=1, r=22) + berries((1990, 900), (1700, 700), seed=2, r=22)
    a += berries((1990, 2300), (1720, 2050), seed=3, r=22) + berries((110, 2400), (380, 2150), seed=4, r=22)
    stems = [[(380, 2860), (420, 2400), (360, 1900), (420, 1500)], [(1050, 2860), (1000, 2500), (1080, 2150)],
             [(1700, 2860), (1650, 2300), (1720, 1700)], [(700, 2860), (760, 2600), (720, 2350)]]
    for st in stems:
        a += stem(st, 26)
    for (b0, b1, w, bd) in (((410, 2200), (90, 2000), 300, -0.15), ((390, 1800), (720, 1640), 280, 0.12),
                            ((1020, 2600), (1340, 2450), 300, 0.15), ((1660, 2400), (1990, 2250), 300, 0.12),
                            ((1680, 2100), (1380, 1950), 280, -0.15), ((760, 2650), (430, 2620), 260, 0.15),
                            ((1020, 2400), (720, 2300), 240, -0.1)):
        a += leaf(b0, b1, w, bend=bd, veins=5)
    a += sunflower(1720, 1600, 300, rot=5, seed=1)
    a += sunflower(420, 1420, 330, rot=12, seed=2)
    a += sunflower(1080, 2080, 300, rot=3, seed=3)
    a += sunflower(720, 2330, 220, rot=8, seed=4)
    a += sunflower(260, 2700, 260, seed=5) + sunflower(1500, 2750, 280, seed=6) + sunflower(1950, 2650, 200, seed=7)
    a += sunflower(300, 330, 210, seed=8) + sunflower(1880, 260, 230, seed=9)
    a += leaf((440, 420), (750, 520), 200, 0.15) + leaf((1700, 360), (1450, 540), 200, -0.12)
    a += daisy(760, 900, 120, seed=3) + daisy(1380, 950, 130, seed=4) + rose(1050, 1450, 130, seed=5)
    a += leaf((1050, 1540), (800, 1650), 150, -0.1) + leaf((1060, 1540), (1300, 1650), 150, 0.1)
    a += butterfly(700, 1150, 0.9, rot=-20) + bee(1420, 1250, 1.0, rot=10)
    # gren med fugl
    a += stem([(1990, 1180), (1760, 1150), (1520, 1190)], 20)
    a += leaf((1600, 1175), (1500, 1080), 90, 0.1, veins=2) + leaf((1850, 1160), (1900, 1060), 90, -0.1, veins=2)
    a += songbird(1690, 1145, 1.0, flip=True)
    p, _ = plaque(1050, 560, [("GLÆD JER", B), ("altid i Herren!", S), ("Jeg siger atter: Glæd jer!", S)],
                  "FILIPPERBREVET 4,4", size=52, big=1.7)
    return frame_page(a + p)


def lily_plant(x, base, h, heads, seed=0):
    """Høj lilje: stilk med smalle blade og blomster i toppen. heads: (dx, dy, L, ang, kind)."""
    rng = random.Random(seed)
    top = (x + rng.uniform(-30, 30), base - h)
    o = stem([(x, base), (x - 15, base - h * 0.4), (x + 20, base - h * 0.75), top], 18)
    for k in range(4):
        t = 0.12 + k * 0.16
        p = (x + 5 * math.sin(t * 6), base - h * t)
        side = -1 if k % 2 == 0 else 1
        tip = (p[0] + side * 300, p[1] - rng.uniform(120, 220))
        b = Blade(p, tip, 80, bend=side * 0.15, profile="lance")
        o += b.shape() + b.midrib(0.05, 0.9)
    for (dx, dy, L, ang, kind) in heads:
        hp = (top[0] + dx, top[1] + dy)
        o += Ln(f"M{f2(top)} Q{top[0] + dx*0.3:.0f},{top[1] + dy*0.2 - 30:.0f} {f2(hp)}", SW)
        if kind == "bud":
            o += lily_bud(hp, polar(hp[0], hp[1], L, ang), L * 0.28)
        else:
            o += lily_side(hp, ang, L, seed=int(dx + dy))
    return o


# =========================================================== 2. Salme 121,1-2
def page_sl121():
    a = ""
    a += sun(1300, 700, 130)
    a += cloud(400, 600, 460, 115, seed=1) + cloud(1750, 560, 360, 95, seed=3)
    a += flying_bird(820, 640, 0.9) + flying_bird(930, 580, 0.7) + flying_bird(1560, 420, 0.7, flip=True)
    a += mountains([(110, 1080), (360, 800), (640, 1000), (920, 690), (1180, 930), (1500, 760), (1790, 980), (1990, 850)], 1750, seed=2)
    a += mountains([(110, 1300), (480, 1020), (830, 1290), (1210, 1070), (1580, 1330), (1880, 1110), (1990, 1200)], 1850, seed=5)
    rng = random.Random(4)
    for i in range(22):
        x = 120 + i * 88 + rng.uniform(-20, 20)
        a += pine(x, 1800 + rng.uniform(-25, 25), rng.uniform(170, 250), seed=i)
    a += P(smooth([(110, 1780), (600, 1700), (1100, 1760), (1600, 1720), (1990, 1760)]) + " L1990,2860 L110,2860Z")
    # sti op mod bjergene
    l = [(1050, 1760), (1000, 1900), (1100, 2100), (900, 2400), (760, 2860)]
    r = [(1220, 2860), (1180, 2450), (1260, 2120), (1110, 1890), (1080, 1760)]
    a += P(smooth(l) + " L" + f2(r[0]) + smooth(r, start_cmd=False) + "Z")
    for i, (sx, sy) in enumerate(((960, 2700), (1100, 2580), (1000, 2420), (1150, 2280), (1080, 2120), (1150, 1960), (1060, 1840))):
        a += stone(sx, sy, 90 - i * 8, 45 - i * 4, seed=i)
    a += grasses(300, 900, 1850, 2450, 8, seed=3) + grasses(1300, 1800, 1850, 2450, 8, seed=4)
    a += flower_row(350, 850, 2150, seed=6, n=3, sizes=(80, 100), leaves=False)
    a += flower_row(1350, 1750, 2200, seed=7, n=3, sizes=(80, 100), leaves=False)
    a += pine(260, 2860, 1350, w=500, seed=8) + pine(1840, 2860, 1450, w=520, seed=9)
    a += fern((520, 2860), (760, 2450), seed=1) + fern((1580, 2860), (1360, 2450), seed=2)
    a += flower_row(560, 1550, 2800, seed=8, n=5, sizes=(110, 150))
    p, _ = plaque(1050, 330, [("Jeg løfter mine øjne mod bjergene,", S), ("hvorfra kommer min hjælp?", S),
                              ("Min hjælp kommer fra Herren,", S), ("himlens og jordens skaber.", S)], "SALME 121,1-2", size=46)
    return frame_page(a + p)


# =========================================================== 3. Esajas 40,31
def page_es40():
    a = ""
    a += sun(1760, 700, 110)
    a += cloud(330, 760, 420, 110, seed=2) + cloud(380, 1650, 520, 130, seed=4) + cloud(1700, 1600, 480, 120, seed=6)
    a += mountains([(110, 1900), (400, 1560), (720, 1800), (1050, 1500), (1380, 1820), (1700, 1580), (1990, 1850)], 2400, seed=9)
    a += mountains([(110, 2150), (550, 1900), (950, 2180), (1400, 1950), (1990, 2200)], 2500, seed=3)
    a += eagle(1050, 1180, 1.08)
    rng = random.Random(9)
    a += P(smooth([(110, 2380), (700, 2300), (1300, 2360), (1990, 2290)]) + " L1990,2860 L110,2860Z")
    for i in range(10):
        x = 400 + i * 140 + rng.uniform(-30, 30)
        a += pine(x, 2420 + rng.uniform(-20, 20), rng.uniform(180, 240), seed=i)
    a += pine(230, 2860, 1000, w=380, seed=1) + pine(1870, 2860, 1100, w=400, seed=2)
    a += grasses(400, 1700, 2560, 2700, 8, seed=5)
    a += flower_row(430, 1680, 2780, seed=31, n=5, sizes=(110, 150))
    p, _ = plaque(1050, 340, [("Men de, der håber på Herren, får nye kræfter,", S),
                              ("de får vinger som ørne.", S),
                              ("De løber uden at blive trætte, de vandrer uden at udmattes.", S)], "ESAJAS 40,31", size=42)
    return frame_page(a + p)


# =========================================================== 4. Matthæus 6,28-29
def page_matt6():
    a = ""
    a += cloud(1700, 640, 380, 100, seed=1) + cloud(350, 700, 340, 90, seed=3)
    for (x, y, s, f) in ((700, 640, 0.9, False), (820, 720, 0.7, False), (1300, 600, 0.8, True), (1450, 700, 0.6, True)):
        a += flying_bird(x, y, s, f)
    a += hill_fields([(110, 1080), (600, 980), (1100, 1050), (1600, 960), (1990, 1030)], 1700, seed=6, rows=3)
    a += leafy_tree(300, 1030, 260, seed=2) + leafy_tree(1750, 980, 300, seed=5)
    a += P(smooth([(110, 1480), (900, 1400), (1990, 1460)]) + " L1990,2860 L110,2860Z")
    a += grasses(150, 1950, 1480, 1650, 12, seed=2, h=(60, 100))
    a += lily_plant(1500, 2860, 1000, [(-60, 20, 400, -150, "lily"), (60, -40, 360, -30, "lily"), (0, -80, 260, -90, "bud")], seed=5)
    a += lily_plant(550, 2860, 1050, [(-70, 30, 420, -160, "lily"), (70, -20, 380, -25, "lily"), (0, -90, 280, -95, "bud")], seed=1)
    a += lily_plant(1050, 2860, 1300, [(-60, 30, 440, -150, "lily"), (70, 10, 420, -30, "lily"), (0, -80, 300, -90, "bud")], seed=2)
    a += butterfly(1820, 1500, 0.8, rot=-15) + butterfly(260, 1650, 0.75, rot=12) + bee(1300, 2100, 0.9)
    a += flower_row(150, 1950, 2720, seed=61, n=7, sizes=(100, 140), kinds=("anemone", "daisy"))
    p, _ = plaque(1050, 340, [("Læg mærke til, hvordan markens liljer gror;", S),
                              ("de arbejder ikke og spinder ikke. Men jeg siger jer:", S),
                              ("End ikke Salomo i al sin pragt var klædt som en af dem.", S)], "MATTHÆUS 6,28-29", size=42)
    return frame_page(a + p)


# =========================================================== 5. Klagesangene 3,22-23
def page_klag3():
    a = ""
    cx, cy = 1050, 1560
    a += ray_fan(cx, cy, 380, 2200, 34, 180, 360)
    a += sun(cx, cy, 300, n=20)
    a += cloud(380, 1250, 380, 95, seed=2) + cloud(1720, 1180, 400, 100, seed=7)
    a += flying_bird(620, 1000, 1.0) + flying_bird(760, 920, 0.8) + flying_bird(1450, 950, 0.9, flip=True)
    a += hill_fields([(110, 1600), (500, 1480), (1050, 1580), (1600, 1470), (1990, 1560)], 2860, seed=4, rows=4)
    a += leafy_tree(420, 1500, 300, seed=3) + pine(1600, 1490, 260) + pine(1700, 1500, 220)
    a += grasses(150, 1950, 2250, 2400, 10, seed=4)
    a += flower_row(150, 1950, 2450, seed=12, n=7, sizes=(110, 140), kinds=("daisy", "anemone"))
    a += flower_row(110, 1990, 2730, seed=13, n=6, sizes=(170, 210), kinds=("rose",))
    p, _ = plaque(1050, 340, [("Herrens troskab er ikke hørt op,", S), ("hans barmhjertighed er ikke forbi,", S),
                              ("den er ny hver morgen; din trofasthed er stor.", S)], "KLAGESANGENE 3,22-23", size=46)
    return frame_page(a + p)


# =========================================================== 6. Johannes 3,16
def page_joh3():
    a = ""
    cx, cy = 1050, 1420
    a += ray_fan(cx, cy, 120, 2300, 48)

    def hp(t, s=56):
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        return (cx + x * s, cy - y * s - 40)
    outer = smooth([hp(2 * math.pi * k / 120, 60) for k in range(120)], closed=True)
    inner = smooth([hp(2 * math.pi * k / 120, 52) for k in range(120)], closed=True)
    a += P(outer, 6) + P(inner, 4)
    # inde i hjertet: kors på en bakke i solopgang
    ins = ray_fan(1050, 2000, 60, 1200, 30, 180, 360)
    ins += P(smooth([(400, 2060), (800, 1960), (1050, 1930), (1300, 1960), (1700, 2060)]) + " L1700,2400 L400,2400Z")
    ins += P("M1025,1480 L1075,1480 L1075,1945 L1025,1945Z") + P("M910,1590 L1190,1590 L1190,1640 L910,1640Z")
    ins += Ln("M1040,1500 L1040,1580 M1058,1660 L1058,1920 M935,1615 L1010,1615 M1095,1610 L1170,1610", 2.2)
    ins += grasses(700, 1400, 2000, 2060, 6, seed=1, h=(50, 80))
    a += f'<clipPath id="hj"><path d="{inner}"/></clipPath><g clip-path="url(#hj)">{ins}</g>'
    a += Ln(inner, 4)
    rng = random.Random(316)
    N = 40
    for i in range(N):
        t = 2 * math.pi * i / N
        p = hp(t, 56)
        q = hp(t + 0.02, 56)
        tang = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
        side = 1 if i % 2 else -1
        a += leaf(p, polar(p[0], p[1], 150, tang + side * 45), 70, bend=side * 0.1, veins=3)
    for i in range(12):
        t = 2 * math.pi * i / 12 + 0.26
        p = hp(t, 56)
        k = i % 3
        if k == 0:
            a += rose(p[0], p[1], 130, rot=i * 20, seed=i)
        elif k == 1:
            a += daisy(p[0], p[1], 105, rot=i * 9, seed=i)
        else:
            a += anemone(p[0], p[1], 100, rot=i * 13, seed=i)
    a += rose(cx, cy - 18 * 56 * 0 - 5 * 56 + 30, 120, seed=99) if False else ""
    for (x, y) in ((290, 300), (1810, 300), (280, 2650), (1820, 2650)):
        a += rose(x, y, 160, seed=int(x + y))
    a += butterfly(1050, 2700, 0.9)
    p, _ = plaque(1050, 1190, [("For således elskede Gud verden,", S), ("at han gav sin enbårne søn,", S),
                               ("for at enhver, som tror på ham,", S), ("ikke skal fortabes,", S),
                               ("men have evigt liv.", S)], "JOHANNES 3,16", size=42)
    return frame_page(a + p)


# =========================================================== 8. Johannes 15,5
def page_joh15():
    a = ""
    rng = random.Random(155)
    vines = [[(110, 2860), (300, 2500), (250, 2000), (420, 1500), (300, 1000), (450, 500), (110, 200)],
             [(300, 2350), (700, 2200), (1100, 2350), (1500, 2150), (1990, 2250)],
             [(420, 1500), (800, 1700), (1300, 1600), (1700, 1750), (1990, 1650)],
             [(300, 1000), (700, 800), (1200, 900), (1600, 700), (1990, 800)],
             [(450, 500), (900, 300), (1400, 350), (1990, 200)],
             [(1990, 2860), (1700, 2600), (1500, 2860)]]
    for k, v in enumerate(vines):
        a += stem(v, 34 if k == 0 else 22)
    for (x, y, rot, fl) in ((620, 2100, 0, False), (1350, 1580, 0, True), (900, 720, 10, False), (1500, 330, 0, True),
                            (1800, 2120, 0, True), (700, 1700, 0, False)):
        a += tendril(x, y, 160, rot, fl)
    leaves = [(250, 2650, 210), (600, 2350, 180), (1050, 2450, 200), (1450, 2400, 190), (1850, 2450, 210),
              (200, 1800, 190), (850, 1850, 180), (1550, 1900, 200), (180, 1250, 200), (700, 1050, 170),
              (1350, 1050, 190), (1820, 1050, 180), (250, 700, 180), (750, 380, 170), (1250, 560, 190), (1750, 480, 200),
              (1100, 1950, 160)]
    for (x, y, R) in leaves:
        a += grape_leaf(x, y, R, rot=rng.uniform(-30, 30), seed=x)
    for (x, y, s) in ((500, 1250, 1.3), (1000, 1150, 1.4), (1550, 1250, 1.3), (450, 2050, 1.2), (1300, 2000, 1.4),
                      (1750, 2550, 1.2), (900, 2560, 1.2), (500, 620, 1.0), (1500, 620, 1.0), (1800, 1400, 1.1)):
        a += grape_cluster(x, y, s, seed=int(x * y))
    p, _ = plaque(1050, 1580, [("Jeg er vintræet, I er grenene.", S), ("Den, der bliver i mig, og jeg i ham,", S),
                               ("han bærer megen frugt;", S), ("for skilt fra mig kan I slet intet gøre.", S)],
                  "JOHANNES 15,5", size=46)
    return frame_page(a + p)


# =========================================================== 9. Salme 19,2
def page_sl19():
    a = ""
    rng = random.Random(192)
    # Van Gogh-agtige hvirvelbånd på himlen
    for (y0, amp, ph) in ((700, 50, 0), (900, 60, 1.5), (1600, 55, 0.7), (1800, 45, 2.2)):
        ptsl = [(x, y0 + amp * math.sin(x / 210 + ph)) for x in range(110, 2000, 40)]
        a += Ln(smooth(ptsl), SWD)
    for (x, y, r, cw) in ((620, 800, 90, 1), (1450, 820, 110, -1), (900, 1700, 100, -1), (1650, 1680, 80, 1), (300, 1720, 70, 1)):
        a += swirl(x, y, r, 1.8, SWD, cw) + swirl(x, y, r * 1.35, 0.6, 2.4, cw)
    a += moon(380, 390, 210, rot=-20)
    taken = [(1050, 1240, 760, 260), (380, 390, 260, 260), (1050, 2350, 1100, 520)]

    def free(x, y, m):
        return all(not (abs(x - cx) < hw + m and abs(y - cy) < hh + m) for (cx, cy, hw, hh) in taken)
    placed, tries = 0, 0
    while placed < 46 and tries < 6000:
        tries += 1
        x, y = rng.uniform(170, 1930), rng.uniform(170, 1900)
        R = rng.choice((32, 42, 55, 70, 85))
        if not free(x, y, R + 14):
            continue
        taken.append((x, y, R, R))
        a += star(x, y, R, rot=rng.uniform(-20, 20)) if rng.random() < 0.65 else sparkle(x, y, R)
        placed += 1
    a += hill_fields([(110, 2050), (500, 1950), (1000, 2030), (1500, 1920), (1990, 2000)], 2600, seed=3, rows=3)
    for x, h in ((1550, 330), (1680, 400), (1820, 340), (1930, 380)):
        a += pine(x, 2000 + rng.uniform(-10, 20), h, seed=x)
    a += leafy_tree(330, 2020, 380, seed=4) + leafy_tree(560, 2000, 300, seed=7)
    a += P(smooth([(110, 2560), (800, 2470), (1500, 2540), (1990, 2480)]) + " L1990,2860 L110,2860Z")
    a += grasses(150, 1950, 2600, 2700, 10, seed=8)
    a += flower_row(200, 1900, 2770, seed=91, n=7, sizes=(100, 140))
    p, _ = plaque(1050, 1240, [("Himlen fortæller om Guds herlighed,", S),
                               ("hvælvingen beretter om hans hænders værk.", S)], "SALME 19,2", size=50)
    return frame_page(a + p)


# =========================================================== 10. Matthæus 11,28
def page_matt11():
    a = ""
    a += cloud(1550, 760, 400, 100, seed=3) + flying_bird(1250, 700, 0.8) + flying_bird(1350, 640, 0.6)
    a += hill_fields([(110, 1250), (700, 1150), (1300, 1220), (1990, 1120)], 1800, seed=5, rows=3)
    a += pine(1500, 1170, 230) + pine(1610, 1160, 280) + leafy_tree(1850, 1150, 280, seed=8)
    a += P(smooth([(110, 1700), (1000, 1600), (1990, 1680)]) + " L1990,2860 L110,2860Z")
    # stort træ
    tx, base = 480, 2500
    a += tapered_stem([(tx, base), (tx + 10, 2100), (tx - 20, 1700), (tx + 10, 1350)], 190, 120)
    a += P(f"M{tx-150},{base+40} Q{tx-60},{base-60} {tx-90},{base-20} L{tx+90},{base-20} Q{tx+60},{base-60} {tx+170},{base+40}Z", SWD)
    a += Ln("M440,2450 Q450,2200 430,1900 M520,2400 Q530,2150 510,1950 M470,2300 Q480,2100 470,1950", 2.4)
    a += tapered_stem([(tx - 10, 1500), (tx - 150, 1300), (tx - 260, 1150)], 70, 30)
    a += tapered_stem([(tx + 20, 1450), (tx + 200, 1320), (tx + 360, 1220)], 70, 30)
    rng = random.Random(28)
    blobs = [(480, 900, 330), (220, 1050, 230), (760, 1020, 250), (330, 640, 240), (650, 640, 250), (480, 420, 230),
             (180, 760, 200), (820, 800, 200)]
    for (bx, by, br) in blobs:
        a += P(puff_d(bx, by, br, br * 0.85, 11, seed=int(bx + by)))
        for k in range(3):
            ax, ay = bx + rng.uniform(-0.5, 0.3) * br, by + rng.uniform(-0.4, 0.4) * br
            a += Ln(f"M{ax:.0f},{ay:.0f} a{br*0.15:.0f},{br*0.15:.0f} 0 0 1 {br*0.26:.0f},0", 2.4)
    # gren med rede
    a += tapered_stem([(tx + 70, 1750), (tx + 260, 1680), (tx + 420, 1640)], 50, 22)
    a += leaf((tx + 380, 1645), (tx + 480, 1560), 70, 0.1, veins=2) + leaf((tx + 300, 1665), (tx + 360, 1760), 70, -0.1, veins=2)
    nx, ny = tx + 330, 1640
    a += P(f"M{nx-110},{ny-10} Q{nx},{ny+90} {nx+110},{ny-10} Q{nx+95},{ny-55} {nx},{ny-55} Q{nx-95},{ny-55} {nx-110},{ny-10}Z")
    for k in range(3):
        a += Ln(f"M{nx-95+k*10},{ny-5+k*16} Q{nx},{ny+28+k*14} {nx+95-k*10},{ny-5+k*16}", 2.2)
    a += songbird(nx, ny - 40, 0.62, flip=True)
    # dam
    a += P(smooth([(1080, 2300), (1250, 2180), (1550, 2170), (1850, 2230), (1960, 2380), (1750, 2520), (1350, 2540), (1110, 2450)], closed=True))
    a += waves_band(1180, 1500, 2280, amp=10, period=80, rows=2, gap=36) + waves_band(1500, 1850, 2380, amp=10, period=80, rows=2, gap=36)
    for (x, y, r) in ((1300, 2440, 70), (1650, 2290, 60)):
        a += P(f"M{x},{y} L{x + r*0.9:.0f},{y - r*0.3:.0f} A{r},{r*0.45} 0 1 1 {x + r*0.9:.0f},{y + r*0.2:.0f}Z", SWD)
    a += anemone(1450, 2440, 55, seed=3)
    for i, (sx, sy, w) in enumerate(((1090, 2470, 120), (1820, 2520, 130), (1950, 2420, 90), (1200, 2540, 90))):
        a += stone(sx, sy, w, w * 0.5, seed=i)
    for (x, h, ln) in ((1780, 420, 30), (1850, 380, -20), (1920, 460, 10), (1110, 360, -30)):
        a += cattail(x, 2450, h, ln)
    a += sheep(800, 2250, 1.05, flip=True, lying=True, seed=3)
    a += butterfly(1250, 1880, 0.85, rot=12) + butterfly(1700, 1950, 0.7, rot=-18)
    a += grasses(150, 1950, 2580, 2720, 10, seed=6)
    a += flower_row(160, 1950, 2780, seed=111, n=7, sizes=(100, 140))
    p, _ = plaque(1430, 380, [("Kom til mig, alle I, som slider", S), ("jer trætte og bærer tunge byrder,", S),
                              ("og jeg vil give jer hvile.", S)], "MATTHÆUS 11,28", size=46)
    return frame_page(a + p)


# =========================================================== forside og indhold
def tline(x, y, txt, style, size, anchor="middle"):
    fam = FONTS[style][0]
    if style == "big":
        return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-size="{size}" letter-spacing="{size*0.03:.1f}" '
                f'fill="#fff" stroke="{INK}" stroke-width="{size*0.03:.1f}" stroke-linejoin="round">{esc(txt)}</text>')
    ls = f' letter-spacing="{size*0.12:.1f}"' if style == "ref" else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-size="{size}"{ls} fill="{INK}">{esc(txt)}</text>'


def page_cover():
    a = ray_fan(1050, 1250, 300, 2300, 44)
    cx, cy, R = 1050, 1250, 640
    rng = random.Random(1)
    for i in range(40):
        t = 360 * i / 40
        p = polar(cx, cy, R, t)
        for side in (1, -1):
            a += leaf(p, polar(p[0], p[1], 190, t + 90 + side * 55), 90, bend=side * 0.1, veins=3)
    for i in range(12):
        p = polar(cx, cy, R, 30 * i + 8)
        k = i % 3
        a += (sunflower(p[0], p[1], 150, rot=i * 7, seed=i) if k == 0 else rose(p[0], p[1], 130, rot=i * 11, seed=i)
              if k == 1 else daisy(p[0], p[1], 120, seed=i))
    a += Ci(cx, cy, 520, sw=6) + Ci(cx, cy, 500, sw=3)
    a += tline(1050, 1170, "MALEBOG", "big", 210)
    a += tline(1050, 1320, "Tyve elskede bibelvers", "script", 86)
    a += tline(1050, 1430, "til at farvelægge", "script", 80)
    a += Ln("M850,1500 L1250,1500", 3) + tline(1050, 1590, "BIBELEN 1992", "ref", 70)
    a += songbird(1050, 470, 1.5)
    a += butterfly(300, 2200, 1.0, rot=-15) + butterfly(1800, 2250, 0.9, rot=15)
    a += flower_row(150, 1950, 2780, seed=5, n=7, sizes=(110, 150), kinds=("daisy", "rose", "anemone", "sun"))
    a += P("M420,2300 H1680 Q1720,2300 1720,2340 V2520 Q1720,2560 1680,2560 H420 Q380,2560 380,2520 V2340 Q380,2300 420,2300Z", 6)
    a += tline(1050, 2390, "Denne malebog tilhører:", "script", 64) + Ln("M500,2500 L1600,2500", 3)
    return frame_page(a)


def page_info(entries, title="Indhold", footer_flowers=True):
    a = tline(1050, 360, title, "big", 140)
    half = (len(entries) + 1) // 2
    for i, (ref, first) in enumerate(entries, 1):
        col = 0 if i <= half else 1
        row = (i - 1) % half
        x = 200 + col * 900
        y = 520 + row * 150
        a += tline(x, y, f"{i}.", "script", 52, anchor="start")
        a += tline(x + 80, y, ref, "ref", 64, anchor="start")
        fl = first if len(first) <= 34 else first[:32].rsplit(" ", 1)[0].rstrip(",;:") + " …"
        a += f'<text x="{x + 80}" y="{y + 56}" font-family="Kalam" font-size="36" fill="{INK}">{esc(fl)}</text>'
    y = 520 + half * 150
    a += Ln(f"M330,{y-30} L1770,{y-30}", 3)
    note = ["Bibelcitaterne er gengivet efter Bibelen,", "den autoriserede danske oversættelse fra 1992.",
            "© Det Danske Bibelselskab.", "Tip: Print siderne på kraftigt papir (120–160 g)",
            "og brug farveblyanter eller tuschpenne."]
    for k, t in enumerate(note):
        a += f'<text x="1050" y="{y+50+k*60}" text-anchor="middle" font-family="Kalam" font-size="42" fill="{INK}">{esc(t)}</text>'
    if footer_flowers:
        a += flower_row(250, 1850, 2750, seed=9, n=5, sizes=(90, 110))
    return frame_page(a)
