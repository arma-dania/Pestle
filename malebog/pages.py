"""De ti malesider + forside og kildeside. Bibeltekst: Bibelen 1992 (Det Danske Bibelselskab)."""
import math
import random
from prims import *
from render import panel, frame_page, verse_text, FX0, FY0, FX1, FY1, FONTS, METRIC, esc

S, B = "script", "big"


def meadow(x0, x1, y0, y1, seed, n_flowers=6, kinds=("daisy", "rose"), grass_n=10, size=(95, 130)):
    rng = random.Random(seed)
    o = ""
    for _ in range(grass_n):
        o += grass(rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(50, 90), n=rng.randint(5, 8), seed=rng.randint(0, 999))
    items = []
    for i in range(n_flowers):
        fx = x0 + (x1 - x0) * (i + 0.5) / n_flowers + rng.uniform(-40, 40)
        fy = rng.uniform(y0, y1)
        items.append((fy, fx))
    for fy, fx in sorted(items):
        k = rng.choice(kinds)
        r = rng.uniform(*size)
        o += line(f"M{fx:.0f},{fy:.0f} Q{fx+10:.0f},{fy+r*0.8:.0f} {fx-5:.0f},{fy+r*1.6:.0f}", sw=SW)
        o += leaf(fx - 2, fy + r * 1.1, r * 0.9, rng.choice((-150, -30)), veins=False)
        if k == "daisy":
            o += daisy(fx, fy, r, seed=rng.randint(0, 99), rot=rng.uniform(0, 30))
        else:
            o += wild_rose(fx, fy, r * 0.9, rot=rng.uniform(0, 70))
    return o


# ------------------------------------------------------------------ 1. Salme 23
def page_sl23():
    rng = random.Random(23)
    a = ""
    a += sun(260, 330, 105)
    a += cloud(1780, 300, 330, 90, seed=2) + cloud(250, 1180, 300, 80, seed=5)
    a += flying_bird(1850, 560, 0.9) + flying_bird(1760, 640, 0.7) + flying_bird(1900, 700, 0.6)
    # fjerne bakker
    a += path("M110,1700 L110,1470 Q500,1360 900,1460 Q1400,1580 1990,1420 L1990,1700Z")
    a += pine(1650, 1520, 220) + pine(1760, 1500, 170) + round_tree(420, 1450, 260, seed=3) + round_tree(560, 1470, 200, seed=4)
    a += path("M110,2860 L110,1640 Q700,1520 1200,1600 Q1600,1660 1990,1560 L1990,2860Z")
    # bæk ('det stille vand')
    a += path("M1080,1610 C1000,1700 1180,1800 1020,1920 C860,2040 560,2050 520,2250 C480,2450 260,2550 110,2600 "
              "L110,2860 L560,2860 C700,2620 780,2450 900,2280 C1030,2100 1240,1980 1200,1860 C1170,1760 1200,1680 1150,1610Z")
    for (x0, x1, y) in ((960, 1110, 1760), (720, 960, 2030), (580, 820, 2250), (300, 620, 2520), (200, 520, 2700), (400, 620, 2800)):
        a += waves(x0, x1, y, amp=9, period=60)
    for i, (sx, sy) in enumerate(((1205, 1700), (1225, 1860), (930, 2120), (880, 2330), (560, 2600), (470, 2090), (440, 2300))):
        a += stone(sx, sy, rng.uniform(60, 95), rng.uniform(34, 48), seed=i)
    for cx, cy, h in ((1010, 2250, 230), (1060, 2280, 200), (420, 2160, 210)):
        a += cattail(cx, cy, h, lean=rng.uniform(-40, 40))
    a += sheep(1500, 1900, 1.15, seed=1)
    a += sheep(1700, 2350, 1.45, seed=4)
    a += sheep(640, 1720, 0.85, flip=True, lying=True, seed=7)
    a += butterfly(1200, 2150, 0.9, rot=-15)
    a += meadow(1080, 1960, 2560, 2800, seed=11, n_flowers=5, kinds=("daisy",), grass_n=8)
    a += meadow(1350, 1950, 1700, 1760, seed=12, n_flowers=0, grass_n=6)
    p = panel(330, 230, 1440, 1110, lines=[
        ("Herren er", S), ("MIN HYRDE,", B), ("jeg lider ingen nød,", S), ("han lader mig ligge", S),
        ("i grønne enge,", S), ("han leder mig til", S), ("DET STILLE VAND.", B)], ref="SALME 23,1-2")
    return frame_page(a + p)


