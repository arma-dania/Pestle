"""Malesider 11-20 (udvidelse). Bibeltekst: Bibelen 1992 (Det Danske Bibelselskab),
kontrolleret mod bibelselskabet.dk."""
import math
import random
from geo import *
from flora import *
from fauna import *
from land import *
from extra import *
from pages2 import flower_row, grasses, cattail, S, B
from render import plaque, frame_page

GROUND = " L1990,2860 L110,2860Z"


def apple_tree(x, base, h, seed=0, apples=14, wide=1.0):
    """Stort frugttræ: stamme med grene, bladkrone og æbler."""
    rng = random.Random(seed)
    o = ""
    tw = min(h * 0.09, 70)
    o += tapered_stem([(x, base), (x + 8, base - h * 0.25), (x - 10, base - h * 0.45), (x + 5, base - h * 0.55)], tw * 2.4, tw * 1.3)
    o += P(f"M{x - tw*2.2:.0f},{base + 20:.0f} Q{x - tw*0.8:.0f},{base - 50:.0f} {x - tw:.0f},{base - 10:.0f} L{x + tw:.0f},{base - 10:.0f} "
           f"Q{x + tw*0.8:.0f},{base - 50:.0f} {x + tw*2.3:.0f},{base + 20:.0f}Z", SWD)
    for k in range(3):
        xx = x - tw * 0.6 + k * tw * 0.6
        o += Ln(f"M{xx:.0f},{base - 30:.0f} Q{xx + 10:.0f},{base - h*0.2:.0f} {xx - 5:.0f},{base - h*0.4:.0f}", 2.2)
    o += Ci(x + tw * 0.3, base - h * 0.3, 16, sw=2.4) + Ci(x + tw * 0.3, base - h * 0.3, 7, sw=1.8)
    o += tapered_stem([(x - 5, base - h * 0.5), (x - h * 0.2, base - h * 0.62), (x - h * 0.34, base - h * 0.68)], tw * 1.0, tw * 0.4)
    o += tapered_stem([(x + 5, base - h * 0.52), (x + h * 0.2, base - h * 0.64), (x + h * 0.32, base - h * 0.72)], tw * 1.0, tw * 0.4)
    cy = base - h * 0.78
    R = h * 0.42 * wide
    blobs = [(x, cy - R * 0.25, R * 0.62)]
    for k in range(10):
        a = math.radians(-180 + k * 20 + rng.uniform(-8, 8))
        blobs.append((x + R * 0.78 * math.cos(a) * 1.05, cy + R * 0.55 * math.sin(a) + R * 0.1, R * rng.uniform(0.34, 0.42)))
    for k in range(4):
        blobs.append((x + (k - 1.5) * R * 0.5, cy + R * 0.35, R * 0.33))
    for (bx, by, br) in blobs:
        o += P(puff_d(bx, by, br, br * 0.85, 10, seed=int(bx + by)))
        for k in range(2):
            ax, ay = bx + rng.uniform(-0.4, 0.3) * br, by + rng.uniform(-0.3, 0.3) * br
            o += Ln(f"M{ax:.0f},{ay:.0f} a{br*0.16:.0f},{br*0.16:.0f} 0 0 1 {br*0.28:.0f},0", 2.2)
    for k in range(apples):
        a = rng.uniform(0, 2 * math.pi)
        rr = math.sqrt(rng.uniform(0.05, 0.85))
        ax, ay = x + R * 1.0 * rr * math.cos(a), cy + R * 0.7 * rr * math.sin(a)
        o += apple(ax, ay, h * 0.04 * rng.uniform(0.9, 1.15), rot=rng.uniform(-20, 20), leaf_side=rng.choice((-1, 1)))
    return o


