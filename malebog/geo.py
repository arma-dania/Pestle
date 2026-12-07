"""Geometri-hjælpere: glatte kurver, buede 'blade' (blade, kronblade, fjer) m.m."""
import math

INK = "#1a1a1a"
SW = 5.5    # kontur
SWD = 3.0   # detalje


def _a(sw, fill):
    return (f'fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"')


def P(d, sw=SW, fill="#fff"):
    return f'<path d="{d}" {_a(sw, fill)}/>'


def Ln(d, sw=SWD):
    return f'<path d="{d}" {_a(sw, "none")}/>'


def Ci(x, y, r, sw=SW, fill="#fff"):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" {_a(sw, fill)}/>'


def El(x, y, rx, ry, rot=0, sw=SW, fill="#fff"):
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
            f'transform="rotate({rot:.1f} {x:.1f} {y:.1f})" {_a(sw, fill)}/>')


def f2(p):
    return f"{p[0]:.1f},{p[1]:.1f}"


def smooth(points, closed=False, start_cmd=True):
    """Catmull-Rom gennem punkterne -> kubisk Bezier-sti."""
    pts = list(points)
    n = len(pts)
    if n < 2:
        return ""
    d = f"M{f2(pts[0])}" if start_cmd else ""
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[0]
        p1 = pts[i % n]
        p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else pts[-1]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{f2(c1)} {f2(c2)} {f2(p2)}"
    if closed:
        d += "Z"
    return d


def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def polar(cx, cy, r, a_deg):
    a = math.radians(a_deg)
    return (cx + r * math.cos(a), cy + r * math.sin(a))


PROFILES = {
    "leaf": lambda t: math.sin(math.pi * t) ** 0.85 * (1 - 0.2 * t),
    "lance": lambda t: math.sin(math.pi * t ** 0.75) ** 1.1,
    "round": lambda t: (min(t * 3.2, 1) ** 0.6) * max(0.0, 1 - t ** 4) ** 0.5,
    "petal": lambda t: (t ** 0.55) * max(0.0, 1 - t ** 2.6) ** 0.55,
    "point": lambda t: math.sin(math.pi * t ** 0.7),
    "feather": lambda t: (min(t * 5, 1) ** 0.5) * max(0.0, 1 - t ** 6) ** 0.5,
    "blade": lambda t: (1 - t) ** 0.9,
    "tepal": lambda t: (min(t * 2.2, 1) ** 0.7) * max(0.0, 1 - t ** 1.7) ** 0.75,
}


class Blade:
    """En form langs en buet midterlinje. bend: sideudbøjning i andel af længden."""

    def __init__(self, p0, p1, width, bend=0.0, profile="leaf", asym=0.0, n=26, curl=0.0):
        self.p0, self.p1 = p0, p1
        L = math.dist(p0, p1)
        self.L = L
        dx, dy = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L
        self.nx, self.ny = -dy, dx
        mid = lerp(p0, p1, 0.5)
        self.c = (mid[0] + self.nx * bend * L, mid[1] + self.ny * bend * L)
        self.curl = curl
        self.w = width
        self.f = PROFILES[profile] if isinstance(profile, str) else profile
        self.asym = asym
        self.n = n

    def spine(self, t):
        a, b, c = self.p0, self.c, self.p1
        x = (1 - t) ** 2 * a[0] + 2 * (1 - t) * t * b[0] + t * t * c[0]
        y = (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * b[1] + t * t * c[1]
        if self.curl:
            k = self.curl * self.L * t ** 3
            x += self.nx * k
            y += self.ny * k
        return (x, y)

    def normal(self, t):
        e = 1e-3
        p = self.spine(max(0, t - e))
        q = self.spine(min(1, t + e))
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = math.hypot(dx, dy) or 1
        return (-dy / L, dx / L)

    def edge(self, t, side):
        s = self.spine(t)
        nx, ny = self.normal(t)
        w = self.f(t) * self.w / 2 * (1 + side * self.asym)
        return (s[0] + nx * w * side, s[1] + ny * w * side)

    def d(self):
        ts = [i / self.n for i in range(self.n + 1)]
        left = [self.edge(t, 1) for t in ts]
        right = [self.edge(t, -1) for t in ts]
        d = smooth(left)
        d += " L" + f2(right[-1]) + smooth(list(reversed(right)), start_cmd=False)
        return d + "Z"

    def shape(self, sw=SW):
        return P(self.d(), sw)

    def midrib(self, t0=0.03, t1=0.9, sw=SWD):
        return Ln(smooth([self.spine(t0 + (t1 - t0) * i / 8) for i in range(9)]), sw)

    def veins(self, k=4, t0=0.15, t1=0.75, reach=0.85, lean=0.12, sw=SWD * 0.85, sides=(1, -1)):
        o = ""
        for i in range(k):
            t = t0 + (t1 - t0) * i / max(1, k - 1)
            for side in sides:
                a = self.spine(t)
                b = self.edge(min(1, t + lean), side)
                b = lerp(a, b, reach)
                m = lerp(a, b, 0.5)
                s2 = self.spine(min(1, t + lean * 0.5))
                ctrl = lerp(m, s2, 0.35)
                o += Ln(f"M{f2(a)} Q{f2(ctrl)} {f2(b)}", sw)
        return o

    def inner_lines(self, k=2, t0=0.12, t1=0.7, spread=0.45, sw=SWD * 0.85):
        o = ""
        for j in range(k):
            off = (j - (k - 1) / 2) * spread / max(1, k - 1) * 2 if k > 1 else 0
            ptsl = []
            for i in range(9):
                t = t0 + (t1 - t0) * i / 8
                s = self.spine(t)
                nx, ny = self.normal(t)
                w = self.f(t) * self.w / 2 * off
                ptsl.append((s[0] + nx * w, s[1] + ny * w))
            o += Ln(smooth(ptsl), sw)
        return o


def leaf(base, tip, width, bend=0.1, veins=4, profile="leaf", serr=0, sw=SW):
    b = Blade(base, tip, width, bend, profile)
    o = b.shape(sw) + b.midrib()
    if veins:
        o += b.veins(veins)
    return o


def stem(points, w=16, sw=SW):
    """Hul stilk (to konturer) langs en glat kurve."""
    d = smooth(points)
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + sw*2:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def tapered_stem(points, w0, w1, sw=SW):
    """Stilk/stamme der smalner af – lukket form."""
    n = len(points)
    left, right = [], []
    for i, p in enumerate(points):
        q = points[min(i + 1, n - 1)]
        r = points[max(i - 1, 0)]
        dx, dy = q[0] - r[0], q[1] - r[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = (w0 + (w1 - w0) * i / (n - 1)) / 2
        left.append((p[0] + nx * w, p[1] + ny * w))
        right.append((p[0] - nx * w, p[1] - ny * w))
    d = smooth(left) + " L" + f2(right[-1]) + smooth(list(reversed(right)), start_cmd=False) + "Z"
    return P(d, sw)


def g(inner, x=0, y=0, s=1.0, r=0.0, flip=False):
    sx = -s if flip else s
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({r:.1f}) scale({sx:.4f},{s:.4f})">{inner}</g>'
