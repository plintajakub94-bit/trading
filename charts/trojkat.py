import json, datetime, os
D = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(D, "tri.json")))
o, h, l, c, t = d["o"], d["h"], d["l"], d["c"], d["t"]
n = len(c); fut = 18; N = n + fut
PL = datetime.timezone(datetime.timedelta(hours=1))

W, H = 1500, 860
X0, X1 = 70, 1060
Y0, Y1 = 50, 800
lo, hi = 52500, 66500
def py(v): return Y1 - (v - lo) / (hi - lo) * (Y1 - Y0)
step = (X1 - X0) / N
def x(i): return X0 + step * (i + 0.5)
def f(v): return f"{v:,.0f}".replace(",", " ")

# trendlines through pivots
iA, vA = 23, 55090.0      # 21.11 low
iB, vB = 49, 57224.4      # 25.11 low
iC, vC = 37, 64533.9      # 23.11 high
iD, vD = 60, 62149.3      # 27.11 high
sL = (vB - vA) / (iB - iA)
sU = (vD - vC) / (iD - iC)
lower = lambda i: vA + sL * (i - iA)
upper = lambda i: vC + sU * (i - iC)
apex = (vC - sU * iC - vA + sL * iA) / (sL - sU)
last = n - 1
Lnow, Unow = lower(last), upper(last)

s = []
for p in range(53000, 66001, 1000):
    s.append(f'<line x1="{X0}" x2="{X1}" y1="{py(p):.1f}" y2="{py(p):.1f}" stroke="#1b2536"/>')
    s.append(f'<text x="{X0-8}" y="{py(p)+4:.1f}" fill="#64748b" font-size="12" text-anchor="end">{p//1000}k</text>')
# future area
s.append(f'<rect x="{x(n)-step/2:.1f}" y="{Y0}" width="{X1-x(n)+step/2:.1f}" height="{Y1-Y0}" fill="#fff" opacity="0.03"/>')
s.append(f'<text x="{(x(n)+X1)/2:.1f}" y="{Y0+18}" fill="#64748b" font-size="13" text-anchor="middle">projekcja →</text>')

# horizontal levels
levels = [
    (66800, "#22c55e", "66–67k: likwidacje shortów"),
    (64534, "#86efac", "64 534: szczyt 23.11"),
    (62149, "#86efac", "62 149: potwierdzenie wybicia w górę"),
    (60666, "#fbbf24", "60 666: Fibo 0,5 $alomon (opór)"),
    (58733, "#fca5a5", "58 733: dołek 27.11, pęknięcie = 🔴"),
    (57224, "#f87171", "57 224 / 57 250: dołek 25.11 = kluczowy poziom MCO"),
    (58199, "#fb923c", "58 199: dzisiejszy knot (29.11)"),
    (55090, "#ef4444", "55 090: dołek 21.11 (cel 55k)"),
    (54000, "#38bdf8", "◀ Twoje 1. zlecenie 54 000"),
    (53000, "#38bdf8", "◀ zlecenie 53 000"),
]
for v, col, lab in levels:
    s.append(f'<line x1="{X0}" x2="{X1}" y1="{py(v):.1f}" y2="{py(v):.1f}" stroke="{col}" stroke-width="1" stroke-dasharray="5 5" opacity="0.7"/>')
lasty = -99
for v, col, lab in sorted(levels, key=lambda z: -z[0]):
    yy = max(py(v) + 4, lasty + 17); lasty = yy
    s.append(f'<text x="{X1+12}" y="{yy:.1f}" fill="{col}" font-size="13" font-weight="600">{lab}</text>')

# strefa $alomon
s.append(f'<rect x="{X0}" y="{py(57675):.1f}" width="{X1-X0}" height="{py(57025)-py(57675):.1f}" fill="#22c55e" opacity="0.10"/>')
s.append(f'<text x="{x(n)+4:.1f}" y="{py(57025)-4:.1f}" fill="#4ade80" font-size="12">$alomon 57 025–57 675</text>')
# triangle fill + lines (both), extended to apex
ia = apex
pts = f"{x(iA):.1f},{py(lower(iA)):.1f} {x(ia):.1f},{py(lower(ia)):.1f} {x(iC):.1f},{py(upper(iC)):.1f} {x(iA):.1f},{py(upper(iA)):.1f}"
s.append(f'<polygon points="{pts}" fill="#f59e0b" opacity="0.06"/>')
s.append(f'<line x1="{x(iA):.1f}" y1="{py(lower(iA)):.1f}" x2="{x(ia):.1f}" y2="{py(lower(ia)):.1f}" stroke="#22c55e" stroke-width="2.4"/>')
s.append(f'<line x1="{x(iA):.1f}" y1="{py(upper(iA)):.1f}" x2="{x(ia):.1f}" y2="{py(upper(ia)):.1f}" stroke="#ef4444" stroke-width="2.4"/>')
for i, v in ((iA, vA), (iB, vB)):
    s.append(f'<circle cx="{x(i):.1f}" cy="{py(v):.1f}" r="5" fill="none" stroke="#22c55e" stroke-width="2"/>')