# =========================================================== 11. 1 Mos 1,1
def page_gen1():
    a = ""
    # dag og nat på himlen
    a += sun(430, 640, 130)
    a += moon(1660, 560, 150, rot=-20)
    rng = random.Random(11)
    for (x, y, R) in ((1400, 380, 48), (1880, 420, 40), (1820, 800, 52), (1450, 760, 34), (1250, 560, 30), (1900, 640, 28), (1560, 900, 30)):
        a += star(x, y, R, rot=rng.uniform(-20, 20)) if R > 32 else sparkle(x, y, R)
    a += cloud(820, 780, 360, 90, seed=2)
    a += flying_bird(720, 520, 0.9) + flying_bird(830, 470, 0.7) + flying_bird(930, 560, 0.6)
    # bjerge og land
    a += mountains([(110, 1250), (380, 980), (650, 1180), (950, 900), (1250, 1150), (1600, 960), (1990, 1220)], 1600, seed=4)
    a += P(smooth([(110, 1330), (500, 1250), (1000, 1320), (1500, 1240), (1990, 1310)]) + " L1990,1660 L110,1660Z")
    a += leafy_tree(300, 1330, 280, seed=1) + pine(560, 1320, 240) + pine(650, 1330, 200)
    a += apple_tree(1500, 1330, 360, seed=3, apples=7) + leafy_tree(1830, 1320, 240, seed=6)
    a += grasses(800, 1250, 1360, 1560, 6, seed=2, h=(60, 100))
    a += flower_row(760, 1300, 1600, seed=12, n=4, sizes=(70, 90), leaves=False)
    # hav
    a += P(smooth([(110, 1700), (600, 1650), (1200, 1690), (1990, 1640)]) + GROUND)
    a += sea_waves(110, 1990, 1760, amp=30, period=220, rows=2, gap=80, seed=1)
    a += whale(1150, 2080, 1.25)
    a += fish(430, 1950, 0.9, seed=1) + fish(1750, 2300, 0.8, flip=True, seed=2) + fish(380, 2350, 0.7, flip=True, seed=3)
    a += fish(1650, 1930, 0.6, seed=4) + fish(900, 2420, 0.6, seed=5)
    a += fish(700, 2200, 0.75, flip=True, seed=8) + fish(1450, 2560, 0.7, seed=9) + fish(250, 2580, 0.55, seed=10)
    for (bx, by) in ((380, 1860), (400, 1810), (1300, 2350), (1320, 2300), (1700, 2200), (1715, 2160)):
        a += Ci(bx, by, 14, sw=2.4)
    for i, (x, h) in enumerate(((180, 380), (240, 300), (650, 330), (1350, 300), (1920, 420), (1860, 300), (1000, 280))):
        a += seaweed(x, 2860, h, seed=i)
    a += P(smooth([(110, 2700), (500, 2640), (1000, 2690), (1500, 2630), (1990, 2680)]) + GROUND, SWD)
    for k in range(40):
        a += Ci(rng.uniform(150, 1950), rng.uniform(2720, 2840), 4, sw=1.6, fill=INK)
    a += starfish(520, 2760, 70, rot=12) + shell(1250, 2780, 70) + starfish(1650, 2770, 60, rot=-10) + shell(820, 2790, 55, rot=20)
    p, _ = plaque(1050, 330, [("I BEGYNDELSEN", B), ("skabte Gud himlen og jorden.", S)], "1. MOSEBOG 1,1", size=50, big=1.5)
    return frame_page(a + p)


# =========================================================== 12. 1 Mos 9,13
def page_gen9():
    a = ""
    a += rainbow(1050, 1620, 520, 900, 6)
    a += cloud(300, 1560, 420, 140, seed=3) + cloud(1800, 1560, 420, 140, seed=5)
    a += raindrops(140, 520, 1680, 1950, 14, seed=1) + raindrops(1600, 1960, 1680, 1950, 14, seed=2)
    a += sun(1050, 1450, 110)
    a += dove(560, 720, 0.9)
    a += flying_bird(1500, 760, 0.8, flip=True) + flying_bird(1620, 700, 0.6, flip=True)
    a += hill_fields([(110, 1900), (600, 1800), (1100, 1880), (1600, 1790), (1990, 1870)], 2300, seed=9, rows=3)
    a += ark(1050, 1990, 0.95)
    a += P(smooth([(110, 2300), (800, 2220), (1400, 2270), (1990, 2210)]) + GROUND)
    a += sheep(400, 2420, 0.8, seed=1) + sheep(560, 2470, 0.7, seed=2)
    a += sheep(1650, 2420, 0.8, flip=True, seed=3) + sheep(1500, 2470, 0.7, flip=True, seed=4)
    a += grasses(800, 1300, 2300, 2500, 6, seed=3)
    a += flower_row(150, 1950, 2740, seed=92, n=7, sizes=(110, 150))
    p, _ = plaque(1050, 340, [("Jeg sætter min bue i skyerne;", S), ("den skal være tegn på pagten", S),
                              ("mellem mig og jorden.", S)], "1. MOSEBOG 9,13", size=48)
    return frame_page(a + p)


