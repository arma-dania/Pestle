"""Blomster og planter."""
import math
import random
from geo import *

_clip_id = [0]


def _cid():
    _clip_id[0] += 1
    return f"k{_clip_id[0]}"


def sunflower(cx, cy, R, rot=0, seed=0):
    rng = random.Random(seed)
    o = ""
    for layer, (n, off, r0, r1, w) in enumerate(((21, 0.5, 0.40, 1.0, 0.27), (21, 0.0, 0.40, 0.84, 0.25))):
        for i in range(n):
            a = rot + 360 * (i + off) / n + rng.uniform(-3, 3)
            L1 = R * r1 * rng.uniform(0.94, 1.04)
            b = Blade(polar(cx, cy, R * r0, a), polar(cx, cy, L1, a + rng.uniform(-4, 4)), R * w,
                      bend=rng.uniform(-0.07, 0.07), profile="point")
            o += b.shape() + b.inner_lines(1, 0.2, 0.62)
    rc = R * 0.45
    o += Ci(cx, cy, rc)
    # kant af småblomster
    nb = 30
    for i in range(nb):
        a0 = 360 * i / nb
        p = polar(cx, cy, rc * 0.9, a0)
        o += Ci(p[0], p[1], rc * 0.09, sw=SWD * 0.9)
    rs = rc * 0.80
    o += Ci(cx, cy, rs, sw=SWD)
    cid = _cid()
    sp = ""
    rmin, rmax = rs * 0.12, rs * 1.05
    span = 1.15 * math.pi
    b = math.log(rmax / rmin) / span
    N = 15 if R > 300 else 12
    for direction in (1, -1):
        for k in range(N):
            th0 = 2 * math.pi * k / N
            ptsl = []
            for j in range(26):
                th = span * j / 25
                r = rmin * math.exp(b * th)
                ang = th0 + direction * th
                ptsl.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
            sp += Ln(smooth(ptsl), sw=SWD * 0.8)
    o += f'<clipPath id="{cid}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rs:.1f}"/></clipPath><g clip-path="url(#{cid})">{sp}</g>'
    o += Ci(cx, cy, rmin * 1.4, sw=SWD)
    return o


def rose(cx, cy, R, rot=0, seed=0):
    rng = random.Random(seed)
    o = ""
    rings = [(1.0, 5, 0.0), (0.8, 5, 36), (0.62, 5, 10), (0.46, 4, 50), (0.32, 3, 20)]
    if R < 170:
        rings = [(1.0, 5, 0.0), (0.72, 5, 36), (0.46, 4, 10)]
    for (rr, n, off) in rings:
        rout = R * rr
        rin = rout * 0.3
        span = 360 / n * 1.32
        for i in range(n):
            a0 = rot + off + 360 * i / n + rng.uniform(-6, 6)
            a1 = a0 + span
            edge = []
            for u in [k / 10 for k in range(11)]:
                bulge = 0.86 + 0.14 * math.sin(math.pi * u) + 0.03 * math.sin(3 * math.pi * u + i)
                edge.append(polar(cx, cy, rout * bulge, a0 + u * span))
            pin0, pin1 = polar(cx, cy, rin, a0 + span * 0.15), polar(cx, cy, rin, a1 - span * 0.15)
            d = f"M{f2(pin0)} L{f2(edge[0])}" + smooth(edge, start_cmd=False) + f" L{f2(pin1)}Z"
            o += P(d)
            curl = [polar(cx, cy, rout * (0.84 + 0.1 * math.sin(math.pi * u)), a0 + span * (0.18 + 0.55 * u))
                    for u in [k / 6 for k in range(7)]]
            if rr >= 0.5 and R >= 170:
                o += Ln(smooth(curl))
    # midte: spiral
    ptsl = []
    for k in range(40):
        t = k / 39
        ang = math.radians(rot) + t * 3.4 * math.pi
        r = R * 0.2 * (1 - t) + R * 0.02
        ptsl.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    o += Ci(cx, cy, R * 0.21)
    o += Ln(smooth(ptsl), SW * 0.8)
    return o


