# Makes the New Year splash from kaagaz-v7: python3 tools/new-year-splash.py splash/kaagaz.svg splash/kaagaz-newyear.svg
# Top: a gold year, digits popping in. Background: fireworks (rockets with trails bursting into sparks, in waves,
# behind the book and phone). Below the loading line: a greeting. CSS animations only (shown through <img>).
import math, sys

YEAR = "2027"
GREETING = "Happy New Year!"
GREETING_2 = "नव वर्ष की हार्दिक शुभकामनाएँ"

src, out = sys.argv[1:3]
s = open(src).read()
def rep(a, b):
    global s
    assert a in s, a[:60]
    s = s.replace(a, b, 1)

# Each shot: (burst x, burst y, size, colour index, delay ms, cycle ms)
COLOURS = ["#F5C542", "#FF6B8B", "#2BD4C0", "#6FA8FF", "#FFF4D1", "#C78BFF"]
SHOTS = [(230, 760, 1.4, 0, 0, 2600), (920, 640, 1.6, 1, 350, 2900), (585, 560, 1.2, 2, 800, 2700),
         (180, 1250, 1.15, 3, 1150, 3100), (1000, 1150, 1.35, 4, 1500, 2800), (160, 330, 1.0, 5, 1700, 3000),
         (1010, 300, 1.1, 1, 2000, 2900), (420, 980, 1.05, 5, 2300, 3000), (760, 900, 1.45, 0, 2600, 2600),
         (1050, 820, 1.0, 2, 3000, 3200)]

def burst(colour, rays=14):
    parts = []
    for i in range(rays):
        a = 2 * math.pi * i / rays
        x1, y1 = 26 * math.cos(a), 26 * math.sin(a)
        x2, y2 = 120 * math.cos(a), 120 * math.sin(a)
        parts.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}"/>')
        parts.append(f'<circle cx="{x2 * 1.12:.0f}" cy="{y2 * 1.12:.0f}" r="6" fill="{colour}" stroke="none"/>')
    # inner ring of sparkles, offset half a ray
    for i in range(rays):
        a = 2 * math.pi * (i + 0.5) / rays
        parts.append(f'<circle cx="{70 * math.cos(a):.0f}" cy="{70 * math.sin(a):.0f}" r="4" fill="#FFFFFF" stroke="none"/>')
    return "".join(parts)

fw = ['<!-- New Year: fireworks behind the book and the phone (rockets rise with a trail, burst into sparks, in waves) -->',
      '<g class="fw" pointer-events="none">']
for (x, y, k, ci, d, cyc) in SHOTS:
    c = COLOURS[ci]
    st = f'animation-delay:{d}ms;animation-duration:{cyc}ms'
    fw.append(f'  <g transform="translate({x} {y}) scale({k})">')
    fw.append(f'    <g class="fw-rocket" style="{st}"><line x1="0" y1="0" x2="0" y2="90" stroke="{c}" stroke-width="6" stroke-linecap="round" opacity=".9"/><circle r="7" fill="#FFF4D1"/></g>')
    fw.append(f'    <g class="fw-burst" style="{st}" stroke="{c}" stroke-width="7" stroke-linecap="round">{burst(c)}</g>')
    fw.append(f'    <circle class="fw-flash" style="{st}" r="60" fill="{c}"/>')
    fw.append('  </g>')
fw.append('</g>\n')