# =========================================================== 13. Salme 1,3
def page_sl1():
    a = ""
    a += cloud(1600, 650, 380, 100, seed=4) + flying_bird(1300, 760, 0.8) + flying_bird(1420, 700, 0.6)
    a += hill_fields([(110, 1350), (700, 1260), (1300, 1330), (1990, 1250)], 1800, seed=7, rows=3)
    a += P(smooth([(110, 1700), (900, 1620), (1990, 1690)]) + GROUND)
    # bækken (fra højre top mod venstre bund)
    left = [(1990, 1700), (1700, 1800), (1500, 2000), (1250, 2200), (900, 2400), (500, 2600), (110, 2700)]
    right = [(110, 2860), (500, 2860), (950, 2620), (1350, 2400), (1650, 2160), (1850, 1980), (1990, 1900)]
    a += P(smooth(left) + " L" + f2(right[0]) + smooth(right, start_cmd=False) + "Z")
    for (x0, x1, y, rows) in ((1600, 1900, 1880, 2), (1250, 1550, 2150, 2), (850, 1250, 2420, 2), (350, 800, 2680, 2)):
        a += waves_band(x0, x1, y, amp=12, period=80, rows=rows, gap=40)
    for i, (sx, sy, w) in enumerate(((1500, 1960, 90), (1200, 2280, 110), (780, 2560, 100), (300, 2720, 120), (1720, 2080, 70))):
        a += stone(sx, sy, w, w * 0.5, seed=i)
    for (x, y, h, ln) in ((1880, 2060, 300, -20), (1940, 2080, 250, 30), (560, 2840, 300, 20)):
        a += cattail(x, y, h, ln)
    a += apple_tree(780, 2150, 1500, seed=13, apples=16, wide=1.05)
    a += basket(330, 2320, 260, 170)
    for (x, y, r) in ((260, 2290, 50), (340, 2280, 52), (420, 2295, 46), (300, 2240, 44), (380, 2235, 44)):
        a += apple(x, y, r, leaf_side=1 if x > 330 else -1)
    a += apple(560, 2400, 48, rot=20) + apple(1080, 2300, 44, rot=-15)
    a += grasses(1100, 1900, 1720, 1880, 8, seed=4, h=(60, 100))
    a += flower_row(1150, 1950, 2700, seed=13, n=4, sizes=(110, 140))
    a += butterfly(1550, 1550, 0.75, rot=12)
    p, _ = plaque(1450, 360, [("Han er som et træ,", S), ("der er plantet ved bækken;", S),
                              ("det bærer frugt til rette tid,", S), ("og dets blade visner ikke.", S)], "SALME 1,3", size=46)
    return frame_page(a + p)


# =========================================================== 14. Salme 46,2
def page_sl46():
    a = ""
    a += sun(500, 720, 120)
    a += cloud(1050, 900, 420, 100, seed=6) + cloud(330, 1150, 300, 80, seed=7)
    for (x, y, s, f) in ((800, 600, 0.9, False), (920, 540, 0.7, False), (700, 1250, 0.8, True), (1100, 1300, 0.6, True)):
        a += flying_bird(x, y, s, f)
    # hav
    a += P(smooth([(110, 1560), (600, 1520), (1180, 1580), (1990, 1560)]) + GROUND, SWD)
    a += sea_waves(110, 1200, 1640, amp=36, period=250, rows=3, gap=110, seed=2)
        # fyrtårn på klippe
    lh, top = lighthouse(1580, 1430, 820, w=220)
    a += light_beams(top[0], top[1], 600, (200, 165), spread=6)
    a += lh
    a += rock([(1150, 2100), (1180, 1700), (1300, 1520), (1450, 1440), (1750, 1420), (1990, 1460), (1990, 2100)], seed=1, cracks=6)
    a += rock([(1300, 1520), (1450, 1440), (1700, 1430), (1600, 1520), (1420, 1560)], seed=2, cracks=0)
    a += P(f"M1480,1435 L1480,1430 L1680,1430 L1680,1435Z", SWD)
    a += grasses(1350, 1950, 1440, 1480, 7, seed=8, h=(50, 80))
    a += P(smooth([(110, 2080), (700, 2040), (1400, 2090), (1990, 2040)]) + GROUND)
    a += sea_waves(110, 1990, 2180, amp=55, period=340, rows=4, gap=170, seed=3)
    # sejlbåd
    bx, by = 600, 1800
    a += P(f"M{bx-200},{by} L{bx+200},{by} L{bx+150},{by+80} L{bx-150},{by+80}Z")
    a += Ln(f"M{bx-170},{by+30} L{bx+170},{by+30}", 2.4)
    a += Ln(f"M{bx},{by} L{bx},{by-360}", SW)
    a += P(f"M{bx+10},{by-350} Q{bx+170},{by-200} {bx+190},{by-20} L{bx+10},{by-20}Z")
    a += P(f"M{bx-10},{by-300} Q{bx-130},{by-170} {bx-170},{by-20} L{bx-10},{by-20}Z")
    a += P(f"M{bx},{by-360} L{bx+70},{by-340} L{bx},{by-320}Z", SWD)
    for k in range(3):
        a += Ln(f"M{bx+20},{by-260+k*80} Q{bx+90},{by-250+k*80} {bx+140 + k*15},{by-240+k*80}", 2.0)
    a += fish(400, 2560, 0.7, seed=6) + fish(1500, 2700, 0.8, flip=True, seed=7)
    a += whale(1050, 2440, 0.7, flip=True)
    p, _ = plaque(1050, 340, [("Gud er vor tilflugt og styrke,", S), ("altid at finde som hjælp i trængsler.", S)],
                  "SALME 46,2", size=52)
    return frame_page(a + p)


