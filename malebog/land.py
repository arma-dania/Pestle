"""Landskab: bjerge, bakker med marker, træer, skyer, sol, vand, stjerner."""
import math
import random
from geo import *

_cid = [0]


def cid():
    _cid[0] += 1
    return f"L{_cid[0]}"


def clip(shape_d, inner):
    c = cid()
    return f'<clipPath id="{c}"><path d="{shape_d}"/></clipPath><g clip-path="url(#{c})">{inner}</g>'


def mountains(peaks, base_y, seed=0, snow=True):
    """peaks: liste af (x,y) skiftevis top/dal. Hver top får en skyggeflade og snehætte."""
    rng = random.Random(seed)
    x0, x1 = peaks[0][0], peaks[-1][0]
    outline = f"M{x0},{base_y} " + " ".join(f"L{a},{b}" for a, b in peaks) + f" L{x1},{base_y}Z"
    o = P(outline)
    inner = ""
    for i in range(1, len(peaks) - 1):
        px, py = peaks[i]
        lx, ly = peaks[i - 1]
        rx, ry = peaks[i + 1]
        if py > ly or py > ry:
            continue
        # højderyg ned mod foden -> to flader
        fx = px + (rx - px) * 0.25 + rng.uniform(-40, 40)
        ridge = [(px, py)]
        for k in range(1, 6):
            t = k / 5
            ridge.append((px + (fx - px) * t + rng.uniform(-18, 18), py + (base_y - py) * t))
        inner += Ln("M" + " L".join(f2(p) for p in ridge), SWD)
        # klippestriber i skyggesiden
        for k in range(3):
            t = 0.35 + k * 0.18
            a = lerp((px, py), (rx, ry), t)
            b = (ridge[min(5, int(t * 5) + 1)][0] + 10, ridge[min(5, int(t * 5) + 1)][1])
            inner += Ln(f"M{f2(a)} L{f2(lerp(a, b, 0.55))}", 2.4)
        if snow:
            t = 0.33
            a = lerp((px, py), (lx, ly), t)
            b = lerp((px, py), (rx, ry), t)
            zz = [a]
            m = 6
            for k in range(1, m):
                q = lerp(a, b, k / m)
                zz.append((q[0], q[1] + (-34 if k % 2 else 26) * rng.uniform(0.7, 1.2)))
            zz.append(b)
            inner += P(f"M{px},{py} L" + " L".join(f2(p) for p in zz) + "Z", SWD)
            inner += Ln("M" + " L".join(f2(p) for p in ridge[:2]), SWD)
    o += clip(outline, inner)
    return o