# ------------------------------------------------------------------ 2. Salme 121
def page_sl121():
    a = ""
    a += sun(1500, 560, 120)
    a += cloud(470, 380, 420, 110, seed=1) + cloud(1760, 230, 300, 80, seed=3)
    a += flying_bird(1180, 420, 0.9) + flying_bird(1080, 480, 0.7)
    a += mountains([(110, 1000), (380, 720), (640, 930), (930, 600), (1240, 880), (1540, 700), (1800, 900), (1990, 760)], 1700, seed=2)
    a += mountains([(110, 1180), (470, 930), (820, 1200), (1180, 980), (1560, 1240), (1870, 1020), (1990, 1120)], 1750, seed=5)
    a += path("M110,1700 Q600,1580 1100,1640 Q1600,1700 1990,1600 L1990,2860 L110,2860Z")
    rng = random.Random(4)
    xs = [140 + i * 95 for i in range(20)]
    for x in xs:
        a += pine(x + rng.uniform(-20, 20), 1720 + rng.uniform(-30, 30), rng.uniform(170, 260))
    a += pine(230, 2760, 1100, w=380) + pine(1880, 2800, 1180, w=400)
    a += meadow(320, 1800, 2640, 2800, seed=21, n_flowers=7)
    p = panel(380, 1560, 1340, 1020, lines=[
        ("Jeg løfter mine øjne", S), ("MOD BJERGENE,", B), ("hvorfra kommer min hjælp?", S),
        ("Min hjælp kommer", S), ("FRA HERREN,", B), ("himlens og jordens skaber.", S)], ref="SALME 121,1-2")
    return frame_page(a + p)


# ------------------------------------------------------------------ 3. Esajas 40,31
def page_es40():
    a = ""
    a += sun(1780, 330, 95)
    a += cloud(330, 300, 380, 100, seed=2)
    a += cloud(1650, 1080, 520, 130, seed=4) + cloud(380, 1150, 480, 120, seed=6)
    a += mountains([(110, 1450), (420, 1150), (700, 1360), (1040, 1110), (1380, 1380), (1700, 1160), (1990, 1400)], 1800, seed=9)
    a += eagle(1050, 760, 1.25)
    a += pine(210, 2800, 900, w=330) + pine(1890, 2820, 980, w=350)
    a += path("M110,2860 L110,2650 Q1000,2560 1990,2660 L1990,2860Z")
    a += meadow(330, 1780, 2690, 2810, seed=31, n_flowers=6, kinds=("daisy",))
    p = panel(360, 1500, 1380, 1100, lines=[
        ("Men de, der håber på Herren,", S), ("FÅR NYE KRÆFTER,", B), ("de får", S), ("VINGER SOM ØRNE.", B),
        ("De løber uden at blive trætte,", S), ("de vandrer uden at udmattes.", S)], ref="ESAJAS 40,31", big_ratio=1.7)
    return frame_page(a + p)


# ------------------------------------------------------------------ 4. Matthæus 6,28-29
def lily_plant(x, base, h, heads, seed=0):
    rng = random.Random(seed)
    o = hollow(f"M{x},{base} C{x-20},{base-h*0.4} {x+30},{base-h*0.7} {x+10},{base-h}", 20, 11)
    for k in range(4):
        t = 0.15 + k * 0.17
        yy = base - h * t
        side = -1 if k % 2 == 0 else 1
        o += long_leaf(x + 2, yy, h * 0.42, -90 + side * 55 + rng.uniform(-8, 8), bend=0.12 * side)
    tx, ty = x + 10, base - h
    for (dx, dy, r, kind, rot) in heads:
        o += line(f"M{tx},{ty} Q{tx+dx*0.4:.0f},{ty-20} {tx+dx:.0f},{ty+dy:.0f}", sw=SW)
        if kind == "bud":
            o += lily_bud(tx + dx, ty + dy, r, rot)
        else:
            o += lily(tx + dx, ty + dy, r, rot)
    return o