css = """
  /* New Year: fireworks. Each shot: the rocket rises (0-28%), bursts (28%: sparks fly out and fade by 80%), rests. */
  .fw-rocket { animation: fwRocket 2800ms linear infinite both; }
  @keyframes fwRocket { 0% { opacity:0; transform:translateY(700px); } 4% { opacity:1; } 27% { opacity:1; transform:translateY(0); } 29%,100% { opacity:0; transform:translateY(0); } }
  .fw-burst { transform-box:fill-box; transform-origin:50% 50%; animation: fwBurst 2800ms ease-out infinite both; }
  @keyframes fwBurst { 0%,27% { opacity:0; transform:scale(.1); } 30% { opacity:1; transform:scale(.45); } 60% { opacity:.85; transform:scale(1); } 80% { opacity:0; transform:scale(1.15) translateY(18px); } 100% { opacity:0; transform:scale(1.15); } }
  .fw-flash { transform-box:fill-box; transform-origin:50% 50%; animation: fwFlash 2800ms ease-out infinite both; }
  @keyframes fwFlash { 0%,27% { opacity:0; transform:scale(.2); } 31% { opacity:.35; transform:scale(1); } 45%,100% { opacity:0; transform:scale(1.6); } }
  /* the year at the top: digits pop in one by one, then glow */
  .ny-digit { transform-box:fill-box; transform-origin:50% 100%; animation: nyDigit 520ms both cubic-bezier(.2,.9,.25,1.45); }
  @keyframes nyDigit { from { opacity:0; transform:translateY(-60px) scale(.4); } to { opacity:1; transform:none; } }
  .ny-year { animation: nyGlow 2.2s 1.6s ease-in-out infinite; }
  @keyframes nyGlow { 0%,100% { opacity:1; } 50% { opacity:.82; } }
  /* the greeting below the loading line */
  .ny-greet { animation: nyGreet 700ms 2500ms both ease-out; }
  @keyframes nyGreet { from { opacity:0; transform:translateY(24px); } to { opacity:1; transform:none; } }
  @media (prefers-reduced-motion: reduce) { .fw { display:none; } .ny-digit,.ny-year,.ny-greet { animation:none; opacity:1; } }
"""

font = "-apple-system, 'SF Pro Display', Roboto, 'Helvetica Neue', Arial, sans-serif"
digits = []
x0 = 585 - (len(YEAR) - 1) * 122 / 2
for i, ch in enumerate(YEAR):
    digits.append(f'<text class="ny-digit" style="animation-delay:{300 + i * 220}ms" x="{x0 + i * 122:.0f}" y="455" '
                  f'text-anchor="middle" font-family="{font}" font-size="200" font-weight="800" fill="url(#nyGold)" '
                  f'stroke="#FFF4D1" stroke-opacity=".35" stroke-width="3">{ch}</text>')
top = ('<!-- New Year: the year at the top, digits popping in -->\n'
       '<g class="ny-year" pointer-events="none">\n  ' + "\n  ".join(digits) + '\n</g>\n')
greet = ('<!-- New Year: greeting below the loading line -->\n'
         f'<g class="ny-greet" pointer-events="none">\n'
         f'  <text x="585" y="2190" text-anchor="middle" font-family="{font}" font-size="72" font-weight="700" fill="#F5C542">{GREETING}</text>\n'
         f'  <text x="585" y="2268" text-anchor="middle" font-family="{font}" font-size="42" fill="#FFF4D1" fill-opacity=".9">{GREETING_2}</text>\n'
         '</g>\n')

rep("<defs>", '<defs>\n  <linearGradient id="nyGold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9A8"/>'
              '<stop offset=".55" stop-color="#F5C542"/><stop offset="1" stop-color="#C9922A"/></linearGradient>')
rep("</style>", css + "</style>")
rep("<!-- ============ Kaagaz: the open bahi-khata ============ -->",
    "\n".join(fw) + "<!-- ============ Kaagaz: the open bahi-khata ============ -->")
s = s[:s.rindex("</svg>")] + top + greet + "</svg>\n"
rep('<!-- DigiLekha launch splash "kaagaz-v7":',
    '<!-- DigiLekha launch splash "kaagaz-newyear" (New Year: kaagaz-v7 + fireworks behind the book and phone, the year '
    'at the top popping in at 0.3-1.3 s, a greeting below the loading line at 2.5 s; tools/new-year-splash.py):')
open(out, "w").write(s)
print(len(s))
