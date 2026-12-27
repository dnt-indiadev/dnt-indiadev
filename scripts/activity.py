"""Render GitHub calendar data into small, standalone SVGs, with no runtime libraries."""
from datetime import date, timedelta
import json
from pathlib import Path
import sys
from xml.etree import ElementTree

OUTPUT = Path(__file__).resolve().parents[1] / "public"
DAYS = 52 * 7


def calendar(payload):
    if payload.get("errors"):
        raise ValueError("GraphQL returned errors")
    data = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [day for w in data["weeks"] for day in w["contributionDays"]][-DAYS:]
    dates = [date.fromisoformat(d["date"]) for d in days]
    counts = [d["contributionCount"] for d in days]
    if len(days) != DAYS or any(b-a != timedelta(days=1) for a, b in zip(dates, dates[1:])):
        raise ValueError("Expected 52 complete, consecutive seven-day periods")
    if not all(type(n) is int and n >= 0 for n in counts):
        raise ValueError("Invalid contribution data")
    return dates, counts


def streaks(counts):
    current = best = 0
    for count in counts:
        current = current + 1 if count else 0
        best = max(current, best)
    return current, best


def svg(title, width, height, content, css=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img">
<title>{title}</title>
<style>
text{{font-family:'Segoe UI',Arial,sans-serif;fill:#ebf2ff;font-size:18px}}
.label{{fill:#bdcce7}} .value{{font-size:40px;font-weight:700}}
.bg{{fill:#0b1328}} .grid{{stroke:#293957}} .accent{{fill:#6deaea}} .second{{fill:#c5a7ff}}
@media(prefers-color-scheme:light){{
 .bg{{fill:#f0f5ff}} .grid{{stroke:#c8d6ee}} text{{fill:#14203c}}
 .label{{fill:#394d6f}} .accent{{fill:#00697e}} .second{{fill:#6930b4}}
}}
{css}
</style>
<defs>
 <linearGradient id="line"><stop stop-color="#0fc7cc"/><stop offset="1" stop-color="#9760ff"/></linearGradient>
 <linearGradient id="area" x2="0" y2="1"><stop stop-color="#678aff" stop-opacity=".48"/><stop offset="1" stop-color="#678aff" stop-opacity=".02"/></linearGradient>
</defs>
<rect class="bg" width="100%" height="100%" rx="18"/>
{content}
</svg>
"""


def dashboard(dates, counts, small=False):
    current, best = streaks(counts)
    metrics = [("Contributions", sum(counts)), ("Active days", sum(n > 0 for n in counts)),
               ("Streak · days", current), ("Best · days", best)]
    width, columns, top = (480, 2, 250) if small else (960, 4, 148)
    lines = []
    for i, (label, value) in enumerate(metrics):
        x = 28 + i % columns * 230
        y = 55 + i // columns * 100
        tone = "accent" if i < 2 else "second"
        lines.append(f'<text x="{x}" y="{y}" class="value {tone}">{value:,}</text>'
                     f'<text x="{x}" y="{y+29}" class="label">{label}</text>')
    totals = [sum(counts[i:i+7]) for i in range(0, DAYS, 7)]
    peak = max(1, max(totals))
    bottom = top + 128
    lines.append(f'<text x="28" y="{top}">Weekly contributions</text>')
    lines.append(f'<text x="{width-28}" y="{top}" text-anchor="end" class="label">Peak {max(totals)}</text>')
    for y in (bottom-96, bottom-48, bottom):
        lines.append(f'<path class="grid" d="M28 {y}H{width-28}"/>')
    points = " ".join(f"{28+i*(width-56)/51:.1f},{bottom-n*96/peak:.1f}" for i, n in enumerate(totals))
    lines.append(f'<path d="M{points}V{bottom}H28Z" fill="url(#area)"/>')
    lines.append(f'<polyline points="{points}" fill="none" stroke="url(#line)" stroke-width="4" stroke-linejoin="round"/>')
    for x, anchor, day in [(28, "start", dates[0]), (width-28, "end", dates[-1])]:
        lines.append(f'<text x="{x}" y="{bottom+34}" text-anchor="{anchor}" class="label">{day:%d %b %Y}</text>')
    title = ", ".join(f"{label} {n}" for label, n in metrics)
    return svg(title, width, bottom+56, "\n".join(lines))


def track(maze, columns=52):
    # Serpentine routes visit each calendar cell exactly once.
    rows = DAYS // columns
    outer, inner = (rows, columns) if maze else (columns, rows)
    for i in range(outer):
        for j in range(inner):
            k = inner-1-j if i % 2 else j
            yield (k, i) if maze else (i, k)


def arcade(counts, maze=False, columns=52):
    rows = DAYS // columns
    route = list(track(maze, columns))
    centers = [(x*20+22, y*20+22) for x, y in route]
    path = "M" + " ".join(f"{x},{y}" for x, y in centers)
    # A short pause at the end of the route gives the board time to reset.
    css = f""".runner{{offset-path:path('{path}');offset-rotate:0deg}}
@media(prefers-reduced-motion:no-preference){{
.runner{{animation:run 36s linear infinite}}
@keyframes run{{0%{{offset-distance:0%}}96%,100%{{offset-distance:100%}}}}
"""
    body = []
    delay = "0s" if maze else "-3s"
    if maze:
        for row in range(rows-1):
            start = 12 if row % 2 == 0 else 34
            body.append(f'<path d="M{start} {row*20+32}h{columns*20-22}" stroke="#7867e5" '
                        'stroke-width="3" stroke-linecap="round" stroke-dasharray="93 10 44 10"/>')
    for i, ((col, row), (x, y)) in enumerate(zip(route, centers)):
        count = counts[col*rows+row]
        shade = min(4, count.bit_length())
        color = ["#38496c", "#6554c7", "#8f6bff", "#169fc8", "#22d6cc"][shade]
        if count:
            pct = max(.1, 96*i/(DAYS-1))
            css += (f".c{i}{{animation:eat{i} 36s linear {delay} infinite}}"
                    f"@keyframes eat{i}{{{pct-.1:.2f}%{{opacity:1}}{pct:.2f}%,99%{{opacity:.12}}}}\n")
        if maze:
            body.append(f'<circle class="c{i}" cx="{x}" cy="{y}" r="{3+shade if count else 1.6}" fill="{color}"/>')
        else:
            body.append(f'<rect class="c{i}" x="{x-8}" y="{y-8}" width="16" height="16" rx="4" fill="{color}"/>')
    css += "}"
    if maze:
        # Original six-sided collector drone with a glowing lens.
        actor = """<g class="runner"><path d="M-11 0l6 -9h10l6 9-6 9H-5Z" fill="#ffbe55" stroke="#5f3b21"/>
<rect x="-7" y="-4" width="14" height="8" rx="4" fill="#071633"/><circle r="2.6" fill="#80fffb"/></g>"""
        title = "Signal maze · a drone collecting daily contributions"
    else:
        actor = ""
        for n in range(8, -1, -1):
            actor += (f'<circle class="runner" style="animation-delay:{n*.095-3:.3f}s;'
                      f'offset-distance:{(32-n)*96/(DAYS-1):.3f}%" r="{9-n*.55}" '
                      f'fill="{"#49ffee" if n == 0 else "#199bca"}" stroke="#0a3556"/>')
        actor += """<g class="runner" style="animation-delay:-3s;offset-distance:8.463%">
<circle cx="-3" r="1.8" fill="#071633"/><circle cx="3" r="1.8" fill="#071633"/></g>"""
        title = "Contribution snake · one cell per day"
    return svg(title, columns*20+24, rows*20+24, "".join(body)+actor, css)


def build(payload):
    dates, counts = calendar(payload)
    images = {"stats": dashboard(dates, counts), "stats-mobile": dashboard(dates, counts, True),
              "snake": arcade(counts), "maze": arcade(counts, True),
              "snake-mobile": arcade(counts, columns=26), "maze-mobile": arcade(counts, True, 26)}
    OUTPUT.mkdir(exist_ok=True)
    for name, xml in images.items():
        ElementTree.fromstring(xml)
        (OUTPUT / f"{name}.svg").write_text(xml, encoding="utf8")
    print(f"Rendered {len(images)} SVGs through {dates[-1]} ({sum(counts)} contributions)")


if __name__ == "__main__":
    build(json.load(sys.stdin))