def hill_fields(top_pts, bottom_y, seed=0, rows=4, patterns=True):
    """Bakke med marker/lapper: konturlinjer + skel + mønstre (striber, prikker, buske)."""
    rng = random.Random(seed)
    top = smooth(top_pts)
    x0, x1 = top_pts[0][0], top_pts[-1][0]
    shape = top + f" L{x1},{bottom_y} L{x0},{bottom_y}Z"
    o = P(shape)
    inner = ""

    def ytop(x):
        for i in range(len(top_pts) - 1):
            a, b = top_pts[i], top_pts[i + 1]
            if a[0] <= x <= b[0]:
                t = (x - a[0]) / (b[0] - a[0] or 1)
                return a[1] + (b[1] - a[1]) * (3 * t * t - 2 * t ** 3)
        return top_pts[-1][1]
    depth = bottom_y - min(p[1] for p in top_pts)
    offs = [0]
    for r in range(rows):
        offs.append(offs[-1] + depth / (rows + 1) * (0.6 + 0.25 * r) * rng.uniform(0.85, 1.15))
    xs = [x0 + (x1 - x0) * k / 30 for k in range(31)]
    for r in range(1, len(offs)):
        ptsl = [(x, ytop(x) + offs[r] + 18 * math.sin(x / 260 + r * 1.7)) for x in xs]
        inner += Ln(smooth(ptsl), SWD)
    # skel og mønstre i lapperne
    for r in range(len(offs) - 1):
        xcuts = sorted([x0 - 50] + [rng.uniform(x0, x1) for _ in range(2 + r)] + [x1 + 50])
        for k in range(1, len(xcuts) - 1):
            xc = xcuts[k]
            ya = ytop(xc) + offs[r] + 18 * math.sin(xc / 260 + r * 1.7)
            yb = ytop(xc) + offs[r + 1] + 18 * math.sin(xc / 260 + (r + 1) * 1.7)
            inner += Ln(f"M{xc:.0f},{ya:.0f} Q{xc + rng.uniform(-30, 30):.0f},{(ya+yb)/2:.0f} {xc + rng.uniform(-50, 50):.0f},{yb:.0f}", SWD)
        if not patterns:
            continue
        for k in range(len(xcuts) - 1):
            kind = rng.choice(("rows", "dots", "none", "rows", "bush"))
            xa, xb = xcuts[k] + 40, xcuts[k + 1] - 40
            if xb - xa < 80:
                continue
            if kind == "rows":
                nrow = 3
                for j in range(1, nrow + 1):
                    f = j / (nrow + 1)
                    ptsl = []
                    for x in [xa + (xb - xa) * q / 8 for q in range(9)]:
                        ya = ytop(x) + offs[r] + 18 * math.sin(x / 260 + r * 1.7)
                        yb = ytop(x) + offs[r + 1] + 18 * math.sin(x / 260 + (r + 1) * 1.7)
                        ptsl.append((x, ya + (yb - ya) * f))
                    inner += Ln(smooth(ptsl), 2.2)
            elif kind == "dots":
                for q in range(int((xb - xa) / 60)):
                    x = xa + 30 + q * 60
                    ya = ytop(x) + offs[r] + 18 * math.sin(x / 260 + r * 1.7)
                    yb = ytop(x) + offs[r + 1] + 18 * math.sin(x / 260 + (r + 1) * 1.7)
                    inner += Ci(x, (ya + yb) / 2 + rng.uniform(-6, 6), 6, sw=2.2)
            elif kind == "bush":
                for q in range(int((xb - xa) / 110)):
                    x = xa + 55 + q * 110
                    yb = ytop(x) + offs[r + 1] + 18 * math.sin(x / 260 + (r + 1) * 1.7)
                    inner += P(puff_d(x, yb - 26, 40, 26, 6, seed=q), SWD)
    o += clip(shape, inner)
    return o


def puff_d(cx, cy, rx, ry, n, seed=0, flat=False):
    rng = random.Random(seed)
    if flat:
        angs = [math.pi + math.pi * k / (n - 1) for k in range(n)]
    else:
        angs = [2 * math.pi * k / n for k in range(n)]
    pts = [(cx + rx * math.cos(a) * (1 + rng.uniform(-0.07, 0.07)), cy + ry * math.sin(a) * (1 + rng.uniform(-0.07, 0.07))) for a in angs]
    if flat:
        pts[0], pts[-1] = (cx - rx, cy), (cx + rx, cy)
    d = f"M{f2(pts[0])}"
    seq = pts[1:] if flat else pts[1:] + [pts[0]]
    prev = pts[0]
    for q in seq:
        ch = math.dist(prev, q)
        d += f" A{ch*0.58:.1f},{ch*0.58:.1f} 0 1 1 {f2(q)}"
        prev = q
    return d + "Z"


def cloud(cx, cy, w, h, seed=0, swirls=True):
    o = P(puff_d(cx, cy, w / 2, h, 7, seed=seed, flat=True))
    if swirls:
        rng = random.Random(seed)
        for k in range(2):
            x = cx - w * 0.25 + k * w * 0.4 + rng.uniform(-20, 20)
            y = cy - h * 0.45
            r = h * 0.28
            ptsl = [(x + r * (1 - t) * math.cos(t * 5.5), y + r * (1 - t) * math.sin(t * 5.5)) for t in [q / 20 for q in range(21)]]
            o += Ln(smooth(ptsl), 2.6)
    return o


