# Bakes Santa's flight (effects/santa.svg) into a splash SVG: python3 tools/add-santa-to-splash.py <splash.svg> <santa.svg> <out.svg>
import math, re, sys
src, santa_path, out = sys.argv[1:4]
W, H = 1170, 2532
cx, cy, r = 585, 1040, 440          # a circle round the phone
size = 420                           # Santa's width in SVG units
DELAY, DUR = 400, 7000
STEPS, BOB_WAVES, BOB = 180, 5, H * 0.012
MAX_TILT = 35

def cubic(a, b, c, d, t):
    u = 1 - t
    return tuple(u*u*u*a[i] + 3*u*u*t*b[i] + 3*u*t*t*c[i] + t*t*t*d[i] for i in (0, 1))

s = size
bottom = (cx, cy + r)
pts = []
n = 120
inStart = (-s, cy + r - H * 0.14)
for i in range(n): pts.append(cubic(inStart, (cx - r*1.6, cy + r + H*0.06), (cx - r, cy + r), bottom, i/n))
for i in range(n*2):
    th = math.pi/2 - (i/(n*2)) * math.pi * 2
    pts.append((cx + r*math.cos(th), cy + r*math.sin(th)))
outEnd = (W + s, cy - r - H*0.1)
for i in range(n+1): pts.append(cubic(bottom, (cx + r, cy + r), (W, cy - r*0.2), outEnd, i/n))

cum = [0]
for i in range(1, len(pts)): cum.append(cum[-1] + math.dist(pts[i], pts[i-1]))
total = cum[-1]
frames = []
j = 0
for k in range(STEPS + 1):
    want = total * k / STEPS
    while j < len(pts) - 2 and cum[j+1] < want: j += 1
    seg = (cum[j+1] - cum[j]) or 1
    t = min(1, max(0, (want - cum[j]) / seg))
    (ax, ay), (bx, by) = pts[j], pts[j+1]
    dx, dy = bx - ax, by - ay
    heading = math.degrees(math.atan2(dy, dx))
    facing = -1 if dx < 0 else 1
    ang = heading if facing == 1 else ((heading - 180 + 180) % 360) - 180
    ang = max(-MAX_TILT, min(MAX_TILT, ang))
    bob = math.sin(k / STEPS * math.pi * 2 * BOB_WAVES) * BOB
    x, y = ax + dx*t, ay + dy*t + bob
    frames.append(f"  {k/STEPS*100:.2f}% {{ transform: translate({x:.1f}px, {y:.1f}px) rotate({ang:.1f}deg) scale({facing}, 1); }}")

# Santa drawing: ids prefixed, centred on 0,0 at `size` wide.
sv = open(santa_path).read()
body = sv[sv.index('>', sv.index('<svg')) + 1: sv.rindex('</svg>')]
body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
for i in ('sl', 'dr', 'gl'):
    body = body.replace(f'id="{i}"', f'id="santa-{i}"').replace(f'url(#{i})', f'url(#santa-{i})')
k_ = size / 520
santa = (f'<!-- Christmas: Santa\'s sleigh glides in from the left, once round the phone, out to the right -->\n'
         f'<g class="santa"><g transform="scale({k_:.4f}) translate(-260 -146)">{body.strip()}</g></g>\n')
css = ("\n  /* Christmas: Santa's flight (generated: a circle round the phone, an even glide with a gentle float;\n"
       "     mirrored going left, tilted with the path) */\n"
       f"  .santa {{ animation: santa-fly {DUR}ms {DELAY}ms linear both; }}\n"
       "  @keyframes santa-fly {\n" + "\n".join(frames) + "\n  }\n"
       "  @media (prefers-reduced-motion: reduce) { .santa { display: none; } }\n")
sp = open(src).read()
sp = sp.replace('</style>', css + '</style>', 1)
sp = sp[:sp.rindex('</svg>')] + santa + '</svg>\n'
sp = sp.replace('DigiLekha launch splash "kaagaz-v7"', 'DigiLekha launch splash "kaagaz-v8" (Christmas: kaagaz-v7 + Santa\'s sleigh flying round the phone, 0.4–7.4 s)', 1)
open(out, 'w').write(sp)
print(len(sp))