def page_matt6():
    a = ""
    a += cloud(240, 1460, 300, 80, seed=1) + cloud(1800, 1420, 340, 90, seed=3)
    a += flying_bird(1880, 1250, 0.8) + flying_bird(1780, 1180, 0.6) + flying_bird(230, 1250, 0.7, flip=True)
    a += path("M110,1700 Q700,1560 1300,1640 Q1700,1690 1990,1600 L1990,2860 L110,2860Z")
    a += round_tree(1700, 1660, 300, seed=2) + round_tree(1850, 1650, 240, seed=5) + pine(300, 1650, 220)
    a += path("M110,2000 Q800,1880 1990,1980 L1990,2860 L110,2860Z")
    # små liljer i baggrunden
    for i, x in enumerate((240, 520, 820, 1400, 1650, 1880)):
        a += line(f"M{x},2120 L{x+5},1980", sw=SW) + lily(x + 5, 1960, 55, rot=i * 17)
    a += lily_plant(460, 2860, 760, [(-90, 10, 150, "lily", 10), (70, -60, 130, "lily", -25), (10, -150, 120, "bud", 5)], seed=1)
    a += lily_plant(1100, 2860, 900, [(-60, -20, 165, "lily", 0), (90, 30, 140, "lily", 30), (-20, -170, 130, "bud", -10)], seed=2)
    a += lily_plant(1700, 2860, 700, [(-80, 0, 140, "lily", -15), (60, -110, 120, "bud", 18)], seed=3)
    a += butterfly(780, 1900, 1.1, rot=-12) + butterfly(1450, 2150, 0.85, rot=15)
    rng = random.Random(6)
    for _ in range(14):
        a += grass(rng.uniform(150, 1950), rng.uniform(2700, 2850), rng.uniform(70, 110), n=7, seed=rng.randint(0, 99))
    p = panel(330, 230, 1440, 1140, lines=[
        ("Læg mærke til, hvordan", S), ("MARKENS LILJER", B), ("gror; de arbejder ikke", S),
        ("og spinder ikke. Men jeg siger jer:", S), ("End ikke Salomo i al sin pragt", S),
        ("var klædt som en af dem.", S)], ref="MATTHÆUS 6,28-29", big_ratio=1.8)
    return frame_page(a + p)


# ------------------------------------------------------------------ 5. Klagesangene 3,22-23
def page_klag3():
    a = ""
    cx, cy = 1050, 2120
    a += rays(cx, cy, 330, 2300, 36, 180, 360)
    a += circle(cx, cy, 300) + circle(cx, cy, 240, sw=SWD)
    a += cloud(330, 1520, 360, 90, seed=2) + cloud(1760, 1480, 380, 95, seed=7)
    a += flying_bird(700, 1650, 0.9) + flying_bird(800, 1590, 0.7) + flying_bird(1400, 1620, 0.8, flip=True)
    a += path("M110,2140 Q600,1980 1100,2130 Q1600,2280 1990,2080 L1990,2860 L110,2860Z")
    a += path("M110,2400 Q900,2260 1990,2380 L1990,2860 L110,2860Z")
    a += pine(1650, 2150, 200) + pine(1760, 2120, 250) + round_tree(380, 2110, 260, seed=8)
    # rosenbuske
    for (x, y, flip) in ((110, 2860, False), (1990, 2860, True)):
        sx = -1 if flip else 1
        a += hollow(f"M{x},{y} C{x+sx*200},{y-200} {x+sx*300},{y-300} {x+sx*480},{y-260}", 20, 11)
        a += hollow(f"M{x+sx*150},{y-150} C{x+sx*220},{y-320} {x+sx*200},{y-380} {x+sx*300},{y-480}", 18, 10)
        for (dx, dy, ang) in ((260, -300, -40), (420, -200, 20), (180, -420, -100), (320, -460, -10), (90, -260, -120)):
            a += leaf(x + sx * dx, y + dy, 130, ang if not flip else 180 - ang, w=0.45)
        for (dx, dy, r) in ((470, -280, 95), (300, -500, 85), (200, -300, 90), (380, -130, 75)):
            a += wild_rose(x + sx * dx, y + dy, r, rot=dx % 70)
    a += meadow(650, 1500, 2600, 2790, seed=51, n_flowers=4, kinds=("daisy",))
    p = panel(330, 250, 1440, 1100, lines=[
        ("Herrens troskab er ikke hørt op,", S), ("hans barmhjertighed er ikke forbi,", S), ("den er", S),
        ("NY HVER MORGEN;", B), ("din trofasthed", S), ("ER STOR.", B)], ref="KLAGESANGENE 3,22-23", big_ratio=1.8)
    return frame_page(a + p)


