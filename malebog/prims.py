"""Tegne-primitiver til malebogen: alle figurer er hvide flader med sort kontur,
så de kan lægges oven på hinanden (malerens algoritme) og farvelægges."""
import math
import random

INK = "#1a1a1a"
SW = 5.0      # hovedstreg
SWD = 3.2     # detaljestreg


def _a(sw, fill="#fff"):
    return (f'fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" '
            f'stroke-linecap="round" vector-effect="non-scaling-stroke"')


def path(d, sw=SW, fill="#fff"):
    return f'<path d="{d}" {_a(sw, fill)}/>'


def line(d, sw=SWD):
    return f'<path d="{d}" {_a(sw, "none")}/>'


def circle(x, y, r, sw=SW, fill="#fff"):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" {_a(sw, fill)}/>'


def ellipse(x, y, rx, ry, rot=0, sw=SW, fill="#fff"):
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
            f'transform="rotate({rot:.1f} {x:.1f} {y:.1f})" {_a(sw, fill)}/>')


def grp(inner, x=0, y=0, s=1.0, r=0.0, flip=False, sy=None):
    sx = -s if flip else s
    sy = s if sy is None else sy
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({sx:.3f},{sy:.3f})">{inner}</g>'


def hollow(d, w_out=22, w_in=13):
    """En 'hul' streg: tyk sort streg med hvid indre – bruges til stilke og grene."""
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w_out}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w_in}" stroke-linecap="round" stroke-linejoin="round"/>')


def pts(points):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)


# ---------------------------------------------------------------- planter
def leaf(x, y, size, ang, w=0.34, veins=True):
    L, W = 100, 100 * w
    s = path(f"M0,0 C25,{-W} 65,{-W} 100,0 C65,{W} 25,{W} 0,0Z")
    if veins:
        s += line("M3,0 Q50,-3 92,0")
        for t in (22, 42, 62):
            s += line(f"M{t},-1 Q{t+9},{-W*0.35:.1f} {t+18},{-W*0.6:.1f}")
            s += line(f"M{t},1 Q{t+9},{W*0.35:.1f} {t+18},{W*0.6:.1f}")
    return grp(s, x, y, size / 100, ang)


def long_leaf(x, y, size, ang, bend=0.15):
    """Smalt, langt blad (lilje/græs)."""
    b = 100 * bend
    s = path(f"M0,0 C30,{-14-b} 70,{-10-b*2} 100,{-b*2.2} C70,{6-b*1.6} 30,{12-b*0.6} 0,0Z")
    s += line(f"M4,0 C35,{-4-b*0.8} 70,{-4-b*1.8} 94,{-b*2.1}")
    return grp(s, x, y, size / 100, ang)


def heart_leaf(x, y, size, ang):
    """Bredt hjerteformet blad (solsikke, rose)."""
    s = path("M0,0 C-10,-30 20,-55 50,-50 C85,-45 100,-15 100,0 C100,15 85,45 50,50 C20,55 -10,30 0,0Z")
    s += line("M2,0 Q50,-2 95,0")
    for t in (20, 40, 60, 78):
        s += line(f"M{t},-1 Q{t+10},-18 {t+14},-{36 - t*0.25:.0f}")
        s += line(f"M{t},1 Q{t+10},18 {t+14},{36 - t*0.25:.0f}")
    return grp(s, x, y, size / 100, ang)


def daisy(x, y, r, n=14, rot=0, seed=1):
    n = 12 if r >= 90 else 10
    rng = random.Random(seed)
    s = ""
    for i in range(n):
        a = 360 * i / n
        s += f'<g transform="rotate({a:.1f})">' + ellipse(60, 0, 40, 16) + (line("M30,0 L84,0", sw=2.6) if r >= 110 else "") + "</g>"
    s += circle(0, 0, 28)
    for _ in range(9 if r >= 110 else 4):
        rr, aa = rng.uniform(0, 17), rng.uniform(0, 6.28)
        s += circle(rr * math.cos(aa), rr * math.sin(aa), 3.5, sw=2.6)
    return grp(s, x, y, r / 100, rot)