# =========================================================== 15. Salme 91,4
def page_sl91():
    a = ""
    a += sun(1720, 700, 120) + cloud(450, 720, 380, 100, seed=8)
    a += hill_fields([(110, 1200), (700, 1110), (1300, 1180), (1990, 1100)], 1600, seed=15, rows=3)
    # lade
    lx, ly = 420, 1260
    a += P(f"M{lx-200},{ly} L{lx-200},{ly-200} L{lx},{ly-330} L{lx+200},{ly-200} L{lx+200},{ly}Z")
    for k in range(1, 9):
        a += Ln(f"M{lx-200 + k*44},{ly} L{lx-200 + k*44},{ly - 200 - (min(k, 9-k))*0}", 2.0)
    a += P(f"M{lx-80},{ly} L{lx-80},{ly-150} L{lx+80},{ly-150} L{lx+80},{ly}Z", SWD) + Ln(f"M{lx-80},{ly-150} L{lx+80},{ly} M{lx+80},{ly-150} L{lx-80},{ly}", 2.4)
    a += P(f"M{lx-230},{ly-190} L{lx},{ly-350} L{lx+230},{ly-190} L{lx+200},{ly-180} L{lx},{ly-310} L{lx-200},{ly-180}Z", SWD)
    a += Ci(lx, ly - 240, 30, sw=SWD)
    a += leafy_tree(1500, 1160, 300, seed=4) + leafy_tree(1800, 1130, 240, seed=9)
    a += P(smooth([(110, 1500), (900, 1440), (1990, 1490)]) + GROUND)
    a += fence(110, 1990, 1640, h=200, gap=130)
    a += sunflower(260, 1500, 120, seed=1) + sunflower(1850, 1480, 130, seed=2)
    a += grasses(150, 1950, 1700, 1800, 10, seed=5, h=(60, 100))
    # høne med kyllinger
    a += chick(1450, 2420, 1.4, flip=True)
    a += hen(1150, 2330, 1.9)
    a += chick(560, 2400, 1.5) + chick(800, 2470, 1.4, flip=True) + chick(1000, 2500, 1.3)
    # rede med æg
    nx, ny = 1660, 2560
    a += P(f"M{nx-160},{ny-20} Q{nx},{ny+110} {nx+160},{ny-20} Q{nx+140},{ny-70} {nx},{ny-70} Q{nx-140},{ny-70} {nx-160},{ny-20}Z")
    for k in range(3):
        a += Ln(f"M{nx-140+k*14},{ny-12+k*20} Q{nx},{ny+40+k*18} {nx+140-k*14},{ny-12+k*20}", 2.2)
    a += egg(nx - 60, ny - 70, 38, -10) + egg(nx + 50, ny - 72, 38, 12) + egg(nx, ny - 92, 36)
    a += butterfly(400, 1900, 0.7, rot=-10)
    a += flower_row(150, 1950, 2760, seed=51, n=7, sizes=(100, 140), kinds=("daisy", "anemone"))
    p, _ = plaque(1050, 340, [("Han dækker dig med sine fjer,", S), ("du kan søge ly under hans vinger;", S),
                              ("hans trofasthed er skjold og værn.", S)], "SALME 91,4", size=48)
    return frame_page(a + p)