def daisy(cx, cy, R, rot=0, seed=0, n=16):
    rng = random.Random(seed)
    o = ""
    for i in range(n):
        a = rot + 360 * i / n + rng.uniform(-3, 3)
        b = Blade(polar(cx, cy, R * 0.22, a), polar(cx, cy, R * rng.uniform(0.92, 1.04), a), R * 0.24,
                  bend=rng.uniform(-0.05, 0.05), profile="round")
        o += b.shape() + b.inner_lines(1, 0.25, 0.7)
    rc = R * 0.3
    o += Ci(cx, cy, rc) + Ci(cx, cy, rc * 0.68, sw=SWD)
    for i in range(14):
        p = polar(cx, cy, rc * 0.84, 360 * i / 14)
        o += Ci(p[0], p[1], rc * 0.07, sw=SWD * 0.8)
    return o


def anemone(cx, cy, R, rot=0, seed=0):
    rng = random.Random(seed)
    o = ""
    for k, (n, off, sc) in enumerate(((6, 0, 1.0),)):
        for i in range(n):
            a = rot + 360 * i / n + off + rng.uniform(-5, 5)
            b = Blade((cx, cy), polar(cx, cy, R * sc * rng.uniform(0.93, 1.03), a), R * 0.95,
                      bend=rng.uniform(-0.04, 0.04), profile="round")
            o += b.shape() + b.inner_lines(3, 0.4, 0.8, 0.55)
    rc = R * 0.3
    o += Ci(cx, cy, rc)
    for i in range(18):
        p = polar(cx, cy, rc * 1.25, 20 * i)
        q = polar(cx, cy, rc, 20 * i)
        o += Ln(f"M{f2(q)} L{f2(p)}") + Ci(p[0], p[1], R * 0.035, sw=SWD * 0.8)
    o += Ci(cx, cy, rc * 0.55, sw=SWD)
    return o


def lily_side(base, ang, L, seed=0):
    """Trompetlilje set fra siden: rør der åbner sig i tilbagebøjede kronblade."""
    rng = random.Random(seed)
    bx, by = base
    ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    nx, ny = -uy, ux
    M = (bx + ux * L * 0.45, by + uy * L * 0.45)

    def at(p, du, dn):
        return (p[0] + ux * du + nx * dn, p[1] + uy * du + ny * dn)
    w = L * 0.34
    o = ""

    def tepal(b0, tip, width, bend, curl, spots=True):
        b = Blade(b0, tip, width, bend=bend, profile="tepal", curl=curl)
        r = b.shape() + b.midrib(0.08, 0.88)
        if spots:
            for t in (0.3, 0.42, 0.55):
                p = b.spine(t)
                nn = b.normal(t)
                for sd in (-1, 1):
                    q = (p[0] + nn[0] * sd * width * 0.18, p[1] + nn[1] * sd * width * 0.18)
                    r += Ci(q[0], q[1], 3.4, sw=2, fill=INK)
        return r
    for side in (1, -1):   # bagerste
        o += tepal(at(M, -L * 0.05, side * w * 0.2), at(M, L * 0.12, side * L * 0.52), L * 0.24, side * 0.12, side * 0.2, False)
    tube = [at((bx, by), 0, L * 0.045), at((bx, by), L * 0.25, L * 0.075), at(M, 0, w * 0.5)]
    tube2 = [at(M, 0, -w * 0.5), at((bx, by), L * 0.25, -L * 0.075), at((bx, by), 0, -L * 0.045)]
    o += P(smooth(tube) + " L" + f2(tube2[0]) + smooth(tube2, start_cmd=False) + "Z")
    for k in (-0.25, 0.2):
        o += Ln(smooth([at((bx, by), L * 0.04, L * 0.01 * k * 4), at((bx, by), L * 0.25, L * 0.04 * k * 2), at(M, -L * 0.03, w * k)]))
    for side in (1, -1):   # øverst/nederst
        o += tepal(at(M, -L * 0.03, side * w * 0.42), at(M, L * 0.25, side * L * 0.55), L * 0.26, side * 0.18, side * 0.22)
    # støvdragere
    for k in range(5):
        tip = at(M, L * (0.46 + 0.05 * (k % 2)), (k - 2) * L * 0.075)
        ctrl = at(M, L * 0.2, (k - 2) * L * 0.02)
        o += Ln(f"M{f2(M)} Q{f2(ctrl)} {f2(tip)}")
        o += El(tip[0], tip[1], L * 0.036, L * 0.014, ang + 90 + (k - 2) * 8, sw=SWD)
    for side in (1, -1):   # forreste
        o += tepal(at(M, -L * 0.03, side * w * 0.1), at(M, L * 0.5, side * L * 0.25), L * 0.24, -side * 0.06, side * 0.14)
    return o