def pine(x, base, h, w=None, seed=0):
    rng = random.Random(seed)
    w = w or h * 0.46
    o = P(f"M{x-w*0.06:.0f},{base} L{x-w*0.05:.0f},{base-h*0.2:.0f} L{x+w*0.05:.0f},{base-h*0.2:.0f} L{x+w*0.06:.0f},{base}Z", SWD)
    tiers = 5
    for t in range(tiers):
        tb = base - h * 0.12 - t * h * 0.165
        tw = w * (1 - t * 0.17) / 2
        tt = tb - h * 0.3 if t < tiers - 1 else base - h
        # grenlag med takket, hængende underkant
        d = f"M{x:.0f},{tt:.0f} Q{x + tw*0.4:.0f},{tt + (tb-tt)*0.55:.0f} {x+tw:.0f},{tb:.0f}"
        n = 5
        prev = (x + tw, tb)
        for k in range(1, n + 1):
            q = (x + tw - 2 * tw * k / n, tb + (0 if k == n else rng.uniform(-6, 6)))
            mid = ((prev[0] + q[0]) / 2, tb + tw * 0.12)
            d += f" Q{f2(mid)} {f2(q)}"
            prev = q
        d += f" Q{x - tw*0.4:.0f},{tt + (tb-tt)*0.55:.0f} {x:.0f},{tt:.0f}Z"
        o += P(d)
        for k in range(1, n):
            xx = x + tw - 2 * tw * k / n
            o += Ln(f"M{xx:.0f},{tb + tw*0.06:.0f} L{x + (xx - x)*0.55:.0f},{tb - (tb-tt)*0.45:.0f}", 2.2)
    return o


def leafy_tree(x, base, h, seed=0, wide=1.0):
    """Løvtræ: stamme med grene + krone af overlappende bladklynger."""
    rng = random.Random(seed)
    tw = h * 0.07
    o = P(f"M{x - tw*1.8:.0f},{base} Q{x - tw*0.9:.0f},{base - h*0.08:.0f} {x - tw:.0f},{base - h*0.25:.0f} "
          f"L{x - tw*0.8:.0f},{base - h*0.55:.0f} L{x + tw*0.8:.0f},{base - h*0.55:.0f} L{x + tw:.0f},{base - h*0.25:.0f} "
          f"Q{x + tw*0.9:.0f},{base - h*0.08:.0f} {x + tw*1.8:.0f},{base}Z")
    o += Ln(f"M{x - tw*0.3:.0f},{base - 10} Q{x - tw*0.4:.0f},{base - h*0.2:.0f} {x - tw*0.2:.0f},{base - h*0.4:.0f}", 2.4)
    o += Ln(f"M{x + tw*0.4:.0f},{base - 20} Q{x + tw*0.3:.0f},{base - h*0.15:.0f} {x + tw*0.5:.0f},{base - h*0.3:.0f}", 2.4)
    cy = base - h * 0.68
    R = h * 0.36 * wide
    blobs = []
    for k in range(9):
        a = rng.uniform(0, 2 * math.pi)
        rr = rng.uniform(0.2, 0.62)
        blobs.append((x + R * rr * math.cos(a) * 1.1, cy + R * rr * math.sin(a) * 0.85, R * rng.uniform(0.36, 0.48)))
    blobs.sort(key=lambda b: -b[1])
    blobs = list(reversed(blobs))
    for (bx, by, br) in blobs:
        o += P(puff_d(bx, by, br, br * 0.85, 9, seed=int(bx)))
        for k in range(2):
            ax, ay = bx + rng.uniform(-0.4, 0.3) * br, by + rng.uniform(-0.3, 0.3) * br
            o += Ln(f"M{ax:.0f},{ay:.0f} a{br*0.18:.0f},{br*0.18:.0f} 0 0 1 {br*0.3:.0f},0", 2.4)
    return o


def sun(cx, cy, r, n=16, face=False):
    o = ""
    for i in range(n):
        a = 360 * i / n
        L = r * (1.75 if i % 2 == 0 else 1.45)
        b = Blade(polar(cx, cy, r * 0.95, a), polar(cx, cy, L, a), r * (0.34 if i % 2 == 0 else 0.26),
                  bend=0.12 if i % 2 else -0.12, profile="lance")
        o += b.shape(SWD) + (b.midrib(0.2, 0.7, 2.2) if i % 2 == 0 else "")
    o += Ci(cx, cy, r) + Ci(cx, cy, r * 0.78, sw=SWD)
    for i in range(12):
        p = polar(cx, cy, r * 0.89, 30 * i)
        o += Ci(p[0], p[1], r * 0.05, sw=2.2)
    return o