def sunflower(x, y, r, rot=0):
    s = ""
    for layer, (n, off, ln) in enumerate(((18, 10, 100), (18, 0, 88))):
        for i in range(n):
            a = 360 * i / n + off
            s += (f'<g transform="rotate({a:.1f})">' +
                  path(f"M30,-15 Q70,-22 {ln},0 Q70,22 30,15Z") +
                  (line(f"M40,0 L{ln-14},0", sw=2.6) if r >= 140 else "") + "</g>")
    s += circle(0, 0, 44)
    s += circle(0, 0, 34, sw=SWD)
    ga = math.pi * (3 - math.sqrt(5))
    step = 3.9 if r >= 170 else 6.5
    for k in range(1, 70):
        rr = step * math.sqrt(k)
        if rr > 31:
            break
        s += circle(rr * math.cos(k * ga), rr * math.sin(k * ga), 2.2 if r >= 170 else 3.2, sw=2.2)
    return grp(s, x, y, r / 100, rot)


def wild_rose(x, y, r, rot=0):
    s = ""
    for i in range(5):
        a = 72 * i
        s += (f'<g transform="rotate({a})">' +
              path("M0,0 C-55,-25 -62,-92 -20,-98 Q-6,-100 0,-86 Q6,-100 20,-98 C62,-92 55,-25 0,0Z") +
              line("M0,-25 L0,-70", sw=2.4) +
              (line("M-6,-30 Q-22,-55 -30,-72", sw=2.4) + line("M6,-30 Q22,-55 30,-72", sw=2.4) if r >= 110 else "") + "</g>")
    s += circle(0, 0, 20)
    ns = 12 if r >= 110 else 7
    for i in range(ns):
        a = math.radians(360 / ns * i + 15)
        x1, y1 = 20 * math.cos(a), 20 * math.sin(a)
        x2, y2 = 33 * math.cos(a), 33 * math.sin(a)
        s += line(f"M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}", sw=2.4) + circle(x2, y2, 3.6, sw=2.2)
    return grp(s, x, y, r / 100, rot)


def lily(x, y, r, rot=0, squash=0.85):
    """Lilje set forfra (stjerneformet med seks kronblade)."""
    s = ""
    for k, (sc, off) in enumerate(((1.0, 0), (0.9, 60))):
        for i in range(3):
            a = 120 * i + off
            p = (f'<g transform="rotate({a}) scale({sc})">' +
                 path("M0,0 C-42,-22 -36,-80 -6,-96 Q4,-104 10,-112 Q8,-98 12,-90 C36,-70 36,-22 0,0Z") +
                 line("M0,-12 Q-3,-55 2,-92", sw=2.6) +
                 circle(-7, -40, 3, sw=2) + circle(6, -52, 3, sw=2) + circle(-4, -62, 2.6, sw=2) +
                 "</g>")
            s += p
    for i in range(6):
        a = math.radians(60 * i + 15)
        x2, y2 = 52 * math.cos(a), 52 * math.sin(a)
        s += line(f"M0,0 Q{x2*0.4:.1f},{y2*0.6:.1f} {x2:.1f},{y2:.1f}", sw=2.6)
        s += ellipse(x2, y2, 8, 4, math.degrees(a) + 90, sw=2.4)
    s += circle(0, 0, 8, sw=2.6)
    return grp(s, x, y, r / 100, rot, sy=r / 100 * squash)


def lily_bud(x, y, size, rot=0):
    s = path("M0,0 C-16,-22 -14,-72 0,-100 C14,-72 16,-22 0,0Z")
    s += line("M0,-8 Q-4,-55 0,-92", sw=2.6) + line("M-7,-12 Q-10,-50 -4,-80", sw=2.4)
    return grp(s, x, y, size / 100, rot)


def berry_sprig(x, y, size, rot=0, seed=3, flip=False):
    rng = random.Random(seed)
    s = line("M0,0 C20,-60 30,-120 25,-190", sw=SW)
    tips = [(25, -190)]
    for t, side in ((0.35, -1), (0.55, 1), (0.75, -1)):
        bx, by = 25 * t + 5, -190 * t
        ex, ey = bx + side * rng.uniform(45, 70), by - rng.uniform(40, 70)
        s += line(f"M{bx:.0f},{by:.0f} Q{(bx+ex)/2:.0f},{by-10:.0f} {ex:.0f},{ey:.0f}", sw=SWD)
        tips.append((ex, ey))
    for tx, ty in tips:
        for _ in range(3):
            dx, dy = rng.uniform(-22, 22), rng.uniform(-22, 10)
            s += line(f"M{tx:.0f},{ty:.0f} L{tx+dx:.0f},{ty+dy:.0f}", sw=2.4)
            s += circle(tx + dx, ty + dy, 12) + circle(tx + dx + 3, ty + dy - 3, 2.5, sw=2, fill=INK)
    return grp(s, x, y, size / 100, rot, flip=flip)