def lily_bud(base, tip, w):
    b = Blade(base, tip, w, bend=0.05, profile="leaf")
    return b.shape() + b.midrib(0.1, 0.92) + b.inner_lines(2, 0.2, 0.8, 0.6)


def tulip(cx, cy, R, ang=-90):
    o = ""
    for da, bend in ((-25, -0.1), (25, 0.1)):
        b = Blade(polar(cx, cy, R * 0.2, ang + 180), polar(cx, cy, R, ang + da), R * 0.75, bend, "petal")
        o += b.shape() + b.inner_lines(2, 0.3, 0.8, 0.5)
    b = Blade(polar(cx, cy, R * 0.25, ang + 180), polar(cx, cy, R * 1.02, ang), R * 0.8, 0, "petal")
    o += b.shape() + b.inner_lines(3, 0.3, 0.8, 0.6)
    return o


def lavender(base, tip, seed=0, n=9, size=22):
    rng = random.Random(seed)
    o = Ln(f"M{f2(base)} Q{f2(lerp(base, tip, 0.5))} {f2(tip)}", SW)
    L = math.dist(base, tip)
    ang = math.degrees(math.atan2(tip[1] - base[1], tip[0] - base[0]))
    for i in range(n):
        t = 0.45 + 0.55 * i / (n - 1)
        p = lerp(base, tip, t)
        s = size * (1 - 0.35 * t)
        for side in (-1, 1):
            q = polar(p[0], p[1], s * 0.9, ang + side * 50)
            o += El(q[0], q[1], s, s * 0.6, ang + side * 50, sw=SWD)
    return o


def wheat(base, tip, seed=0):
    o = Ln(f"M{f2(base)} L{f2(tip)}", SW)
    ang = math.degrees(math.atan2(tip[1] - base[1], tip[0] - base[0]))
    for i in range(7):
        t = 0.5 + 0.5 * i / 6
        p = lerp(base, tip, t)
        for side in (-1, 1):
            q = polar(p[0], p[1], 46, ang + side * 32)
            b = Blade(p, q, 26, 0, "leaf")
            o += b.shape(SWD) + Ln(f"M{f2(q)} L{f2(polar(q[0], q[1], 60, ang + side * 15))}", 2.2)
    return o


def berries(base, tip, seed=0, r=20):
    rng = random.Random(seed)
    o = Ln(f"M{f2(base)} Q{f2(lerp(base, tip, 0.5))} {f2(tip)}", SW)
    ang = math.degrees(math.atan2(tip[1] - base[1], tip[0] - base[0]))
    clusters = [tip]
    for t, side in ((0.45, -1), (0.7, 1)):
        p = lerp(base, tip, t)
        q = polar(p[0], p[1], math.dist(base, tip) * 0.35, ang + side * 45)
        o += Ln(f"M{f2(p)} L{f2(q)}", SWD)
        clusters.append(q)
    for c in clusters:
        for k in range(4):
            q = polar(c[0], c[1], r * rng.uniform(0.8, 1.6), rng.uniform(0, 360))
            o += Ln(f"M{f2(c)} L{f2(q)}", 2.4)
            o += Ci(q[0], q[1], r) + Ci(q[0] - r * 0.35, q[1] - r * 0.35, r * 0.22, sw=1.8, fill=INK)
    return o