# ------------------------------------------------------------------ 6. Johannes 3,16
def page_joh3():
    a = ""
    cx, cy = 1050, 1450
    a += rays(cx, cy, 200, 2200, 48)
    # krans af blade og blomster rundt om panelet
    rng = random.Random(316)
    rx, ry = 790, 1080
    N = 46
    for i in range(N):
        t = 2 * math.pi * i / N
        x, y = cx + rx * math.cos(t), cy + ry * math.sin(t)
        tang = math.degrees(math.atan2(ry * math.cos(t), -rx * math.sin(t)))
        a += leaf(x, y, 150, tang + 35, w=0.32)
        a += leaf(x, y, 140, tang - 35, w=0.32)
    flowers = []
    for i in range(12):
        t = 2 * math.pi * i / 12 + 0.13
        flowers.append((cx + rx * math.cos(t), cy + ry * math.sin(t), i))
    for x, y, i in flowers:
        if i % 3 == 0:
            a += sunflower(x, y, 105, rot=i * 9)
        elif i % 3 == 1:
            a += wild_rose(x, y, 90, rot=i * 13)
        else:
            a += daisy(x, y, 85, seed=i)
    for x, y in ((250, 260), (1850, 260), (250, 2700), (1850, 2700)):
        a += heart(x, y, 90)
    a += songbird(1050, 300, 1.0)
    p = panel(470, 590, 1160, 1720, r=60, lines=[
        ("For således", S), ("ELSKEDE GUD", B), ("verden, at han", S), ("gav sin enbårne søn,", S),
        ("for at enhver,", S), ("som tror på ham,", S), ("ikke skal fortabes,", S), ("men have", S), ("EVIGT LIV.", B)],
        ref="JOHANNES 3,16", big_ratio=1.6, fill_h=0.82)
    return frame_page(a + p)


# ------------------------------------------------------------------ 7. Filipperbrevet 4,4
def page_fil4():
    a = ""
    a += berry_sprig(170, 900, 230, rot=15, seed=4) + berry_sprig(700, 330, 200, rot=-20, seed=8)
    a += berry_sprig(1900, 1900, 220, rot=-15, seed=2, flip=True)
    for d in ("M430,700 C520,1200 330,1700 470,2860", "M380,1400 C300,1900 250,2400 300,2860",
              "M1250,1950 C1200,2300 1300,2600 1260,2860", "M800,2450 L820,2860", "M1560,2500 L1600,2860"):
        a += hollow(d, 26, 15)
    for (x, y, ang, s) in ((453, 1084, -150, 250), (453, 1084, -30, 230), (426, 1635, -25, 260), (303, 1997, -160, 280),
                           (303, 1997, -35, 230), (280, 2436, -150, 270), (1252, 2300, -150, 250), (1252, 2300, -30, 260),
                           (1270, 2700, -20, 240), (815, 2760, -150, 220), (1590, 2780, -25, 230)):
        a += leaf(x, y, s, ang, w=0.46)
    a += sunflower(430, 700, 230, rot=5)
    a += sunflower(380, 1400, 260, rot=12)
    a += sunflower(800, 2450, 330, rot=3)
    a += sunflower(1560, 2500, 300, rot=8)
    a += sunflower(1250, 1950, 190, rot=0)
    a += butterfly(330, 240, 0.9, rot=-20)
    p = panel(820, 310, 1000, 1360, lines=[
        ("GLÆD JER", B), ("altid i Herren!", S), ("Jeg siger atter:", S), ("GLÆD JER!", B)],
        ref="FILIPPERBREVET 4,4", big_ratio=1.75)
    fg = hollow("M1990,1840 C1800,1800 1700,1780 1560,1820", 22, 12)
    fg += leaf(1700, 1795, 120, -60) + leaf(1820, 1810, 110, 60)
    fg += songbird(1640, 1745, 1.0, flip=True)
    return frame_page(a + p + fg)