for i, v in ((iC, vC), (iD, vD)):
    s.append(f'<circle cx="{x(i):.1f}" cy="{py(v):.1f}" r="5" fill="none" stroke="#ef4444" stroke-width="2"/>')

# candles
bw = step * 0.62
for i in range(n):
    col = "#22c55e" if c[i] >= o[i] else "#ef4444"
    s.append(f'<line x1="{x(i):.1f}" x2="{x(i):.1f}" y1="{py(h[i]):.1f}" y2="{py(l[i]):.1f}" stroke="{col}" stroke-width="1.2"/>')
    tp, bt = py(max(o[i], c[i])), py(min(o[i], c[i]))
    s.append(f'<rect x="{x(i)-bw/2:.1f}" y="{tp:.1f}" width="{bw:.1f}" height="{max(bt-tp,1):.1f}" fill="{col}"/>')

# breakout arrows
ax = x(last + 3)
s.append(f'<path d="M{ax:.1f},{py(Unow+300):.1f} L{ax:.1f},{py(64300):.1f}" stroke="#22c55e" stroke-width="2" stroke-dasharray="4 3" marker-end="url(#ag)"/>')
s.append(f'<path d="M{ax:.1f},{py(Lnow-300):.1f} L{ax:.1f},{py(55400):.1f}" stroke="#ef4444" stroke-width="2" stroke-dasharray="4 3" marker-end="url(#ar)"/>')
s.append(f'<text x="{ax+10:.1f}" y="{py(63300):.1f}" fill="#86efac" font-size="13" font-weight="700">55%: zamkn. 4h nad ~{f(round(Unow,-2))}</text>')
s.append(f'<text x="{ax+10:.1f}" y="{py(56300):.1f}" fill="#fca5a5" font-size="13" font-weight="700">45%: zamkn. 4h pod ~{f(round(Lnow,-2))}</text>')

# apex marker
apx_t = datetime.datetime.fromtimestamp(t[0] + 14400 * apex, PL)
s.append(f'<circle cx="{x(ia):.1f}" cy="{py(lower(ia)):.1f}" r="4" fill="#f59e0b"/>')
s.append(f'<text x="{x(ia):.1f}" y="{py(lower(ia))-34:.1f}" fill="#fbbf24" font-size="12.5" font-weight="700" text-anchor="middle">wierzchołek ~{apx_t.strftime("%d.%m %H:00")}</text>')

# price tag
lp = c[-1]
s.append(f'<rect x="{x(last)+8:.1f}" y="{py(lp)-11:.1f}" width="66" height="22" rx="4" fill="#0ea5e9"/>')
s.append(f'<text x="{x(last)+41:.1f}" y="{py(lp)+4:.1f}" fill="#fff" font-size="12.5" font-weight="700" text-anchor="middle">{f(lp)}</text>')

# dates (PL)
for i in range(0, N, 6):
    dt = datetime.datetime.fromtimestamp(t[0] + 14400 * i, PL)
    s.append(f'<text x="{x(i):.1f}" y="{Y1+20}" fill="#64748b" font-size="12" text-anchor="middle">{dt.strftime("%d.%m")}</text>')

now = datetime.datetime.fromtimestamp(t[-1], PL)
s.append(f'<text x="{X0}" y="{Y0-22}" fill="#e2e8f0" font-size="20" font-weight="800">BTC/USDC · OKX · 4h: trójkąt symetryczny</text>')
s.append(f'<text x="{X0+450}" y="{Y0-22}" fill="#94a3b8" font-size="12">teraz {f(lp)} · dolna linia ~{f(Lnow)} · górna ~{f(Unow)} · czas PL, ostatnia świeca od {now.strftime("%d.%m %H:%M")}</text>')

defs = ('<defs><marker id="ag" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#22c55e"/></marker>'
        '<marker id="ar" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#ef4444"/></marker></defs>')
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="background:#0b1220;font-family:-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif">{defs}{"".join(s)}</svg>'
open(os.path.join(D, "trojkat.html"), "w", encoding="utf-8").write(
    f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>body{{margin:0;background:#0b1220}}</style></head><body>{svg}</body></html>')
print("lower now", round(Lnow), "upper now", round(Unow), "apex idx", round(apex, 1), apx_t)