def fern(base, tip, seed=0, n=14, w=0.35):
    """Bregneblad."""
    o = ""
    L = math.dist(base, tip)
    ang = math.degrees(math.atan2(tip[1] - base[1], tip[0] - base[0]))
    rng = random.Random(seed)
    sp = Blade(base, tip, 4, 0.08, "blade")
    for i in range(n):
        t = 0.12 + 0.82 * i / (n - 1)
        p = sp.spine(t)
        ll = L * w * math.sin(math.pi * (0.15 + 0.85 * (1 - t))) * 0.9
        for side in (-1, 1):
            q = polar(p[0], p[1], ll, ang + side * 62)
            b = Blade(p, q, ll * 0.32, side * 0.12, "leaf")
            o += b.shape(SWD) + b.midrib(0.1, 0.8, sw=2.2)
    o += Ln(smooth([sp.spine(k / 10) for k in range(11)]), SW)
    return o


def grass_tuft(x, y, h, n=9, seed=0, spread=14):
    rng = random.Random(seed)
    o = ""
    for i in range(n):
        bx = x + (i - n / 2) * spread + rng.uniform(-5, 5)
        lean = rng.uniform(-0.5, 0.5) * h
        hh = h * rng.uniform(0.55, 1.0)
        b = Blade((bx, y), (bx + lean, y - hh), spread * 1.1, bend=rng.uniform(-0.15, 0.15), profile="blade")
        o += b.shape(SWD)
    return o


def grape_cluster(cx, cy, s=1.0, seed=0, r=30):
    rng = random.Random(seed)
    r = r * s
    o = Ln(f"M{cx:.0f},{cy - r:.0f} q{6*s:.0f},{-40*s:.0f} {-6*s:.0f},{-80*s:.0f}", SW)
    rows = [5, 6, 5, 5, 4, 4, 3, 2, 1]
    for ri, cnt in enumerate(rows):
        for ci in range(cnt):
            gx = cx + (ci - (cnt - 1) / 2) * r * 1.62 + rng.uniform(-4, 4) * s
            gy = cy + ri * r * 1.35 + rng.uniform(-3, 3) * s
            rr = r * rng.uniform(0.92, 1.06)
            o += Ci(gx, gy, rr)
            o += Ln(f"M{gx - rr*0.55:.1f},{gy - rr*0.05:.1f} A{rr*0.6:.1f},{rr*0.6:.1f} 0 0 1 {gx - rr*0.05:.1f},{gy - rr*0.6:.1f}", 2.4)
    return o


def grape_leaf(cx, cy, R, rot=0, seed=0):
    rng = random.Random(seed)
    lobes = [(-90, 1.0), (-28, 0.85), (28 + 180 - 180, 0.0)]
    pts = []
    tips = []
    for k in range(200):
        th = 2 * math.pi * k / 200
        a = th + math.radians(90)
        base = 0.42 + 0.58 * abs(math.cos(2.5 * a)) ** 1.2
        serr = 0.04 * (1 if (k % 8) < 4 else -1) * (k % 4) / 3
        r = R * base * (1 + serr * 0.6)
        if abs(math.cos(2.5 * a)) > 0.999:
            pass
        pts.append((cx + r * math.cos(th + math.radians(rot)), cy + r * math.sin(th + math.radians(rot))))
    o = P(smooth(pts, closed=True))
    for a in (-90, -18, 54, 126, 198):
        tip = polar(cx, cy, R * 0.88, a + rot)
        o += Ln(f"M{cx:.0f},{cy:.0f} Q{f2(lerp((cx, cy), tip, 0.5))} {f2(tip)}")
        for t in (0.35, 0.6):
            p = lerp((cx, cy), tip, t)
            for side in (-1, 1):
                q = polar(p[0], p[1], R * 0.22 * (1.1 - t), a + rot + side * 50)
                o += Ln(f"M{f2(p)} L{f2(q)}", 2.2)
    return o


def tendril(x, y, size, rot=0, flip=False, turns=2.2):
    ptsl = []
    for k in range(50):
        t = k / 49
        a = t * turns * 2 * math.pi
        r = size * (0.5 * (1 - t) + 0.06)
        ptsl.append((t * size * 0.8 + r * math.cos(a) * 0.5, -r * math.sin(a) * 0.5 - t * size * 0.5))
    return g(Ln(smooth(ptsl), SWD), x, y, 1, rot, flip)
