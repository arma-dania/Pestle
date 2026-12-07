"""Maskiner set skråt forfra (3/4-vinkel). En lille ortografisk 3D-projektion:
X = længde (fronten ved negativ X), Y = op, Z = bredde (+Z = siden nærmest os).
Vi ser fronten og den nære side og lidt ovenfra."""
import math
from geo import P, Ln, f2, g, INK, SW, SWD


class Cam:
    def __init__(self, yaw=37, pitch=14, flip=False):
        a = math.radians(yaw)
        self.vx, self.vz = -math.sin(a), math.cos(a)        # retning mod beskueren (vandret)
        self.cp, self.sp = math.cos(math.radians(pitch)), math.sin(math.radians(pitch))
        self.flip = flip

    def p(self, X, Y, Z):
        sx = X * self.vz - Z * self.vx
        dot = X * self.vx + Z * self.vz
        sy = -Y * self.cp + dot * self.sp
        return (-sx if self.flip else sx, sy)

    def facing(self, n):
        nx, ny, nz = n
        return nx * self.vx * self.cp + ny * self.sp + nz * self.vz * self.cp > 1e-6


def poly_d(pts):
    return "M" + " L".join(f2(q) for q in pts) + "Z"


def box(c, x0, x1, y0, y1, z0, z1, sw=SW, deco=None):
    """Tegner de synlige sider af en kasse. deco(face_name, quad_fn) kan tilføje detaljer."""
    o = ""
    faces = {
        "front": ((-1, 0, 0), [(x0, y0, z1), (x0, y0, z0), (x0, y1, z0), (x0, y1, z1)], lambda u, v: (x0, y0 + (y1 - y0) * v, z1 + (z0 - z1) * u)),
        "back": ((1, 0, 0), [(x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0)], lambda u, v: (x1, y0 + (y1 - y0) * v, z0 + (z1 - z0) * u)),
        "near": ((0, 0, 1), [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], lambda u, v: (x0 + (x1 - x0) * u, y0 + (y1 - y0) * v, z1)),
        "far": ((0, 0, -1), [(x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0)], lambda u, v: (x1 + (x0 - x1) * u, y0 + (y1 - y0) * v, z0)),
        "top": ((0, 1, 0), [(x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0)], lambda u, v: (x0 + (x1 - x0) * u, y1, z1 + (z0 - z1) * v)),
    }
    for name, (n, pts, param) in faces.items():
        if not c.facing(n):
            continue
        o += P(poly_d([c.p(*q) for q in pts]), sw)
        if deco:
            def quad(u0, u1, v0, v1, param=param):
                return [c.p(*param(u0, v0)), c.p(*param(u1, v0)), c.p(*param(u1, v1)), c.p(*param(u0, v1))]
            o += deco(name, quad, param)
    return o


