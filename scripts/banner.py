"""Build self-contained desktop and mobile SVG banners."""
from math import cos, sin, tau
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parents[1] / "assets"
HANDLE = "dnt-indiadev"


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


def foliage(mobile, width, height):
    """Distribute the starting phases, keeping a still pose for reduced motion."""
    rng = Random(62)
    count = 10 if mobile else 16
    lanes = list(range(count))
    rng.shuffle(lanes)
    leaves = []
    for i, lane in enumerate(lanes):
        x = round(width * (lane + .5) / count)
        phase = (i + .5) / count
        duration = rng.randint(18, 31)
        scale = rng.uniform(.67, 1.24)
        angle = rng.randrange(-65, 66)
        leaves.append(
            f'<g transform="translate({x} 0)" opacity="{rng.uniform(.48, .86):.2f}">'
            f'<g class="leaf" transform="translate(0 {round(phase*height)})" '
            f'style="--time:{duration}s;--start:{-duration*phase:.2f}s;'
            f'--wind:{rng.uniform(4, 7):.2f}s;--drift:{rng.randint(9, 24)}px">'
            f'<g class="sway"><use href="#blade" transform="rotate({angle}) scale({scale:.2f})"/>'
            '</g></g></g>'
        )
    return "\n".join(leaves)


def fireflies(mobile):
    # Each anchor reserves space for the entire label and the flight envelope.
    # Coordinates are x, y, horizontal and vertical travel, label left offset.
    tracks = ([(326, 92, 18, 13, -15), (490, 205, 22, 14, -65), (498, 333, 5, 13, -49)]
              if mobile else
              [(506, 88, 43, 21, -15), (948, 247, 38, 29, -88), (555, 286, 36, 18, -15)])
    free = ([(22, 104), (197, 22), (443, 116), (302, 225), (77, 352)]
            if mobile else [(23, 175), (199, 309), (378, 41), (558, 184), (690, 72),
                            (757, 268), (861, 110), (996, 126), (895, 306)])
    tag_width = 98 if mobile else 104
    groups = []
    for i, (x, y, dx, dy, left) in enumerate(tracks + [(x, y, 12, 10, 0) for x, y in free]):
        box = ""
        if i < len(tracks):
            score = ("0.97", "0.94", "0.91")[i]
            box = f"""<g class="detection" fill="#ffe263">
  <rect x="-15" y="-15" width="30" height="30" fill="none" stroke="#ffe263" stroke-width="1.6"/>
  <rect x="{left}" y="-35" width="{tag_width}" height="20" rx="2"/>
  <text x="{left+5}" y="-21" font-size="13" font-weight="bold" fill="#10152c" textLength="{tag_width-10}" lengthAdjust="spacingAndGlyphs">firefly {score}</text>
</g>"""
        scale = 1 if box else .55 + .1*(i % 4)
        groups.append(f"""<g transform="translate({x} {y})">
  <g class="flight" style="--dx:{dx}px;--dy:{dy}px;--period:{10+i%5*1.7:.1f}s;--phase:{-i*2.7:.1f}s;--beat:{2.7+i*.23:.2f}s">
    <g transform="scale({scale})"><use class="pulse" href="#glow"/><circle r="1.7" fill="#fffbd0"/></g>
{box}
  </g>
</g>""")
    return "\n".join(groups)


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
    title = (f'<text y="119" textLength="{308 if mobile else 350}" '
             f'lengthAdjust="spacingAndGlyphs">{HANDLE}</text>')
    size = 56 if mobile else 62
    x, y = (32, 63) if mobile else (54, 55)
    label = 208 if mobile else 170
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img">
<title>{HANDLE} · AI engineering, software and automation</title>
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
  <clipPath id="edges"><rect width="100%" height="100%" rx="22"/></clipPath>
  <linearGradient id="green" x2=".7" y2="1">
    <stop stop-color="#d7ff8c"/><stop offset=".5" stop-color="#67e6a0"/><stop offset="1" stop-color="#148e85"/>
  </linearGradient>
  <g id="blade">
    <path d="M-8 6Q-10 -5 9 -8Q10 7 -8 6" fill="url(#green)"/>
    <path d="M-10 8Q-1 2 8 -7M-4 3L-3 -2M0 0L5 0" fill="none" stroke="#164f50" stroke-width=".9"/>
  </g>
  <filter id="soft"><feGaussianBlur stdDeviation="5"/></filter>
  <mask id="clear-type" maskUnits="userSpaceOnUse" x="0" y="0" width="{width}" height="{height}">
    <rect width="100%" height="100%" fill="white"/>
    <g fill="black" filter="url(#soft)" transform="translate({x} {y})">
      <rect x="-12" y="-28" width="272" height="46"/>
      <rect x="-12" y="55" width="380" height="92"/>
      <rect x="-12" y="{label-32}" width="518" height="49"/>
      <rect x="-12" y="{label+20}" width="428" height="49"/>
    </g>
  </mask>
  <radialGradient id="light">
    <stop stop-color="#fffbd4"/><stop offset=".16" stop-color="#ffe867"/>
    <stop offset=".4" stop-color="#ffcf32" stop-opacity=".46"/><stop offset="1" stop-color="#ffb923" stop-opacity="0"/>
  </radialGradient>
  <circle id="glow" r="17" fill="url(#light)"/>
  <linearGradient id="trail">
    <stop stop-color="#988aff" stop-opacity="0"/><stop offset=".8" stop-color="#6ee2ff"/><stop offset="1" stop-color="#ffffff"/>
  </linearGradient>
  <g id="streak"><path d="M0 -1.3L-117 0L0 1.3Z" fill="url(#trail)"/>
    <circle r="1.7" fill="white"/></g>
  <g id="knot" fill="none" stroke="url(#ion)" stroke-width=".85">{lines}</g>
