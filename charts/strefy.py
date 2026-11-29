import json, datetime, os, sys
D = os.path.dirname(os.path.abspath(__file__))

def fmt(v, dec=0):
    s = f"{v:,.{dec}f}".replace(",", " ")
    return s

def build(cfg):
    d = json.load(open(os.path.join(D, cfg["file"])))
    o, h, l, c = d["o"], d["h"], d["l"], d["c"]
    n = len(c); fut = 28; N = n + fut
    dates = [datetime.datetime.fromtimestamp(d["t0"] + 86400 * i, datetime.timezone.utc) for i in range(N)]
    W, H = 1500, 900
    X0, X1 = 70, 1000
    Y0, Y1 = 40, 860
    lo, hi = cfg["range"]
    def py(v): return Y1 - (v - lo) / (hi - lo) * (Y1 - Y0)
    step = (X1 - X0) / N
    def x(i): return X0 + step * (i + 0.5)
    s = []
    # grid
    for p in cfg["grid"]:
        s.append(f'<line x1="{X0}" x2="{X1}" y1="{py(p):.1f}" y2="{py(p):.1f}" stroke="#1b2536"/>')
        s.append(f'<text x="{X0-8}" y="{py(p)+4:.1f}" fill="#64748b" font-size="12" text-anchor="end">{cfg["gl"](p)}</text>')
    # future area
    s.append(f'<rect x="{x(n)-step/2:.1f}" y="{Y0}" width="{X1-x(n)+step/2:.1f}" height="{Y1-Y0}" fill="#ffffff" opacity="0.025"/>')
    s.append(f'<text x="{(x(n)+X1)/2:.1f}" y="{Y0+16}" fill="#475569" font-size="12" text-anchor="middle">projekcja →</text>')
    # zones (rectangles)
    for z in cfg["zones"]:
        a, b, col, lab = z
        s.append(f'<rect x="{X0}" y="{py(b):.1f}" width="{X1-X0}" height="{py(a)-py(b):.1f}" fill="{col}" opacity="0.16"/>')
        s.append(f'<rect x="{X0}" y="{py(b):.1f}" width="4" height="{py(a)-py(b):.1f}" fill="{col}"/>')
    # lines
    for ln in cfg["lines"]:
        v, col, dash, lab = ln
        s.append(f'<line x1="{X0}" x2="{X1}" y1="{py(v):.1f}" y2="{py(v):.1f}" stroke="{col}" stroke-width="1.5" stroke-dasharray="{dash}"/>')
    # trend lines (both)
    for tl in cfg["trend"]:
        i1, v1, slope, col, lab = tl
        xa, xb = x(i1), x(N - 1)
        s.append(f'<line x1="{xa:.1f}" y1="{py(v1):.1f}" x2="{xb:.1f}" y2="{py(v1+slope*(N-1-i1)):.1f}" stroke="{col}" stroke-width="2.2"/>')
        s.append(f'<text x="{xb-4:.1f}" y="{py(v1+slope*(N-1-i1))-7:.1f}" fill="{col}" font-size="12" font-weight="700" text-anchor="end">{lab}</text>')
    # candles
    bw = step * 0.62
    for i in range(n):
        col = "#22c55e" if c[i] >= o[i] else "#ef4444"
        s.append(f'<line x1="{x(i):.1f}" x2="{x(i):.1f}" y1="{py(h[i]):.1f}" y2="{py(l[i]):.1f}" stroke="{col}" stroke-width="1.2"/>')
        t, b = py(max(o[i], c[i])), py(min(o[i], c[i]))
        s.append(f'<rect x="{x(i)-bw/2:.1f}" y="{t:.1f}" width="{bw:.1f}" height="{max(b-t,1):.1f}" fill="{col}"/>')
    # dates
    for i in range(0, N, 14):
        s.append(f'<text x="{x(i):.1f}" y="{Y1+18}" fill="#64748b" font-size="12" text-anchor="middle">{dates[i].strftime("%d.%m")}</text>')
    # labels on right (sorted, de-overlapped)
    labels = []
    for z in cfg["zones"]:
        a, b, col, lab = z
        labels.append(((a + b) / 2, col, lab, True))
    for ln in cfg["lines"]:
        v, col, dash, lab = ln
        labels.append((v, col, lab, False))
    labels.sort(key=lambda t: -t[0])
    lasty = -99
    for v, col, lab, bold in labels:
        yy = max(py(v) + 4, lasty + 15)
        lasty = yy
        s.append(f'<line x1="{X1}" x2="{X1+12}" y1="{py(v):.1f}" y2="{yy-4:.1f}" stroke="{col}" stroke-width="1"/>')
        s.append(f'<text x="{X1+16}" y="{yy:.1f}" fill="{col}" font-size="12.5" font-weight="{700 if bold else 500}">{lab}</text>')
    # price tag
    lp = c[-1]
    s.append(f'<rect x="{x(n-1)+8:.1f}" y="{py(lp)-11:.1f}" width="66" height="22" rx="4" fill="#0ea5e9"/>')
    s.append(f'<text x="{x(n-1)+41:.1f}" y="{py(lp)+4:.1f}" fill="#fff" font-size="12.5" font-weight="700" text-anchor="middle">{cfg["gl2"](lp)}</text>')
    s.append(f'<text x="{X0}" y="{Y0-14}" fill="#e2e8f0" font-size="18" font-weight="800">{cfg["title"]}</text>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H+20}" width="{W}" height="{H+20}" style="background:#0b1220;font-family:-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif">{"".join(s)}</svg>'
    return svg

BTC = dict(
    file="data.json", title="BTC/USDC · OKX · 1D: strefy poniżej 55 000",
    range=(28000, 90000), grid=range(30000, 90001, 5000),
    gl=lambda p: f"{p//1000}k", gl2=lambda v: fmt(v),
    zones=[
        (53500, 54230, "#22c55e", "🟢 S1 53 500–54 230: Fibo 0,65 + realized price + fala C"),
        (49000, 50000, "#facc15", "🟡 S2 49 000–50 000: Fibo ext 1,272 + krach 08.2024"),
        (47000, 47900, "#f97316", "🟠 S3 ~47 450: CVDD (historyczne dno cyklu)"),
        (39170, 39460, "#a855f7", "🟣 S4 39 170–39 460: Fibo 0,786 + ext 1,618"),
    ],
    lines=[
        (57773, "#94a3b8", "6 4", "57 773 dołek bessy / Fibo 0,618"),
        (55090, "#e2e8f0", "2 3", "55 090 dołek 21.11"),
        (54000, "#22c55e", "1 0", "◀ zlecenie 54 000"),
        (52000, "#38bdf8", "4 4", "52 000 cel USDT.D (EQH)"),
        (50000, "#facc15", "1 0", "◀ zlecenie 50 000"),
        (45100, "#fb923c", "4 4", "45 100 fala C = 0,618×A"),
        (40621, "#ef4444", "1 0", "⚠ 40 621 TWOJA LIKWIDACJA"),
        (35000, "#ef4444", "6 4", "35 000 cel likwidacji (po depozycie)"),
        (38000, "#64748b", "2 4", "38 000 / 36 000 / 32 000 scen. Wick"),
    ],
    trend=[
        (27, 84851.4, -266.06, "#f59e0b", "górna linia kanału"),
        (27, 63338.0, -266.06, "#f59e0b", "dolna linia kanału"),
    ],
)
ETH = dict(
    file="eth.json", title="ETH/USDC · OKX · 1D: strefy poniżej 1 536",
    range=(800, 2900), grid=range(900, 2901, 200),
    gl=lambda p: fmt(p), gl2=lambda v: fmt(v),
    zones=[
        (1710, 1751, "#94a3b8", "1 710–1 751: Fibo 0,786 cyklu (pęknięte wsparcie)"),
        (1490, 1520, "#22c55e", "🟢 S1 1 490–1 520: wsparcie z dołków"),
        (1345, 1390, "#facc15", "🟡 S2 1 345–1 390: dołek 04.2025 + Fibo 0,886"),
        (970, 1030, "#f97316", "🟠 S3 ~1 000: okrągła liczba"),
        (860, 900, "#a855f7", "🟣 S4 ~880: dołek 2022 (Fibo 1,0)"),
    ],
    lines=[
        (1535.55, "#e2e8f0", "2 3", "1 536 dołek 21.11"),
        (1450, "#22c55e", "1 0", "◀ zlecenie 1 450"),
        (1390, "#facc15", "1 0", "◀ zlecenie 1 390"),
        (1177, "#ef4444", "1 0", "⚠ 1 177 TWOJA LIKWIDACJA"),
        (950, "#ef4444", "6 4", "950 cel likwidacji (po depozycie)"),
    ],
    trend=[
        (27, 2524.98, -5.479, "#f59e0b", "górna linia kanału"),
        (27, 1535.55 + 31 * 5.479, -5.479, "#f59e0b", "dolna linia kanału"),
        (0, 1575 - 59 * 13 / 30, 13 / 30, "#38bdf8", "linia 5-letnia ~1 575 (rośnie)"),
    ],
)
for name, cfg in (("btc", BTC), ("eth", ETH)):
    svg = build(cfg)
    open(os.path.join(D, f"strefy_{name}.html"), "w", encoding="utf-8").write(
        f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>body{{margin:0;background:#0b1220}}</style></head><body>{svg}</body></html>')
print("ok")
