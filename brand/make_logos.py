"""Draw four Gorse Hill Lab logo options as square SVGs (full bleed; GitHub rounds the corners itself)."""
import math, sys
from pathlib import Path

OUT = Path(sys.argv[1])
CREAM, SKY = "#F4EFDF", "#F4EFDF"
DARK, MID, LIGHT, FORE = "#22392A", "#4E7340", "#86A65E", "#3B5C35"
GOLD, DEEP = "#F5B700", "#D98A04"

def hill_y(x):  # front hill: peak near x=60
    return 50 + 0.0075 * (x - 60) ** 2

def hill_path(f, x0=0, x1=100, bottom=100, step=2):
    pts = " ".join(f"L{x:.1f} {f(x):.1f}" for x in range(x0, x1 + 1, step))
    return f"M{x0} {bottom} {pts} L{x1} {bottom} Z"

def bush(cx, cy, rx, ry, seed):
    # a gorse bush in bloom: three overlapping gold puffs (base hidden by the hill drawn after it), dark-green flecks
    s = [f'<ellipse cx="{cx-rx*0.45:.1f}" cy="{cy+ry*0.15:.1f}" rx="{rx*0.6:.1f}" ry="{ry*0.75:.1f}" fill="{GOLD}"/>',
         f'<ellipse cx="{cx+rx*0.45:.1f}" cy="{cy+ry*0.2:.1f}" rx="{rx*0.6:.1f}" ry="{ry*0.7:.1f}" fill="{GOLD}"/>',
         f'<ellipse cx="{cx:.1f}" cy="{cy-ry*0.15:.1f}" rx="{rx*0.62:.1f}" ry="{ry*0.85:.1f}" fill="{GOLD}"/>']
    for i in range(7):
        x = cx + rx * (((i * 0.618 + seed) % 1) * 1.5 - 0.75)
        y = cy - ry * (((i * 0.382 + seed * 1.3) % 1) * 0.75)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rx*0.07:.1f}" fill="{FORE}"/>')
    return "".join(s)

def svg(body, bg):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="512" height="512">'
            f'<rect width="100" height="100" fill="{bg}"/>{body}</svg>')

# A: hill and gorse, flat
back = hill_path(lambda x: 58 - 0.16 * x)
front = hill_path(hill_y)
a = (f'<path d="{back}" fill="{LIGHT}"/>'
     + bush(60, hill_y(60) + 2, 17, 12, 0.1) + bush(24, hill_y(24) + 2, 11, 8, 0.6) + bush(87, hill_y(87) + 2, 10, 7, 0.3)
     + f'<path d="{front}" fill="{MID}"/><path d="{hill_path(lambda x: 84 + 0.0009*(x-20)**2)}" fill="{FORE}"/>')
# B: the same scene as 16 x 16 pixels (kin to the Midstory icon's pixel grove)
N = 24
def b_color(px, py):
    x, y = (px + 0.5) * 100 / N, (py + 0.5) * 100 / N
    for cx, rx, ry in ((60, 16, 12), (24, 11, 8.5), (87, 10, 7.5)):
        cy = hill_y(cx) + 2
        if y <= hill_y(x) + 1 and ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
            return FORE if (px * 5 + py * 3) % 7 == 0 else GOLD
    if y >= 84 + 0.0009 * (x - 20) ** 2: return FORE
    if y >= hill_y(x): return MID
    if y >= 58 - 0.16 * x: return LIGHT
    return SKY
u = 100 / N
b = "".join(f'<rect x="{px*u:.3f}" y="{py*u:.3f}" width="{u+0.05:.3f}" height="{u+0.05:.3f}" fill="{b_color(px,py)}"/>'
            for py in range(N) for px in range(N) if b_color(px, py) != SKY)
# C: a gorse sprig on a dark ground, rising from a low hill
stem = "M50 88 C 48 70, 54 52, 50 34 C 48 26, 50 20, 53 14"
c = [f'<path d="{hill_path(lambda x: 80 + 0.004*(x-50)**2)}" fill="{FORE}"/>',
     f'<path d="{stem}" fill="none" stroke="{LIGHT}" stroke-width="4" stroke-linecap="round"/>']
for (x, y, side) in ((50, 30, -1), (52, 18, 1)) + tuple((50, yy, sd) for yy, sd in ((78, 1), (70, -1), (64, 1), (56, -1), (44, 1), (38, -1))):
    c.append(f'<path d="M{x + side*1.5} {y} l{side*8} -5" stroke="{LIGHT}" stroke-width="1.6" stroke-linecap="round"/>')
for (x, y, r, side) in ((50, 72, 7, -1), (51, 61, 6.6, 1), (50, 50, 6.2, -1), (50, 40, 5.6, 1), (52, 29, 4.8, 1), (53, 19, 4.2, -1)):
    fx = x + side * (r + 2)
    rot = side * 22
    c.append(f'<g transform="translate({fx:.1f} {y:.1f}) rotate({rot})">'
             f'<ellipse cx="0" cy="{-r*0.25:.1f}" rx="{r*0.85:.1f}" ry="{r:.1f}" fill="{GOLD}"/>'
             f'<ellipse cx="0" cy="{r*0.75:.1f}" rx="{r*0.62:.1f}" ry="{r*0.45:.1f}" fill="{DEEP}"/>'
             f'<path d="M{-r*0.2:.1f} {r*0.9:.1f} L0 {r*1.5:.1f} L{r*0.2:.1f} {r*0.9:.1f} Z" fill="{LIGHT}"/></g>')
c = "".join(c)
# D: a lab flask holding a gorse hill
flask = "M41 12 H59 V36 L80 78 Q83 86 75 86 H25 Q17 86 20 78 L41 36 Z"
inner = "M45 16 H55 V37.5 L75.5 77.5 Q77 82 72.5 82 H27.5 Q23 82 24.5 77.5 L45 37.5 Z"
d = (f'<defs><clipPath id="in"><path d="{inner}"/></clipPath></defs>'
     f'<path d="{flask}" fill="{CREAM}"/><rect x="37" y="10" width="26" height="5" rx="2.5" fill="{CREAM}"/>'
     f'<path d="{inner}" fill="{DARK}"/><g clip-path="url(#in)">'
     f'<path d="{hill_path(lambda x: 66 - 0.12*x)}" fill="{LIGHT}"/>'
     + bush(56, 62 + 2, 11, 8, 0.2) + bush(35, 62 + 0.006 * 23 ** 2 + 2, 7.5, 5.5, 0.7)
     + f'<path d="{hill_path(lambda x: 62 + 0.006*(x-58)**2)}" fill="{MID}"/></g>'
     f'<circle cx="49" cy="28" r="2.2" fill="{GOLD}"/><circle cx="52" cy="22" r="1.5" fill="{GOLD}"/>')

for name, body, bg, crisp in (("A-hill", a, SKY, False), ("B-pixel", b, SKY, True), ("C-sprig", c, DARK, False), ("D-flask", d, DARK, False)):
    (OUT / f"{name}.svg").write_text(svg(body, bg).replace("<svg ", "<svg shape-rendering=\"crispEdges\" ", 1) if crisp else svg(body, bg))
print("ok")