</defs>
<style>
text {{font-family:Consolas,'Liberation Mono',monospace}}
.name text {{font-family:'Segoe UI',Arial,sans-serif;font-size:{size}px;font-weight:700;letter-spacing:-2px}}
.meteor {{opacity:0}}
@media (prefers-reduced-motion:no-preference) {{
 .leaf {{animation:fall var(--time) linear var(--start) infinite}}
 .sway {{animation:rock var(--wind) ease-in-out var(--start) infinite alternate}}
 .flight {{animation:hover var(--period) ease-in-out var(--phase) infinite}}
 .pulse {{animation:shine var(--beat) ease-in-out var(--phase) infinite}}
 .meteor {{animation:shower 9s linear infinite}}
 .second {{animation-delay:.52s}}
 @keyframes fall {{from{{transform:translateY(-30px)}} to{{transform:translateY({height+30}px)}}}}
 @keyframes rock {{
   from{{transform:translateX(calc(-1 * var(--drift))) rotate(-32deg)}}
   to{{transform:translateX(var(--drift)) rotate(32deg)}}
 }}
 @keyframes hover {{
   0%,100%{{transform:translate(calc(-1 * var(--dx)),0)}}
   27%{{transform:translate(0,calc(-1 * var(--dy)))}}
   53%{{transform:translate(var(--dx),0)}}
   76%{{transform:translate(0,var(--dy))}}
 }}
 @keyframes shine {{0%,100%{{opacity:.36}} 42%{{opacity:1}} 72%{{opacity:.58}}}}
 @keyframes shower {{
   0%,4%{{opacity:0;transform:translateX(0)}}
   6%{{opacity:.94}} 12%{{opacity:.72}}
   15%,100%{{opacity:0;transform:translateX(247px)}}
 }}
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
<g clip-path="url(#edges)">
  <g mask="url(#clear-type)">
    {foliage(mobile, width, height)}
    <g transform="translate({340 if mobile else 635} 2) rotate(169)"><use class="meteor" href="#streak"/></g>
    <g transform="translate({253 if mobile else 520} 5) rotate(170) scale(.65)"><use class="meteor second" href="#streak"/></g>
  </g>
</g>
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
{fireflies(mobile)}
<g id="copy" transform="translate({x} {y})">
  <path d="M0 0l10 -10M10 0l10 -10M20 0l10 -10" stroke="#68f7eb" stroke-width="4"/>
  <text x="47" y="3" font-size="{20 if mobile else 18}" letter-spacing="3" fill="#83f7ef">@{HANDLE}</text>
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
        path.write_text(render(small), encoding="utf8", newline="\n")