# =========================================================== 16. Salme 119,105
def page_sl119():
    a = ""
    rng = random.Random(119)
    a += moon(1700, 700, 140, rot=-25)
    for k in range(18):
        x, y = rng.uniform(200, 1500), rng.uniform(620, 1050)
        a += star(x, y, rng.choice((26, 32, 40)), rot=rng.uniform(-20, 20)) if k % 3 else sparkle(x, y, 30)
    a += mountains([(110, 1250), (500, 1020), (900, 1200), (1300, 990), (1700, 1180), (1990, 1060)], 1500, seed=6)
    for i in range(16):
        x = 130 + i * 120 + rng.uniform(-20, 20)
        a += pine(x, 1450 + rng.uniform(-20, 20), rng.uniform(260, 340), seed=i)
    a += P(smooth([(110, 1440), (900, 1400), (1990, 1450)]) + GROUND)
    # sti
    l = [(1000, 1430), (960, 1600), (1080, 1850), (850, 2150), (600, 2500), (450, 2860)]
    r = [(1350, 2860), (1200, 2500), (1250, 2150), (1240, 1850), (1100, 1600), (1060, 1430)]
    a += P(smooth(l) + " L" + f2(r[0]) + smooth(r, start_cmd=False) + "Z")
    for i, (sx, sy) in enumerate(((700, 2700), (930, 2620), (820, 2420), (1100, 2350), (980, 2180), (1130, 2020), (1060, 1860), (1080, 1700))):
        a += stone(sx, sy, 110 - i * 9, 55 - i * 4, seed=i)
    # store træer i forgrunden
    a += pine(260, 2600, 1300, w=480, seed=3) + pine(1850, 2650, 1400, w=480, seed=5)
    # ugle på gren
    a += tapered_stem([(1990, 1720), (1800, 1700), (1600, 1730)], 50, 22)
    a += leaf((1700, 1712), (1640, 1630), 60, 0.1, veins=2)
    a += owl(1820, 1700, 0.75)
    # svampe
    for (x, y, h, w, k) in ((420, 2550, 120, 150, 0), (540, 2600, 80, 110, 1), (1500, 2500, 110, 140, 0), (1610, 2560, 70, 90, 2),
                            (1700, 2700, 90, 120, 1), (300, 2780, 90, 120, 2)):
        a += mushroom(x, y, h, w, kind=k, seed=x)
    a += fern((560, 2860), (760, 2560), seed=3) + fern((1500, 2860), (1330, 2600), seed=4)
    for (x, y) in ((600, 1900), (1400, 1800), (720, 2250), (1400, 2250), (500, 1650), (1550, 2100)):
        a += firefly(x, y, 1.0)
    a += lantern(1010, 2700, 1.9)
    p, _ = plaque(1050, 340, [("Dine ord er en lygte for min fod,", S), ("et lys på min sti.", S)], "SALME 119,105", size=54)
    return frame_page(a + p)


# =========================================================== 17. Salme 139,14
def page_sl139():
    a = ""
    rng = random.Random(139)
    # stor blomsterhave
    a += cloud(400, 700, 340, 90, seed=1) + cloud(1700, 760, 360, 90, seed=2)
    a += sun(1050, 820, 110)
    for (x, base, h, heads) in ((300, 2000, 900, 2), (1800, 2000, 950, 2)):
        a += stem([(x, base), (x + 20, base - h * 0.5), (x - 10, base - h)], 22)
        a += leaf((x + 10, base - h * 0.4), (x + 230, base - h * 0.55), 150, 0.12) + leaf((x, base - h * 0.6), (x - 220, base - h * 0.7), 140, -0.12)
        a += sunflower(x - 10, base - h, 190, seed=x)
    a += P(smooth([(110, 1600), (700, 1520), (1300, 1580), (1990, 1500)]) + GROUND)
    a += grasses(150, 1950, 1600, 1750, 12, seed=3, h=(60, 110))
    a += flower_row(400, 1700, 1820, seed=17, n=6, sizes=(110, 150))
    a += hedgehog(1450, 2300, 1.3)
    a += snail(560, 2330, 1.05)
    for (x, y, h, w, k) in ((1000, 2350, 120, 150, 0), (1100, 2380, 80, 100, 1)):
        a += mushroom(x, y, h, w, kind=k, seed=x)
    a += leaf((780, 2120), (1000, 2020), 150, 0.12) + ladybug(890, 2060, 0.7, rot=20)
    a += ladybug(1750, 2080, 0.8, rot=-30) + ladybug(300, 2600, 0.7, rot=15)
    a += butterfly(1050, 1350, 0.9, rot=-10) + butterfly(650, 1150, 0.7, rot=15) + butterfly(1450, 1150, 0.75, rot=-15)
    a += bee(830, 1500, 0.9) + bee(1300, 1480, 0.9, rot=-10)
    a += flower_row(110, 1990, 2730, seed=139, n=7, sizes=(140, 180), kinds=("rose", "daisy", "anemone"))
    p, _ = plaque(1050, 340, [("Jeg takker dig, fordi jeg er underfuldt skabt,", S), ("underfulde er dine gerninger,", S),
                              ("jeg ved det fuldt ud!", S)], "SALME 139,14", size=46)
    return frame_page(a + p)