def grass(x, y, h, n=7, seed=0, spread=1.0):
    rng = random.Random(seed)
    s = ""
    for i in range(n):
        bx = x + (i - n / 2) * 9 * spread + rng.uniform(-4, 4)
        lean = rng.uniform(-0.45, 0.45) * h
        hh = h * rng.uniform(0.6, 1.0)
        tx, ty = bx + lean, y - hh
        s += path(f"M{bx-7:.1f},{y:.1f} Q{bx+lean*0.3:.1f},{y-hh*0.55:.1f} {tx:.1f},{ty:.1f} "
                  f"Q{bx+lean*0.3+9:.1f},{y-hh*0.5:.1f} {bx+7:.1f},{y:.1f}Z", sw=SWD)
    return s


def cattail(x, y, h, lean=0):
    tx = x + lean
    s = line(f"M{x:.0f},{y:.0f} Q{x+lean*0.4:.0f},{y-h*0.5:.0f} {tx:.0f},{y-h:.0f}", sw=SW)
    s += ellipse(x + lean * 0.8, y - h * 0.78, 16, h * 0.13, math.degrees(math.atan2(lean, h)) * 0.8)
    return s


def grape_cluster(x, y, s=1.0, seed=5):
    rng = random.Random(seed)
    out = line("M0,-30 C5,-55 -5,-70 10,-95", sw=SW)
    rows = [5, 4, 4, 3, 2, 1]
    for ri, cnt in enumerate(rows):
        for ci in range(cnt):
            gx = (ci - (cnt - 1) / 2) * 46 + rng.uniform(-4, 4)
            gy = ri * 40 + rng.uniform(-3, 3)
            out += circle(gx, gy, 26) + line(f"M{gx-13:.0f},{gy-6:.0f} Q{gx-11:.0f},{gy-15:.0f} {gx-3:.0f},{gy-17:.0f}", sw=2.4)
    return grp(out, x, y, s)