# ------------------------------------------------------------------ 8. Johannes 15,5
def page_joh15():
    a = ""
    rng = random.Random(155)
    # vinranke langs kanten
    vine = ("M110,2700 C260,2300 160,1900 260,1500 C350,1100 160,700 300,330 C420,160 700,250 900,200 "
            "C1150,140 1400,260 1650,200 C1850,160 1950,330 1860,600 C1760,900 1950,1300 1840,1700 "
            "C1760,2000 1950,2400 1990,2860")
    a += hollow(vine, 28, 16)
    a += hollow("M110,2860 C500,2720 800,2840 1100,2740 C1400,2650 1700,2800 1990,2700", 24, 13)
    # blade og ranker langs vinen
    spots = [(250, 2350, -20), (200, 1900, 10), (300, 1300, -10), (180, 950, 15), (280, 520, 5), (560, 240, 80),
             (1000, 180, 100), (1450, 230, 80), (1820, 350, 160), (1840, 850, 190), (1880, 1350, 170), (1830, 1900, 190),
             (1950, 2350, 170), (700, 2770, -80), (1350, 2700, -100)]
    for (x, y, rot) in spots:
        a += grape_leaf(x, y, 115, rot)
    for (x, y, rot, fl) in ((360, 1650, 0, False), (420, 760, 30, False), (1300, 300, 0, True), (1700, 1100, 0, True), (900, 2650, 0, False)):
        a += tendril(x, y, 140, rot, flip=fl)
    for (x, y, s) in ((300, 2050, 1.25), (330, 1120, 1.0), (760, 300, 0.9), (1650, 330, 1.0), (1760, 1550, 1.2),
                      (1700, 2300, 1.4), (1100, 2780, 1.1)):
        a += grape_cluster(x, y, s, seed=int(x + y))
    p = panel(470, 520, 1160, 1900, r=50, lines=[
        ("Jeg er", S), ("VINTRÆET,", B), ("I er grenene.", S), ("Den, der bliver i mig,", S), ("og jeg i ham,", S),
        ("han bærer", S), ("MEGEN FRUGT;", B), ("for skilt fra mig", S), ("kan I slet intet gøre.", S)],
        ref="JOHANNES 15,5", big_ratio=1.6)
    return frame_page(a + p)


# ------------------------------------------------------------------ 9. Salme 19,2
def page_sl19():
    a = ""
    rng = random.Random(192)
    # hvirvler i himlen
    for (x, y, r) in ((950, 260, 90), (450, 1950, 110), (1700, 2000, 90)):
        pp = []
        for k in range(80):
            t = k / 79
            ang = t * 3.2 * math.pi
            rr = r * (1 - t * 0.8)
            pp.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
        a += line("M" + " L".join(f"{u:.0f},{v:.0f}" for u, v in pp), sw=SWD)
    a += waves(150, 900, 1980, amp=18, period=150) + waves(1200, 1950, 2050, amp=18, period=150)
    a += moon(420, 430, 200, rot=-20)
    taken = [(1050, 1300, 760, 640), (420, 430, 280, 280), (1600, 570, 230, 150), (950, 260, 110, 110)]

    def free(x, y, m):
        for (cx, cy, hw, hh) in taken:
            if abs(x - cx) < hw + m and abs(y - cy) < hh + m:
                return False
        return True

    placed = 0
    tries = 0
    while placed < 38 and tries < 4000:
        tries += 1
        x, y = rng.uniform(160, 1940), rng.uniform(160, 2150)
        R = rng.choice((30, 38, 46, 56, 70))
        if not free(x, y, R + 10):
            continue
        taken.append((x, y, R, R))
        a += star(x, y, R, rot=rng.uniform(-20, 20)) if rng.random() < 0.7 else sparkle(x, y, R)
        placed += 1
    # stjerneskud
    a += line("M1440,660 L1760,470 M1450,690 L1800,520 M1420,640 L1700,440", sw=SWD) + star(1420, 680, 62, rot=10)
    # bakker og træer
    a += path("M110,2400 Q600,2150 1100,2300 Q1600,2450 1990,2200 L1990,2860 L110,2860Z")
    for x, h in ((1500, 300), (1620, 380), (1760, 300), (1880, 340)):
        a += pine(x, 2380 - (x - 1500) * 0.25, h)
    a += round_tree(420, 2330, 340, seed=4) + round_tree(620, 2290, 260, seed=7)
    a += path("M110,2600 Q1000,2450 1990,2620 L1990,2860 L110,2860Z")
    a += meadow(200, 1900, 2700, 2830, seed=91, n_flowers=7)
    p = panel(380, 760, 1340, 1080, lines=[
        ("HIMLEN", B), ("fortæller om", S), ("GUDS HERLIGHED,", B), ("hvælvingen beretter", S),
        ("om hans hænders værk.", S)], ref="SALME 19,2", big_ratio=1.8)
    return frame_page(a + p)