# =========================================================== 18. Prædikerens Bog 3,1
def page_pred3():
    a = ""
    rng = random.Random(3)
    X0, X1, Y0, Y1 = 110, 1990, 600, 2860
    XM, YM = 1050, 1730
    a += Ln(f"M{XM},{Y0} L{XM},{Y1} M{X0},{YM} L{X1},{YM}", SW)
    # forår (øverst venstre): blomstrende gren, fugl og tulipaner
    a += blossom_branch([(110, 900), (400, 870), (700, 820), (980, 760)], 46, 16,
                        flowers=[(330, 820, 70, 0), (520, 930, 64, 20), (700, 760, 66, 10), (880, 840, 60, 30), (450, 760, 50, 5)],
                        buds=[(600, 830, -60), (960, 770, -20)],
                        leaves=[(260, 885, 60, 110), (620, 845, -150, 100), (820, 800, 80, 90)])
    a += songbird(560, 860, 0.8)
    a += P(smooth([(110, 1500), (500, 1450), (1050, 1500)]) + f" L{XM},{YM} L110,{YM}Z", SWD)
    for (x, c) in ((250, 1560), (420, 1580), (600, 1560), (800, 1590), (950, 1570)):
        a += stem([(x, YM), (x, c - 60)], 16)
        a += Blade((x, YM - 20), (x + 70, c + 20), 46, 0.1, "lance").shape(SWD) + tulip(x, c - 110, 85)
    a += butterfly(800, 1200, 0.6, rot=12)
    # sommer (øverst højre): sol, solsikker, marker
    a += sun(1500, 900, 110)
    a += hill_fields([(XM, 1350), (1500, 1300), (1990, 1340)], YM, seed=18, rows=2)
    a += sunflower(1250, 1400, 140, seed=1) + sunflower(1780, 1420, 150, seed=2)
    a += bee(1500, 1500, 0.8) + flower_row(1100, 1990, 1640, seed=81, n=4, sizes=(70, 90), kinds=('daisy', 'anemone'), leaves=False)
    # efterår (nederst venstre): ahornblade, svampe, pindsvin
    for (x, y, R, r) in ((250, 1900, 90, -20), (500, 1850, 80, 25), (780, 1920, 95, -40), (950, 1830, 70, 10), (380, 2100, 70, 60),
                         (850, 2150, 80, -15)):
        a += maple_leaf(x, y, R, r)
    a += P(smooth([(110, 2400), (600, 2350), (1050, 2400)]) + f" L{XM},{Y1} L110,{Y1}Z", SWD)
    a += leafy_tree(260, 2400, 420, seed=31) + leafy_tree(900, 2390, 360, seed=32)
    a += hedgehog(560, 2640, 0.9)
    a += mushroom(220, 2620, 110, 130, kind=0, seed=1) + mushroom(930, 2650, 90, 110, kind=1, seed=2)
    a += apple(380, 2750, 45) + apple(800, 2760, 42, rot=20)
    # vinter (nederst højre): snedækkede graner og snefnug
    for (x, y, R) in ((1200, 1880, 50), (1450, 1830, 40), (1700, 1900, 55), (1900, 1850, 35), (1350, 2050, 35), (1800, 2100, 45)):
        a += snowflake(x, y, R, rot=rng.uniform(0, 30))
    a += P(smooth([(XM, 2350), (1500, 2300), (1990, 2360)]) + f" L1990,{Y1} L{XM},{Y1}Z")
    a += pine(1250, 2500, 380, seed=1) + pine(1500, 2420, 460, seed=2) + pine(1780, 2480, 400, seed=3)
    for (x, y) in ((1200, 2700), (1650, 2650), (1900, 2750), (1400, 2780)):
        a += snowflake(x, y, 30)
    # lille snemand
    a += Ci(1880, 2650, 70) + Ci(1880, 2540, 50) + Ci(1868, 2530, 6, sw=1, fill=INK) + Ci(1896, 2530, 6, sw=1, fill=INK)
    a += P("M1882,2548 L1920,2556 L1882,2562Z", 2.2)
    for (x0, y0) in ((1640, 600), (110, 600)):
        pass
    p, _ = plaque(1050, 340, [("Alting har en tid,", S), ("for alt, hvad der sker under himlen,", S), ("er der et tidspunkt.", S)],
                  "PRÆDIKERENS BOG 3,1", size=48)
    # årstidsord
    from extra import label_banner
    lab = label_banner(560, 680, "Forår", 48) + label_banner(1520, 680, "Sommer", 48)
    lab += label_banner(560, 1810, "Efterår", 48) + label_banner(1520, 1810, "Vinter", 48)
    return frame_page(a + lab + p)


