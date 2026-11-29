import json, datetime, os
D = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(D, "data.json")))
o, h, l, c = d["o"], d["h"], d["l"], d["c"]
n = len(c)
dates = [datetime.datetime.fromtimestamp(d["t0"] + 86400 * i, datetime.timezone.utc) for i in range(n)]

# RSI 14 (Wilder)
def rsi(vals, p=14):
    out = [None] * len(vals)
    gains = losses = 0
    for i in range(1, p + 1):
        ch = vals[i] - vals[i - 1]
        gains += max(ch, 0); losses += max(-ch, 0)
    ag, al = gains / p, losses / p
    out[p] = 100 - 100 / (1 + ag / al) if al else 100
    for i in range(p + 1, len(vals)):
        ch = vals[i] - vals[i - 1]
        ag = (ag * (p - 1) + max(ch, 0)) / p
        al = (al * (p - 1) + max(-ch, 0)) / p
        out[i] = 100 - 100 / (1 + ag / al) if al else 100
    return out
R = rsi(c)

# chart geometry
W, X0, X1 = 1000, 60, 790
PY0, PY1 = 20, 340          # price panel
RY0, RY1 = 395, 480         # rsi panel
pmin, pmax = 52000, 88000
def py(v): return PY1 - (v - pmin) / (pmax - pmin) * (PY1 - PY0)
def ry(v): return RY1 - v / 100 * (RY1 - RY0)
step = (X1 - X0) / n
def x(i): return X0 + step * (i + 0.5)

svg = []
# grid
for p in range(55000, 90000, 5000):
    svg.append(f'<line x1="{X0}" x2="{X1}" y1="{py(p):.1f}" y2="{py(p):.1f}" stroke="#1f2a3a" stroke-width="1"/>')
    svg.append(f'<text x="{X0-6}" y="{py(p)+4:.1f}" fill="#6b7a90" font-size="11" text-anchor="end">{p//1000}k</text>')
# levels
levels = [
    (64000, "#f59e0b", "Opór 64 000"),
    (60000, "#94a3b8", "60 000"),
    (57773, "#22c55e", "Dołek bessy 57 773"),
    (62700, "#a78bfa", "Shorty 62 700"),
    (53500, "#38bdf8", "Realized price ~53 500"),
]
for v, col, lab in levels:
    svg.append(f'<line x1="{X0}" x2="{X1}" y1="{py(v):.1f}" y2="{py(v):.1f}" stroke="{col}" stroke-width="1.4" stroke-dasharray="6 4"/>')
    svg.append(f'<text x="{X1+80}" y="{py(v)+4:.1f}" fill="{col}" font-size="11.5" font-weight="600">{lab}</text>')
# golden pocket band
svg.append(f'<rect x="{X0}" y="{py(57770):.1f}" width="{X1-X0}" height="{py(54230)-py(57770):.1f}" fill="#22c55e" opacity="0.07"/>')
# candles
bw = step * 0.62
for i in range(n):
    up = c[i] >= o[i]
    col = "#22c55e" if up else "#ef4444"
    svg.append(f'<line x1="{x(i):.1f}" x2="{x(i):.1f}" y1="{py(h[i]):.1f}" y2="{py(l[i]):.1f}" stroke="{col}" stroke-width="1.2"/>')
    top, bot = py(max(o[i], c[i])), py(min(o[i], c[i]))
    svg.append(f'<rect x="{x(i)-bw/2:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{max(bot-top,1):.1f}" fill="{col}"/>')
# last price tag
lp = c[-1]
svg.append(f'<rect x="{X1+2}" y="{py(lp)-10:.1f}" width="70" height="20" rx="4" fill="#ef4444"/>')
svg.append(f'<text x="{X1+37}" y="{py(lp)+4:.1f}" fill="#fff" font-size="12" font-weight="700" text-anchor="middle">{lp:,.0f}</text>'.replace(",", " "))
# low marker
svg.append(f'<text x="{x(n-2):.1f}" y="{py(55090)+16:.1f}" fill="#f8fafc" font-size="11" text-anchor="middle">55 090</text>')
# date labels
for i in range(0, n, 10):
    svg.append(f'<text x="{x(i):.1f}" y="{PY1+16}" fill="#6b7a90" font-size="11" text-anchor="middle">{dates[i].strftime("%d.%m")}</text>')
# rsi panel
svg.append(f'<rect x="{X0}" y="{ry(30):.1f}" width="{X1-X0}" height="{ry(0)-ry(30):.1f}" fill="#22c55e" opacity="0.08"/>')
for v in (30, 50, 70):
    svg.append(f'<line x1="{X0}" x2="{X1}" y1="{ry(v):.1f}" y2="{ry(v):.1f}" stroke="#334155" stroke-dasharray="3 3"/>')
    svg.append(f'<text x="{X0-6}" y="{ry(v)+4:.1f}" fill="#6b7a90" font-size="11" text-anchor="end">{v}</text>')
pts = " ".join(f"{x(i):.1f},{ry(R[i]):.1f}" for i in range(n) if R[i] is not None)
svg.append(f'<polyline points="{pts}" fill="none" stroke="#a78bfa" stroke-width="2"/>')
svg.append(f'<text x="{X0}" y="{RY0-6}" fill="#a78bfa" font-size="12" font-weight="600">RSI 14 (1D) = {R[-1]:.1f}</text>')
svg.append(f'<text x="{X0}" y="{PY0-4}" fill="#cbd5e1" font-size="12" font-weight="600">BTC/USDC · OKX · 1D · ostatnie 60 dni</text>')
chart = f'<svg viewBox="0 0 {W} 495" width="100%">{"".join(svg)}</svg>'

html = open(os.path.join(D, "tpl.html"), encoding="utf-8").read().replace("{{CHART}}", chart).replace("{{RSI}}", f"{R[-1]:.1f}")
open(os.path.join(D, "raport.html"), "w", encoding="utf-8").write(html)
print("RSI calc", R[-1])