# ------------------------------------------------------------------ 10. Matthæus 11,28
def page_matt11():
    a = ""
    a += cloud(1350, 230, 360, 90, seed=3)
    a += path("M110,1900 Q700,1780 1300,1860 Q1700,1910 1990,1820 L1990,2860 L110,2860Z")
    a += pine(1300, 1870, 200) + pine(1420, 1860, 260) + round_tree(1850, 1840, 250, seed=6)
    # stort træ: stamme først, krone ovenpå, sidegren med rede
    a += path("M330,2650 C390,2400 410,2100 400,1700 C395,1500 330,1330 230,1180 L290,1150 C380,1260 430,1360 455,1460 "
              "C480,1300 560,1150 690,1040 L740,1090 C610,1220 545,1400 540,1700 C535,2100 560,2400 650,2650 Z")
    a += line("M450,2600 Q458,2300 466,2000 M390,2400 Q405,2100 415,1900 M535,2550 Q515,2200 512,1950", sw=2.6)
    a += path("M260,2650 Q330,2600 360,2560 L620,2560 Q660,2610 720,2650Z", sw=SWD)
    a += path(puffy_path(490, 900, 450, 540, 17, seed=2, jitter=0.07))
    rng = random.Random(28)
    for _ in range(12):
        ax, ay = rng.uniform(200, 740), rng.uniform(480, 1250)
        a += line(f"M{ax:.0f},{ay:.0f} a30,30 0 0 1 48,0", sw=2.6)
    a += path("M538,1830 C600,1790 660,1760 760,1745 L765,1772 C670,1790 610,1815 541,1870Z", sw=SWD)
    a += leaf(760, 1758, 90, -30, veins=False) + leaf(700, 1770, 80, 60, veins=False)
    a += path("M600,1790 Q690,1870 780,1790 Q765,1745 690,1745 Q615,1745 600,1790Z")
    for k in range(3):
        a += line(f"M{615+k*10},{1785+k*14} Q690,{1815+k*12} {765-k*10},{1785+k*14}", sw=2.2)
    a += songbird(690, 1712, 0.6, flip=True)
    # dam med siv
    a += ellipse(1350, 2420, 520, 170)
    for (x0, x1, y) in ((1000, 1250, 2370), (1300, 1650, 2430), (1100, 1400, 2500), (1450, 1700, 2340)):
        a += waves(x0, x1, y, amp=9, period=60)
    for i, (sx, sy) in enumerate(((900, 2520), (1820, 2440), (1760, 2550), (980, 2580))):
        a += stone(sx, sy, 110, 55, seed=i)
    for cx, h, ln in ((1700, 420, 30), (1760, 360, -20), (1830, 450, 10), (900, 380, -30)):
        a += cattail(cx, 2460, h, lean=ln)
    a += lily(1250, 2430, 60, squash=0.45)
    a += butterfly(880, 2150, 0.9, rot=12) + butterfly(1600, 1680, 0.7, rot=-18)
    a += meadow(160, 1950, 2700, 2830, seed=111, n_flowers=8)
    p = panel(820, 380, 1020, 1160, lines=[
        ("KOM TIL MIG,", B), ("alle I, som slider", S), ("jer trætte og bærer", S), ("tunge byrder,", S),
        ("og jeg vil give jer", S), ("HVILE.", B)], ref="MATTHÆUS 11,28", big_ratio=1.75)
    return frame_page(a + p)