# =========================================================== 19. Matthæus 6,26
def page_matt6b():
    a = ""
    a += cloud(1650, 900, 380, 100, seed=3)
    a += flying_bird(1400, 700, 0.9) + flying_bird(1520, 640, 0.7) + flying_bird(1650, 720, 0.6) + flying_bird(1300, 620, 0.5)
    a += hill_fields([(110, 2050), (700, 1960), (1300, 2030), (1990, 1950)], 2860, seed=19, rows=4)
    # lade på marken uden for (de samler ikke i lade)
    lx, ly = 1650, 2120
    a += P(f"M{lx-150},{ly} L{lx-150},{ly-150} L{lx},{ly-250} L{lx+150},{ly-150} L{lx+150},{ly}Z")
    a += P(f"M{lx-60},{ly} L{lx-60},{ly-110} L{lx+60},{ly-110} L{lx+60},{ly}Z", SWD) + Ln(f"M{lx-60},{ly-110} L{lx+60},{ly} M{lx+60},{ly-110} L{lx-60},{ly}", 2.2)
    for x in (400, 520, 640):
        a += wheat((x, 2860), (x + 20, 2450), seed=x)
    # blomstrende grene med fugle
    a += blossom_branch([(110, 1250), (450, 1190), (800, 1250), (1150, 1140), (1500, 1180)], 90, 20,
                        flowers=[(260, 1130, 90, 0), (520, 1320, 84, 20), (760, 1150, 86, 10), (1000, 1290, 80, 30), (1230, 1060, 78, 5),
                                 (1420, 1270, 72, 12), (660, 1360, 64, 40), (150, 1340, 70, 25)],
                        buds=[(870, 1170, -70), (1480, 1160, -10), (420, 1120, -80)],
                        leaves=[(200, 1245, 80, 140), (680, 1235, -140, 130), (1080, 1170, 70, 120), (1300, 1150, -120, 110)])
    a += blossom_branch([(1990, 1660), (1650, 1600), (1300, 1680), (950, 1610), (650, 1680)], 90, 20,
                        flowers=[(1850, 1540, 90, 0), (1560, 1740, 84, 20), (1300, 1570, 82, 10), (1050, 1730, 78, 30), (800, 1590, 74, 5),
                                 (1720, 1760, 66, 15)],
                        buds=[(1150, 1620, -60), (700, 1660, -100)],
                        leaves=[(1880, 1640, 100, 130), (1420, 1640, -60, 120), (980, 1625, 80, 110)])
    a += songbird(450, 1190, 1.45) + songbird(1050, 1170, 1.25, flip=True)
    a += songbird(1650, 1610, 1.45, flip=True) + songbird(1180, 1660, 1.2)
    # rede
    nx, ny = 1400, 1175
    a += P(f"M{nx-110},{ny-10} Q{nx},{ny+90} {nx+110},{ny-10} Q{nx+95},{ny-55} {nx},{ny-55} Q{nx-95},{ny-55} {nx-110},{ny-10}Z")
    for k in range(3):
        a += Ln(f"M{nx-95+k*10},{ny-5+k*16} Q{nx},{ny+28+k*14} {nx+95-k*10},{ny-5+k*16}", 2.2)
    for dx in (-45, 0, 45):
        a += P(f"M{nx+dx-22},{ny-50} Q{nx+dx},{ny-110} {nx+dx+22},{ny-50}Z", 2.4) + Ci(nx + dx, ny - 85, 4, sw=1, fill=INK)
    # fugle i græsset der finder føde
    a += songbird(900, 2520, 0.9) + songbird(1150, 2560, 0.8, flip=True)
    for k in range(10):
        a += Ci(950 + k * 22, 2580 + (k % 3) * 8, 5, sw=1.6)
    a += flower_row(150, 1950, 2770, seed=26, n=6, sizes=(100, 130), kinds=("daisy", "anemone"))
    p, _ = plaque(1050, 360, [("Se himlens fugle; de sår ikke og høster ikke", S),
                              ("og samler ikke i lade, og jeres himmelske fader", S),
                              ("giver dem føden. Er I ikke langt mere værd end de?", S)], "MATTHÆUS 6,26", size=42)
    return frame_page(a + p)