def ring(c, cx, cy, z, r, n=40, plane="xy"):
    if plane == "xy":
        return [c.p(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n), z) for k in range(n)]
    # vandret cirkel (yz er ikke brugt) -> plane "xz": cx=X, cy=Z, z=Y
    return [c.p(cx + r * math.cos(2 * math.pi * k / n), z, cy + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


def hull(pts):
    pts = sorted(set((round(p[0], 1), round(p[1], 1)) for p in pts))
    if len(pts) < 3:
        return pts
    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def wheel3(c, X, R, z0, z1, lugs=True, hub=True):
    """Hjul med akse langs Z; z1 = den side der vender mod os."""
    n = 48
    near_z, far_z = (z1, z0) if c.facing((0, 0, 1)) else (z0, z1)
    a = ring(c, X, R, far_z, R, n)
    b = ring(c, X, R, near_z, R, n)
    o = P(poly_d(hull(a + b)))
    if lugs:
        for k in range(0, n, 2):
            ang = 2 * math.pi * k / n
            if c.facing((math.cos(ang), math.sin(ang), 0)):
                o += Ln(f"M{f2(a[k])} L{f2(b[k])}", 2.2)
    o += P(poly_d(b), SWD)
    if hub:
        o += P(poly_d(ring(c, X, R, near_z, R * 0.62, n)), SWD)
        o += P(poly_d(ring(c, X, R, near_z, R * 0.5, n)), 2.2)
        o += P(poly_d(ring(c, X, R, near_z, R * 0.2, 24)), SWD)
        for k in range(6):
            ang = 2 * math.pi * k / 6 + 0.3
            q = c.p(X + R * 0.35 * math.cos(ang), R + R * 0.35 * math.sin(ang), near_z)
            o += f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{R*0.045:.1f}" fill="{INK}"/>'
    return o


def window_deco(win_faces, inset=0.12):
    def deco(name, quad, param):
        if name not in win_faces:
            return ""
        u0, u1, v0, v1 = win_faces[name]
        q = quad(u0, u1, v0, v1)
        o = P(poly_d(q), SWD)
        # glimt
        a = (q[0][0] + (q[2][0] - q[0][0]) * 0.2, q[0][1] + (q[2][1] - q[0][1]) * 0.25)
        b = (q[0][0] + (q[2][0] - q[0][0]) * 0.45, q[0][1] + (q[2][1] - q[0][1]) * 0.75)
        o += Ln(f"M{f2(a)} L{f2(b)}", 2.0)
        return o
    return deco


def smoke3(x, y, s=1.0):
    from geo import Ci
    o = ""
    for (dx, dy, r) in ((0, 0, 22), (18, -40, 30), (45, -88, 38), (80, -140, 44)):
        o += Ci(x + dx * s, y + dy * s, r * s, sw=2.6)
    return o


# ------------------------------------------------------------------ traktor 3/4
def tractor34(x, y, s=1.0, flip=False, yaw=37):
    c = Cam(yaw=yaw, flip=flip)
    o = ""
    # fjerne hjul
    o += wheel3(c, 150, 165, -235, -150, hub=False)
    o += wheel3(c, -230, 85, -150, -100, hub=False)
    # motorhjelm
    def hood_deco(name, quad, param):
        r = ""
        if name == "front":
            r += P(poly_d(quad(0.18, 0.82, 0.12, 0.8)), SWD)
            for k in range(1, 6):
                r += Ln("M" + f2(c.p(*param(0.18, 0.12 + 0.68 * k / 6))) + " L" + f2(c.p(*param(0.82, 0.12 + 0.68 * k / 6))), 2.0)
        if name == "near":
            for k in range(4):
                u = 0.15 + k * 0.12
                r += Ln("M" + f2(c.p(*param(u, 0.55))) + " L" + f2(c.p(*param(u, 0.85))), 2.4)
            r += P(poly_d(quad(0.45, 0.95, 0.15, 0.35)), 2.2)
        return r
    o += box(c, -335, 30, 115, 265, -95, 95, deco=hood_deco)
    # forlygter på fronten
    for zz in (-62, 62):
        pts = [c.p(-337, 230 + 18 * math.sin(t), zz + 18 * math.cos(t)) for t in [2 * math.pi * k / 20 for k in range(20)]]
        o += P(poly_d(pts), SWD)
    # udstødning
    ex = [c.p(-150, 265, 0), c.p(-150, 420, 0)]
    o += Ln(f"M{f2(ex[0])} L{f2(ex[1])}", 22) + Ln(f"M{f2(ex[0])} L{f2(ex[1])}", 0.1)
    o += f'<path d="M{f2(ex[0])} L{f2(ex[1])}" stroke="{INK}" stroke-width="28" stroke-linecap="round"/>'
    o += f'<path d="M{f2(ex[0])} L{f2(ex[1])}" stroke="#fff" stroke-width="17" stroke-linecap="round"/>'
    o += smoke3(ex[1][0], ex[1][1] - 25, 0.9)
    # førerhus
    o += box(c, 10, 275, 110, 470, -125, 125, deco=window_deco({"front": (0.1, 0.9, 0.35, 0.92), "near": (0.1, 0.9, 0.35, 0.92)}))
    o += box(c, -15, 300, 470, 505, -145, 145, sw=SWD)
    # nære hjul
    o += wheel3(c, -230, 85, 100, 150)
    o += wheel3(c, 150, 165, 150, 235)
    sx, sy = 0, 0
    return g(o, x, y, s)


# ------------------------------------------------------------------ dumper 3/4
def dump_truck34(x, y, s=1.0, flip=False, yaw=35, seed=0):
    import random
    rng = random.Random(seed)
    c = Cam(yaw=yaw, flip=flip)
    o = ""
    for X in (-260, 280, 470):
        o += wheel3(c, X, 105, -200, -130, hub=False)
    # chassis
    o += box(c, -390, 580, 105, 155, -120, 120, sw=SWD)
    # førerhus
    o += box(c, -395, -110, 150, 330, -135, 135,
             deco=lambda n, quad, param: (P(poly_d(quad(0.15, 0.85, 0.15, 0.7)), SWD) +
                                          "".join(Ln("M" + f2(c.p(*param(0.15, 0.15 + 0.55 * k / 5))) + " L" + f2(c.p(*param(0.85, 0.15 + 0.55 * k / 5))), 2.0) for k in range(1, 5)))
             if n == "front" else "")
    o += box(c, -380, -110, 330, 470, -130, 130, deco=window_deco({"front": (0.08, 0.92, 0.12, 0.9), "near": (0.1, 0.85, 0.15, 0.88)}))
    for zz in (-95, 95):
        pts = [c.p(-397, 215 + 20 * math.sin(t), zz + 20 * math.cos(t)) for t in [2 * math.pi * k / 20 for k in range(20)]]
        o += P(poly_d(pts), SWD)
    # lad med last
    def bed_deco(name, quad, param):
        r = ""
        if name == "near":
            for k in range(1, 5):
                u = k / 5
                r += Ln("M" + f2(c.p(*param(u, 0.05))) + " L" + f2(c.p(*param(u, 0.95))), 2.4)
            r += Ln("M" + f2(c.p(*param(0.02, 0.5))) + " L" + f2(c.p(*param(0.98, 0.5))), 2.2)
        if name == "top":
            r += P(poly_d(quad(0.04, 0.96, 0.06, 0.94)), SWD)
        return r
    o += box(c, -80, 590, 155, 430, -150, 150, deco=bed_deco)
    # sten i ladet
    from machines import puff_rock
    for k in range(12):
        X = -40 + (k % 6) * 105 + rng.uniform(-15, 15)
        Z = -90 + (k // 6) * 120 + rng.uniform(-15, 15)
        q = c.p(X, 440, Z)
        o += P(puff_rock(q[0], q[1] - 15, 50, 32, seed + k), SWD)
    o += box(c, -110, -60, 430, 470, -140, 140, sw=SWD)  # skærm over førerhus
    for X in (-260, 280, 470):
        o += wheel3(c, X, 105, 130, 200)
    return g(o, x, y, s)


# ------------------------------------------------------------------ bulldozer 3/4
def bulldozer34(x, y, s=1.0, flip=False, yaw=35):
    c = Cam(yaw=yaw, flip=flip)
    o = ""
    # fjern larvefod
    o += box(c, -250, 330, 0, 180, -230, -140, sw=SWD)
    # krop og motor
    def body_deco(name, quad, param):
        r = ""
        if name in ("front", "near"):
            for k in range(1, 6):
                u = k / 6
                r += Ln("M" + f2(c.p(*param(u, 0.2))) + " L" + f2(c.p(*param(u, 0.8))), 2.4)
        return r
    o += box(c, -230, 60, 180, 340, -140, 140, deco=body_deco)
    ex = [c.p(-60, 340, -60), c.p(-60, 470, -60)]
    o += f'<path d="M{f2(ex[0])} L{f2(ex[1])}" stroke="{INK}" stroke-width="26" stroke-linecap="round"/>'
    o += f'<path d="M{f2(ex[0])} L{f2(ex[1])}" stroke="#fff" stroke-width="15" stroke-linecap="round"/>'
    o += smoke3(ex[1][0], ex[1][1] - 25, 0.8)
    o += box(c, 40, 300, 180, 560, -140, 140, deco=window_deco({"front": (0.1, 0.9, 0.45, 0.93), "near": (0.1, 0.9, 0.45, 0.93)}))
    o += box(c, 20, 320, 560, 590, -160, 160, sw=SWD)
    # nær larvefod
    def track_deco(name, quad, param):
        r = ""
        if name == "near":
            for k in range(1, 6):
                u = k / 6
                q = c.p(*param(u, 0.5))
                r += f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="26" fill="#fff" stroke="{INK}" stroke-width="{SWD}"/>'
            for k in range(1, 20):
                u = k / 20
                r += Ln("M" + f2(c.p(*param(u, 0.86))) + " L" + f2(c.p(*param(u, 1.0))), 2.0)
        if name == "top":
            for k in range(1, 20):
                u = k / 20
                r += Ln("M" + f2(c.p(*param(u, 0.0))) + " L" + f2(c.p(*param(u, 1.0))), 1.8)
        return r
    o += box(c, -250, 330, 0, 180, 140, 230, deco=track_deco)
    # skubbearme og blad foran
    o += box(c, -330, -230, 70, 100, 120, 160, sw=SWD)
    def blade_deco(name, quad, param):
        r = ""
        if name == "front":
            for k in range(1, 4):
                v = k / 4
                r += Ln("M" + f2(c.p(*param(0.02, v))) + " L" + f2(c.p(*param(0.98, v))), 2.2)
        return r
    o += box(c, -380, -335, 0, 215, -255, 255, deco=blade_deco)
    return g(o, x, y, s)


# samlet kasse pr. maskine (X0, X1, Y1, Z0, Z1) til beregning af pladsbehov
BOUNDS = {"tractor34": (-340, 305, 560, -240, 240), "dump_truck34": (-400, 595, 490, -205, 205),
          "bulldozer34": (-385, 335, 600, -275, 275)}


def extent34(kind, flip=False, yaw=None):
    X0, X1, Y1, Z0, Z1 = BOUNDS[kind]
    c = Cam(yaw=yaw or (37 if kind == "tractor34" else 35), flip=flip)
    pts = [c.p(X, Y, Z) for X in (X0, X1) for Y in (0, Y1) for Z in (Z0, Z1)]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return min(xs), max(xs), min(ys), max(ys)