# ------------------------------------------------------------------ forside
def text_line(x, y, txt, style, size, anchor="middle"):
    fam = FONTS[style][0]
    if style == "big":
        return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-size="{size}" letter-spacing="{size*0.03:.1f}" '
                f'fill="#fff" stroke="{INK}" stroke-width="{size*0.03:.1f}" stroke-linejoin="round">{esc(txt)}</text>')
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-size="{size}" fill="{INK}">{esc(txt)}</text>'


def page_cover():
    a = rays(1050, 1300, 380, 2300, 40)
    rng = random.Random(1)
    rx, ry, cx, cy = 650, 650, 1050, 1300
    for i in range(36):
        t = 2 * math.pi * i / 36
        x, y = cx + rx * math.cos(t), cy + ry * math.sin(t)
        tang = math.degrees(t) + 90
        a += leaf(x, y, 160, tang + 40) + leaf(x, y, 150, tang - 40)
    for i in range(10):
        t = 2 * math.pi * i / 10 + 0.3
        x, y = cx + rx * math.cos(t), cy + ry * math.sin(t)
        a += (sunflower(x, y, 110, rot=i * 7) if i % 3 == 0 else wild_rose(x, y, 95, rot=i * 11) if i % 3 == 1
              else daisy(x, y, 90, seed=i))
    a += circle(cx, cy, 560, sw=6) + circle(cx, cy, 540, sw=3)
    a += text_line(1050, 1180, "MALEBOG", "big", 205)
    a += text_line(1050, 1340, "Ti elskede bibelvers", "script", 108)
    a += text_line(1050, 1460, "til at farvelægge", "script", 90)
    a += line("M820,1540 L1280,1540", sw=3) + text_line(1050, 1640, "BIBELEN 1992", "ref", 80)
    a += songbird(1050, 600, 1.2)
    # navnefelt
    a += path("M420,2380 H1680 Q1720,2380 1720,2420 V2640 Q1720,2680 1680,2680 H420 Q380,2680 380,2640 V2420 Q380,2380 420,2380Z", sw=6)
    a += text_line(1050, 2480, "Denne malebog tilhører:", "script", 70)
    a += line("M500,2600 L1600,2600", sw=3)
    a += flying_bird(300, 380, 1.0) + flying_bird(420, 300, 0.8) + flying_bird(1750, 380, 1.0, flip=True)
    return frame_page(a)


def page_info(entries):
    a = ""
    a += text_line(1050, 380, "Indhold", "big", 150)
    y = 560
    for i, (ref, first) in enumerate(entries, 1):
        a += text_line(330, y, f"{i}.", "script", 64, anchor="start")
        a += text_line(420, y, ref, "ref", 80, anchor="start")
        a += f'<text x="420" y="{y+70}" font-family="Kalam" font-size="46" fill="{INK}">{esc(first)}</text>'
        y += 170
    a += line(f"M330,{y+10} L1770,{y+10}", sw=3)
    note = ["Bibelcitaterne er gengivet efter Bibelen,",
            "den autoriserede danske oversættelse fra 1992.",
            "© Det Danske Bibelselskab. Citeret med kildeangivelse.",
            "Tip: Print siderne på kraftigt papir (120–160 g)",
            "og brug farveblyanter eller tuschpenne."]
    for k, t in enumerate(note):
        a += f'<text x="1050" y="{y+110+k*68}" text-anchor="middle" font-family="Kalam" font-size="46" fill="{INK}">{esc(t)}</text>'
    for x, yy in ((300, 2700), (1800, 2700)):
        a += daisy(x, yy, 90, seed=x)
    a += butterfly(1050, 2720, 0.9)
    return frame_page(a)