# =========================================================== 20. Galaterbrevet 5,22-23
def page_gal5():
    a = ""
    # ranke der snor sig over siden og bærer ni frugter
    vine = [(110, 900), (500, 820), (900, 900), (1300, 820), (1700, 900), (1990, 860)]
    vine2 = [(110, 1450), (500, 1380), (900, 1460), (1300, 1380), (1700, 1460), (1990, 1400)]
    vine3 = [(110, 2000), (500, 1940), (900, 2020), (1300, 1940), (1700, 2020), (1990, 1960)]
    for v in (vine, vine2, vine3):
        a += stem(v, 22)
    rng = random.Random(5)
    for v in (vine, vine2, vine3):
        for k in range(len(v) - 1):
            p = lerp(v[k], v[k + 1], 0.5)
            side = -1 if k % 2 else 1
            a += leaf(p, (p[0] + 90, p[1] + side * 130), 90, bend=0.1, veins=3)
    a += tendril(300, 840, 120, 0) + tendril(1500, 1400, 120, 10, True) + tendril(700, 1960, 120, 0)
    words = ["kærlighed", "glæde", "fred", "tålmodighed", "venlighed", "godhed", "trofasthed", "mildhed", "selvbeherskelse"]
    cols = (400, 1050, 1690)
    rows = (1020, 1570, 2120)
    makers = [lambda x, y: apple(x, y, 125),
              lambda x, y: cherries(x - 20, y + 40, 70),
              lambda x, y: pear(x, y + 10, 115),
              lambda x, y: plum(x, y + 10, 115),
              lambda x, y: strawberry(x, y - 10, 120),
              lambda x, y: orange_half(x, y, 125),
              lambda x, y: grape_cluster(x, y - 110, 1.45, seed=4),
              lambda x, y: lemon(x, y, 115, rot=-15),
              lambda x, y: pomegranate(x, y, 120)]
    for i, w in enumerate(words):
        x, y = cols[i % 3], rows[i // 3]
        a += makers[i](x, y)
        a += label_banner(x, y + 185, w, 40)
    # kurv forneden
    a += basket(1050, 2620, 520, 200)
    for (x, y, f) in ((870, 2580, 0), (970, 2545, 1), (1080, 2540, 2), (1190, 2555, 0), (1270, 2590, 3), (930, 2610, 3), (1220, 2620, 2)):
        a += (apple(x, y, 52) if f == 0 else pear(x, y - 20, 48) if f == 1 else plum(x, y, 48) if f == 2 else lemon(x, y, 48, rot=10))
    a += flower_row(110, 600, 2760, seed=20, n=2, sizes=(110, 130)) + flower_row(1500, 1990, 2760, seed=21, n=2, sizes=(110, 130))
    a += butterfly(1750, 2450, 0.7, rot=-10) + bee(340, 2450, 0.9)
    p, _ = plaque(1050, 360, [("Men Åndens frugt er kærlighed, glæde, fred,", S), ("tålmodighed, venlighed, godhed, trofasthed,", S),
                              ("mildhed og selvbeherskelse.", S)], "GALATERBREVET 5,22-23", size=44)
    return frame_page(a + p)