def ray_fan(cx, cy, r0, r1, n, a0=0, a1=360, wavy=False):
    o = ""
    span = (a1 - a0) / n
    for i in range(0, n, 2):
        aa, bb = a0 + i * span, a0 + (i + 1) * span
        p = [polar(cx, cy, r0, aa), polar(cx, cy, r1, aa), polar(cx, cy, r1, bb), polar(cx, cy, r0, bb)]
        o += P("M" + " L".join(f2(q) for q in p) + "Z", SWD)
    return o


def waves_band(x0, x1, y, amp=14, period=90, rows=1, gap=36, sw=SWD):
    o = ""
    for r in range(rows):
        d = ""
        x = x0 + (r % 2) * period / 2
        yy = y + r * gap
        while x < x1:
            d += f"M{x:.0f},{yy:.0f} q{period*0.25:.0f},{-amp:.0f} {period*0.5:.0f},0 q{period*0.12:.0f},{amp*0.6:.0f} {-period*0.05:.0f},{amp*0.9:.0f} "
            x += period
        o += Ln(d, sw)
    return o


def star(cx, cy, R, rot=0, sw=SWD, inner=True):
    p = [polar(cx, cy, R if k % 2 == 0 else R * 0.45, rot - 90 + 36 * k) for k in range(10)]
    o = P("M" + " L".join(f2(q) for q in p) + "Z", sw)
    if inner and R > 40:
        q = [polar(cx, cy, (R if k % 2 == 0 else R * 0.45) * 0.55, rot - 90 + 36 * k) for k in range(10)]
        o += Ln("M" + " L".join(f2(z) for z in q) + "Z", 2.2)
    return o


def sparkle(cx, cy, R):
    r = R * 0.2
    d = (f"M{cx},{cy-R} Q{cx+r},{cy-r} {cx+R},{cy} Q{cx+r},{cy+r} {cx},{cy+R} "
         f"Q{cx-r},{cy+r} {cx-R},{cy} Q{cx-r},{cy-r} {cx},{cy-R}Z")
    return P(d, SWD)


def moon(cx, cy, R, rot=-25):
    d, R2 = R * 0.55, R * 0.86
    xi = (d * d + R * R - R2 * R2) / (2 * d)
    yi = math.sqrt(R * R - xi * xi)
    p = (f"M{xi:.1f},{-yi:.1f} A{R},{R} 0 1 0 {xi:.1f},{yi:.1f} A{R2:.1f},{R2:.1f} 0 1 1 {xi:.1f},{-yi:.1f}Z")
    o = P(p)
    for (a, b, c) in ((-0.55, -0.1, 0.12), (-0.42, 0.42, 0.09), (-0.72, 0.3, 0.06), (-0.3, -0.6, 0.07)):
        o += Ci(R * a, R * b, R * c, sw=2.4)
    return g(o, cx, cy, 1, rot)


def swirl(cx, cy, r, turns=1.6, sw=SWD, cw=1):
    ptsl = []
    for k in range(60):
        t = k / 59
        a = cw * t * turns * 2 * math.pi
        rr = r * (1 - t * 0.85)
        ptsl.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return Ln(smooth(ptsl), sw)


def stone(cx, cy, w, h, seed=0):
    rng = random.Random(seed)
    pts = [(cx + w / 2 * math.cos(a) * rng.uniform(0.85, 1.1), cy + h / 2 * math.sin(a) * rng.uniform(0.85, 1.1))
           for a in [2 * math.pi * k / 7 for k in range(7)]]
    return P(smooth(pts, closed=True), SWD) + Ln(f"M{cx - w*0.25:.0f},{cy - h*0.1:.0f} q{w*0.15:.0f},{-h*0.2:.0f} {w*0.3:.0f},{-h*0.1:.0f}", 2.2)
