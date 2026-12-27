"""Build the two static hero assets. The moving scan follows a trefoil knot."""
from math import cos, sin, tau
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parents[1] / "assets"


def strand(phase):
    points = []
    for i in range(181):
        t = tau * i / 180
        r = 100 + 38 * cos(3*t) + 24 * cos(phase + 5*t)
        z = 47 * sin(3*t) + 26 * sin(phase + 5*t)
        x = r * cos(2*t)
        y = r * sin(2*t) * .81 + z * .56
        points.append(f"{x:.1f},{y:.1f}")
    return "M" + " ".join(points) + "Z"


def render(mobile):
    width, height = (560, 370) if mobile else (1040, 332)
    random = Random(24)
    stars = "".join(
        f'<circle cx="{random.randrange(width)}" cy="{random.randrange(height)}" '
        f'r="{random.choice([.6, .8, 1.3])}" opacity=".{random.randint(2, 8)}"/>'
        for _ in range(width // 6)
    )
    lines = "".join(f'<path d="{strand(i*tau/32)}"/>' for i in range(32))
    orbit = "translate(470 96) scale(.67)" if mobile else "translate(808 166)"
    title = ('<text y="86">Nguyễn</text><text y="164">Thái Dương</text>'
             if mobile else '<text y="119">Nguyễn Thái Dương</text>')
    size = 66 if mobile else 62
    x, y = (32, 63) if mobile else (54, 55)
    label = 208 if mobile else 170
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img">
<title>Nguyễn Thái Dương · AI engineering, software and automation</title>
<defs>
  <radialGradient id="sky" cx="80%" cy="48%" r="77%">
    <stop stop-color="#222059"/><stop offset=".48" stop-color="#0d1a37"/><stop offset="1" stop-color="#070c1c"/>
  </radialGradient>
  <linearGradient id="ion" x2=".88" y2=".4">
    <stop stop-color="#48ffd9"/><stop offset=".4" stop-color="#45cfff"/><stop offset=".7" stop-color="#8d83ff"/><stop offset="1" stop-color="#e889ff"/>
  </linearGradient>
  <pattern id="grid" width="38" height="38" patternUnits="userSpaceOnUse">
    <path d="M38 0H0V38" fill="none" stroke="#93bfff" stroke-opacity=".1"/>
  </pattern>
  <filter id="halo" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
  <clipPath id="typing"><rect class="type" y="-28" width="370" height="42"/></clipPath>
  <g id="knot" fill="none" stroke="url(#ion)" stroke-width=".85">{lines}</g>
</defs>
<style>
text {{font-family:Consolas,'Liberation Mono',monospace}}
.name text {{font-family:'Segoe UI',Arial,sans-serif;font-size:{size}px;font-weight:700;letter-spacing:-2px}}
@media (prefers-reduced-motion:no-preference) {{
 .type {{animation:write 12s steps(25) infinite}}
 .cursor {{animation:move 12s steps(25) infinite}}
 .spark {{animation:scan 12s linear infinite}}
 @keyframes write {{0%,70%,100%{{width:370px}} 78%,80%{{width:0px}}}}
 @keyframes move {{0%,70%,100%{{transform:translateX(370px)}} 78%,80%{{transform:translateX(0)}}}}
 @keyframes scan {{to{{stroke-dashoffset:-1000}}}}
}}
</style>
<rect width="100%" height="100%" rx="22" fill="url(#sky)"/>
<rect width="100%" height="100%" rx="22" fill="url(#grid)"/>
<g fill="#91bdff">{stars}</g>
<g transform="{orbit}">
  <g stroke="#9ebcff" fill="none" opacity=".34">
    <circle r="155" stroke-dasharray="1 6"/>
    <ellipse rx="209" ry="94" transform="rotate(-28)" stroke-width=".8"/>
    <path d="M-202 0h30m344 0h30M0 -164v13m0 302v13"/>
  </g>
  <circle cx="171" cy="-108" r="4" fill="#f3bdff"/>
  <circle cx="-171" cy="108" r="4" fill="#69fffc"/>
  <use href="#knot" filter="url(#halo)" opacity=".68"/>
  <use href="#knot" opacity=".82"/>
  <path d="{strand(.1)}" class="spark" pathLength="1000" stroke-dasharray="45 305 16 634" stroke="#ebffff" stroke-width="2.3" fill="none"/>
</g>
<g transform="translate({x} {y})">
  <path d="M0 0l10 -10M10 0l10 -10M20 0l10 -10" stroke="#68f7eb" stroke-width="4"/>
  <text x="47" y="3" font-size="{20 if mobile else 18}" letter-spacing="3" fill="#83f7ef">@dnt-indiadev</text>
  <g class="name" fill="#f6f9ff">{title}</g>
  <text y="{label}" fill="#bfcbeb" font-size="{23 if mobile else 22}">AI Engineering · Software · Automation</text>
  <g transform="translate(0 {label+52})" font-size="24">
    <text fill="#b3a0ff">&gt;</text>
    <g transform="translate(27 0)">
      <text clip-path="url(#typing)" fill="#75eafa" textLength="370" lengthAdjust="spacingAndGlyphs">Exploring computer vision</text>
      <g class="cursor" transform="translate(370 0)"><rect x="4" y="-21" width="3" height="26" fill="#75eafa"/></g>
    </g>
  </g>
</g>
</svg>
"""


if __name__ == "__main__":
    for small in (False, True):
        path = ROOT / ("hero-mobile.svg" if small else "hero.svg")
        path.write_text(render(small), encoding="utf8")