def grape_leaf(x, y, R, rot=0):
    ptsl = []
    for k in range(181):
        th = 2 * math.pi * k / 180
        r = R * (0.62 + 0.38 * abs(math.cos(2.5 * (th + math.pi / 2)))) * (1 + 0.035 * math.sin(26 * th))
        ptsl.append((r * math.cos(th), r * math.sin(th)))
    s = path("M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in ptsl) + "Z")
    for a in (-90, -18, 54, 126, 198):
        ar = math.radians(a)
        s += line(f"M0,0 L{0.85*R*math.cos(ar):.1f},{0.85*R*math.sin(ar):.1f}", sw=2.6)
    s += line(f"M0,0 L0,{R*0.9:.0f}", sw=SW)
    return grp(s, x, y, 1, rot)


def tendril(x, y, size, rot=0, flip=False):
    p = []
    for k in range(60):
        t = k / 59
        a = t * 4.2 * math.pi
        r = 60 * (1 - t) + 6
        p.append((t * 70 + r * math.cos(a) * 0.5, -r * math.sin(a) * 0.5 - t * 40))
    return grp(line("M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in p), sw=SWD), x, y, size / 100, rot, flip=flip)


# ---------------------------------------------------------------- dyr
def songbird(x, y, s=1.0, flip=False, rot=0):
    o = line("M-10,40 L-16,78 M-16,78 L-32,84 M-16,78 L-4,86", sw=SWD)
    o += line("M20,38 L22,76 M22,76 L8,84 M22,76 L34,84", sw=SWD)
    o += path("M-105,-28 C-100,-64 -55,-78 -28,-56 C0,-36 40,-34 82,-30 L178,-58 L166,-30 L184,-14 L96,6 "
              "C70,40 10,56 -40,42 C-80,30 -100,6 -105,-12Z")
    o += path("M-105,-28 L-140,-19 L-105,-11Z", sw=SWD)
    o += circle(-74, -37, 7, sw=2, fill=INK) + circle(-72, -39, 2, sw=1, fill="#fff")
    o += path("M-22,-22 C18,-46 72,-30 110,-6 C72,16 18,22 -22,-22Z", sw=SWD)
    o += line("M10,-18 Q45,-12 92,-6 M20,-4 Q55,4 85,4 M-5,-26 Q30,-30 60,-24", sw=2.4)
    o += line("M104,-26 L170,-50 M104,-14 L172,-30", sw=2.4)
    o += line("M-92,-4 C-75,22 -40,32 -8,30", sw=2.4)
    return grp(o, x, y, s, rot, flip=flip)


def flying_bird(x, y, s=1.0, flip=False):
    d = "M-60,0 C-45,-22 -20,-22 0,4 C20,-22 45,-22 60,0 C42,-10 22,-8 0,14 C-22,-8 -42,-10 -60,0Z"
    return grp(path(d, sw=SWD), x, y, s, flip=flip)


def butterfly(x, y, s=1.0, rot=0):
    half = (path("M0,-4 C25,-75 100,-90 92,-38 C86,-8 40,-4 0,0Z") +
            line("M8,-8 C28,-55 78,-66 76,-38 C72,-18 40,-12 8,-8", sw=2.4) +
            circle(58, -42, 11, sw=2.6) + circle(82, -56, 5, sw=2.2) +
            path("M0,3 C42,4 74,26 58,56 C42,78 10,52 0,8Z") +
            circle(36, 32, 9, sw=2.6) + line("M6,10 C30,14 50,30 44,48", sw=2.4))
    o = half + f'<g transform="scale(-1,1)">{half}</g>'
    o += ellipse(0, 6, 7, 34) + circle(0, -32, 8)
    o += line("M-3,-38 C-10,-60 -18,-70 -26,-74 M3,-38 C10,-60 18,-70 26,-74", sw=2.4)
    o += circle(-26, -74, 3.5, sw=2, fill=INK) + circle(26, -74, 3.5, sw=2, fill=INK)
    return grp(o, x, y, s, rot)


def puffy_path(cx, cy, rx, ry, n, seed=0, flat_bottom=False, jitter=0.12, large=1):
    rng = random.Random(seed)
    if flat_bottom:
        angs = [math.pi + math.pi * k / (n - 1) for k in range(n)]
    else:
        angs = [2 * math.pi * k / n for k in range(n)]
    p = []
    for a in angs:
        j = 1 + rng.uniform(-jitter, jitter)
        p.append((cx + rx * j * math.cos(a), cy + ry * j * math.sin(a)))
    if flat_bottom:
        p[0] = (cx - rx, cy)
        p[-1] = (cx + rx, cy)
    d = f"M{p[0][0]:.1f},{p[0][1]:.1f}"
    seq = p[1:] if flat_bottom else p[1:] + [p[0]]
    prev = p[0]
    for q in seq:
        ch = math.dist(prev, q)
        d += f" A{ch*0.58:.1f},{ch*0.58:.1f} 0 {large} 1 {q[0]:.1f},{q[1]:.1f}"
        prev = q
    return d + " Z"


def cloud(cx, cy, w, h, seed=0):
    return path(puffy_path(cx, cy, w / 2, h, 7, seed=seed, flat_bottom=True, jitter=0.08))


def sheep(x, y, s=1.0, flip=False, lying=False, seed=0):
    o = ""
    if not lying:
        for lx in (-70, -35, 40, 75):
            o += path(f"M{lx-11},40 L{lx-10},122 Q{lx},130 {lx+10},122 L{lx+11},40Z", sw=SWD)
            o += line(f"M{lx-10},108 L{lx+10},108", sw=2.4)
    else:
        o += path("M-60,52 Q-20,70 20,60 L18,72 Q-20,80 -62,66Z", sw=SWD)
    o += path(puffy_path(0, 0, 125, 72, 15, seed=seed, jitter=0.06))
    for k in range(5):
        rng = random.Random(seed * 10 + k)
        ax, ay = rng.uniform(-70, 80), rng.uniform(-35, 30)
        o += line(f"M{ax:.0f},{ay:.0f} a14,14 0 1 1 18,4", sw=2.4)
    # hoved
    o += ellipse(-200, -78, 26, 11, -30, sw=SWD)
    o += ellipse(-118, -84, 26, 11, 30, sw=SWD)
    o += ellipse(-160, -40, 40, 54, 22)
    o += path(puffy_path(-158, -88, 36, 18, 7, seed=seed + 3, jitter=0.05), sw=SWD)
    o += circle(-176, -42, 5.5, sw=2, fill=INK) + circle(-146, -48, 5.5, sw=2, fill=INK)
    o += line("M-190,4 Q-182,12 -172,6 M-181,-8 L-181,9", sw=2.4)
    return grp(o, x, y, s, flip=flip)


def eagle(x, y, s=1.0):
    """Svævende ørn set forfra med udbredte vinger."""
    def wing():
        o = ""
        # håndsvingfjer ('fingre')
        base0, base1 = (520, -170), (585, -40)
        for i in range(6):
            t = i / 5
            bx = base0[0] + (base1[0] - base0[0]) * t
            by = base0[1] + (base1[1] - base0[1]) * t
            ang = math.radians(-28 + i * 13)
            L = 150 - abs(i - 2) * 14
            ex, ey = bx + L * math.cos(ang), by + L * math.sin(ang)
            nx, ny = -math.sin(ang) * 17, math.cos(ang) * 17
            o += path(f"M{bx-nx:.0f},{by-ny:.0f} L{ex-nx*0.6:.0f},{ey-ny*0.6:.0f} "
                      f"Q{ex+math.cos(ang)*22:.0f},{ey+math.sin(ang)*22:.0f} {ex+nx*0.6:.0f},{ey+ny*0.6:.0f} "
                      f"L{bx+nx:.0f},{by+ny:.0f}Z", sw=SWD)
            o += line(f"M{bx:.0f},{by:.0f} L{ex:.0f},{ey:.0f}", sw=2.2)
        # vingens hovedflade m. bølget bagkant
        d = "M40,-110 C200,-200 400,-220 540,-190 L610,-30"
        prev = (610, -30)
        scal = [(540, 0), (470, 25), (400, 45), (330, 60), (260, 70), (190, 74), (120, 72), (55, 60)]
        for q in scal:
            ch = math.dist(prev, q)
            d += f" A{ch*0.6:.0f},{ch*0.6:.0f} 0 0 1 {q[0]},{q[1]}"
            prev = q
        d += " Z"
        o += path(d)
        # dækfjer-rækker
        for row, (yy, r0) in enumerate(((-120, 0), (-70, 1), (-20, 0))):
            dd = f"M{70 + row*10},{yy+40}"
            xs = list(range(120 + row * 10, 540 - row * 30, 62))
            for xx in xs:
                yv = yy + 40 - (xx - 70) * 0.10 + row * 8
                dd += f" A34,34 0 0 0 {xx},{yv:.0f}"
            o += line(dd, sw=2.6)
        for q in scal[:-1]:
            o += line(f"M{q[0]},{q[1]} L{q[0]-25},{q[1]-55}", sw=2.2)
        return o

    o = wing() + f'<g transform="scale(-1,1)">{wing()}</g>'
    # hale
    o += path("M-45,150 L-85,330 Q0,365 85,330 L45,150Z")
    for xx in (-50, -18, 18, 50):
        o += line(f"M{xx*0.5:.0f},170 L{xx:.0f},336", sw=2.4)
    # krop
    o += path("M-62,-120 C-90,-20 -80,100 -40,175 Q0,195 40,175 C80,100 90,-20 62,-120Z")
    for yy in (-40, 10, 60, 110):
        o += line(f"M-40,{yy} Q-20,{yy+18} 0,{yy} Q20,{yy+18} 40,{yy}", sw=2.4)
    # kløer
    o += path("M-40,165 L-48,205 L-30,212 L-20,180Z", sw=SWD) + path("M40,165 L48,205 L30,212 L20,180Z", sw=SWD)
    # hoved (hvidt) med zigzag-hals
    o += path("M-62,-120 C-95,-200 -60,-290 0,-292 C60,-290 95,-200 62,-120 "
              "L44,-140 L30,-114 L15,-140 L0,-112 L-15,-140 L-30,-114 L-44,-140Z")
    o += circle(-36, -222, 10, sw=2.4, fill=INK) + circle(36, -222, 10, sw=2.4, fill=INK)
    o += circle(-33, -225, 3, sw=1, fill="#fff") + circle(39, -225, 3, sw=1, fill="#fff")
    o += line("M-62,-238 L-22,-232 M62,-238 L22,-232", sw=SW)
    o += path("M-24,-222 C-28,-175 -10,-145 0,-130 C10,-145 28,-175 24,-222 Q0,-234 -24,-222Z")
    o += line("M-22,-212 Q0,-202 22,-212", sw=2.4)
    o += path("M-8,-150 Q0,-124 8,-150Z", sw=SWD, fill=INK)
    return grp(o, x, y, s)


# ---------------------------------------------------------------- landskab
def sun(cx, cy, r, n=16, inner=True):
    o = ""
    for i in range(n):
        a = 2 * math.pi * i / n
        L = r * (1.62 if i % 2 == 0 else 1.38)
        w = math.pi / n * 0.55
        p1 = (cx + r * 1.12 * math.cos(a - w), cy + r * 1.12 * math.sin(a - w))
        p2 = (cx + L * math.cos(a), cy + L * math.sin(a))
        p3 = (cx + r * 1.12 * math.cos(a + w), cy + r * 1.12 * math.sin(a + w))
        o += path("M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in (p1, p2, p3)) + "Z", sw=SWD)
    o += circle(cx, cy, r)
    if inner:
        o += circle(cx, cy, r * 0.72, sw=SWD)
    return o


def rays(cx, cy, r0, r1, n, a0=0, a1=360):
    """Brede solstråler som farvelægbare kiler."""
    o = ""
    span = (a1 - a0) / n
    for i in range(0, n, 2):
        aa = math.radians(a0 + i * span)
        bb = math.radians(a0 + (i + 1) * span)
        p = [(cx + r0 * math.cos(aa), cy + r0 * math.sin(aa)), (cx + r1 * math.cos(aa), cy + r1 * math.sin(aa)),
             (cx + r1 * math.cos(bb), cy + r1 * math.sin(bb)), (cx + r0 * math.cos(bb), cy + r0 * math.sin(bb))]
        o += path("M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in p) + "Z", sw=SWD)
    return o


def star(cx, cy, R, rot=0, sw=SWD):
    p = []
    for k in range(10):
        a = math.radians(rot - 90 + 36 * k)
        rr = R if k % 2 == 0 else R * 0.45
        p.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return path("M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in p) + "Z", sw=sw)


def sparkle(cx, cy, R):
    r = R * 0.22
    d = (f"M{cx},{cy-R} Q{cx+r},{cy-r} {cx+R},{cy} Q{cx+r},{cy+r} {cx},{cy+R} "
         f"Q{cx-r},{cy+r} {cx-R},{cy} Q{cx-r},{cy-r} {cx},{cy-R}Z")
    return path(d, sw=SWD)


def moon(cx, cy, R, rot=-25):
    d, R2 = R * 0.55, R * 0.86
    xi = (d * d + R * R - R2 * R2) / (2 * d)
    yi = math.sqrt(R * R - xi * xi)
    p = (f"M{xi:.1f},{-yi:.1f} A{R},{R} 0 1 0 {xi:.1f},{yi:.1f} "
         f"A{R2:.1f},{R2:.1f} 0 1 1 {xi:.1f},{-yi:.1f}Z")
    o = path(p)
    o += circle(-R * 0.55, -R * 0.1, R * 0.12, sw=2.4) + circle(-R * 0.4, R * 0.4, R * 0.08, sw=2.4)
    o += circle(-R * 0.7, R * 0.3, R * 0.06, sw=2.4)
    return grp(o, cx, cy, 1, rot)


def mountains(peaks, base_y, snow=True, seed=0):
    rng = random.Random(seed)
    x0, x1 = peaks[0][0], peaks[-1][0]
    d = f"M{x0},{base_y} " + " ".join(f"L{a},{b}" for a, b in peaks) + f" L{x1},{base_y}Z"
    o = path(d)
    for i in range(1, len(peaks) - 1):
        px, py = peaks[i]
        lx, ly = peaks[i - 1]
        rx, ry = peaks[i + 1]
        if py > ly or py > ry:  # dal, ikke top
            continue
        if snow:
            t = 0.36
            a = (px + (lx - px) * t, py + (ly - py) * t)
            b = (px + (rx - px) * t, py + (ry - py) * t)
            zz = [a]
            m = 5
            for k in range(1, m):
                xx = a[0] + (b[0] - a[0]) * k / m
                yy = a[1] + (b[1] - a[1]) * k / m + (-28 if k % 2 else 22) * rng.uniform(0.7, 1.2)
                zz.append((xx, yy))
            zz.append(b)
            o += path(f"M{px},{py} L" + " L".join(f"{u:.0f},{v:.0f}" for u, v in zz) + "Z", sw=SWD)
        # skyggelinje ned ad fjeldsiden
    return o


def pine(x, base, h, w=None):
    w = w or h * 0.42
    o = path(f"M{x-w*0.07:.0f},{base} L{x-w*0.07:.0f},{base-h*0.18:.0f} L{x+w*0.07:.0f},{base-h*0.18:.0f} L{x+w*0.07:.0f},{base}Z", sw=SWD)
    tiers = 4
    for t in range(tiers):
        tb = base - h * 0.14 - t * h * 0.2
        tw = w * (1 - t * 0.2) / 2
        tt = tb - h * 0.36
        if t == tiers - 1:
            tt = base - h
        d = f"M{x:.0f},{tt:.0f} L{x+tw:.0f},{tb:.0f}"
        nsc = 4
        prev = (x + tw, tb)
        for k in range(1, nsc + 1):
            q = (x + tw - 2 * tw * k / nsc, tb)
            ch = math.dist(prev, q)
            d += f" A{ch*0.6:.0f},{ch*0.45:.0f} 0 0 1 {q[0]:.0f},{q[1]:.0f}"
            prev = q
        o += path(d + "Z")
    return o


def round_tree(x, base, h, seed=0, canopy=0.55):
    cw = h * canopy
    o = path(f"M{x-h*0.06:.0f},{base} Q{x-h*0.03:.0f},{base-h*0.3:.0f} {x-h*0.04:.0f},{base-h*0.5:.0f} "
             f"L{x+h*0.04:.0f},{base-h*0.5:.0f} Q{x+h*0.03:.0f},{base-h*0.3:.0f} {x+h*0.06:.0f},{base}Z", sw=SWD)
    o += path(puffy_path(x, base - h * 0.66, cw / 2, h * 0.34, 11, seed=seed, jitter=0.08))
    rng = random.Random(seed)
    for _ in range(5):
        ax, ay = x + rng.uniform(-0.3, 0.25) * cw, base - h * 0.66 + rng.uniform(-0.2, 0.15) * h
        o += line(f"M{ax:.0f},{ay:.0f} a{h*0.05:.0f},{h*0.05:.0f} 0 0 1 {h*0.08:.0f},0", sw=2.4)
    return o


def hill(x0, x1, y_left, y_right, peak_x, peak_y, bottom):
    d = (f"M{x0},{bottom} L{x0},{y_left} Q{(x0+peak_x)/2:.0f},{peak_y} {peak_x},{peak_y} "
         f"Q{(peak_x+x1)/2:.0f},{peak_y} {x1},{y_right} L{x1},{bottom}Z")
    return path(d)


def waves(x0, x1, y, amp=10, period=70, sw=SWD):
    d = f"M{x0:.0f},{y:.0f}"
    x = x0
    up = True
    while x < x1:
        nx = min(x + period / 2, x1)
        d += f" Q{(x+nx)/2:.0f},{y - amp if up else y + amp} {nx:.0f},{y:.0f}"
        up = not up
        x = nx
    return line(d, sw=sw)


def heart(cx, cy, s, sw=SW):
    d = "M0,30 C-60,-10 -45,-65 0,-35 C45,-65 60,-10 0,30Z"
    return grp(path(d, sw=sw), cx, cy, s / 60)


def stone(cx, cy, w, h, seed=0):
    return path(puffy_path(cx, cy, w / 2, h / 2, 6, seed=seed, jitter=0.15, large=0), sw=SWD)
