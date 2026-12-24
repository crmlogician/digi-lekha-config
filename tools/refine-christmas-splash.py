# Refines splash/kaagaz-christmas-corner-splash.svg (hat and brackets arrive with the phone, garland and tab below the status bar, more snow):
# python3 tools/refine-christmas-splash.py splash/kaagaz-christmas-corner-splash.svg splash/kaagaz-v9.svg
import sys
src, out = sys.argv[1:3]
s = open(src).read()
def rep(a, b):
    global s
    assert a in s, a[:60]
    s = s.replace(a, b, 1)
# 1. hat lands once the phone body has closed (2150-2550 ms), not on the open book
rep(".hat { transform-origin:390px 650px; animation:hatIn 600ms 1100ms both",
    ".hat { transform-origin:390px 650px; animation:hatIn 600ms 2500ms both")
# 2. corner brackets fade in with the phone
rep(".corner-cap { fill:none;", ".caps { animation: capsIn 500ms 2250ms both; }\n  @keyframes capsIn { from { opacity:0; transform:scale(1.06); } to { opacity:1; transform:none; } }\n  .caps { transform-box:fill-box; transform-origin:center; }\n  .corner-cap { fill:none;")
rep("<!-- festive corner-cap framing around the central logo area -->\n<g pointer-events=\"none\">",
    "<!-- festive corner-cap framing around the phone: fades in with it -->\n<g class=\"caps\" pointer-events=\"none\">")
# 3. garland and tab clear of the status bar / Dynamic Island (top ~160 of 2532)
rep("<!-- evergreen top garland with warm ornaments -->", "<!-- evergreen top garland with warm ornaments (below the status bar) -->\n<g transform=\"translate(0 110)\">")
rep("<!-- festive corner-cap framing", "</g>\n<!-- festive corner-cap framing")
# the tab: below the garland and a little smaller (clear of the coin), placed by its own animation
rep(".ribbon-tab { transform-origin:950px 250px;", ".ribbon-tab { transform-box:fill-box; transform-origin:50% 0; transform:translate(-380px,42px) scale(.82);")
rep("@keyframes tabIn { from {opacity:0; transform:translate(80px,-70px) rotate(12deg) scale(.6)} to {opacity:1; transform:none} }",
    "@keyframes tabIn { from {opacity:0; transform:translate(-380px,0) rotate(-6deg) scale(.6)} to {opacity:1; transform:translate(-380px,42px) scale(.82)} }")
rep("<!-- folded Christmas corner tab -->", "<!-- folded Christmas tab: centred, hanging just below the garland's gold bauble -->")
# 3b. the garland grows in from left to right: the rope draws across (100-1000 ms) and each leaf / bauble pops in as
#     the rope reaches it; the cord and the MERRY CHRISTMAS tab come after the centre (gold) bauble
rep(".ribbon-tab { transform-box:fill-box;", ".ribbon-tab { animation-delay:700ms !important; transform-box:fill-box;")
rep(".garland { fill:none;", """.garland { stroke-dasharray:1; stroke-dashoffset:1; animation: ropeIn 900ms 100ms ease-out forwards; }
  @keyframes ropeIn { to { stroke-dashoffset:0; } }
  .gleaf { transform-box:fill-box; transform-origin:50% 0; animation: leafIn 450ms both cubic-bezier(.2,.9,.25,1.3); }
  @keyframes leafIn { from { opacity:0; transform:scale(.2) rotate(-25deg); } to { opacity:1; transform:none; } }
  .gball { transform-box:fill-box; transform-origin:50% 0; animation: ballIn 650ms both cubic-bezier(.2,.9,.25,1.4); }
  @keyframes ballIn { 0% { opacity:0; transform:translateY(-30px) rotate(-12deg); } 60% { opacity:1; transform:rotate(8deg); } 100% { opacity:1; transform:none; } }
  .gcord { opacity:0; animation: cordIn 200ms 700ms forwards; }
  @keyframes cordIn { to { opacity:1; } }
  @media (prefers-reduced-motion: reduce) { .garland { stroke-dashoffset:0; animation:none; } .gleaf,.gball,.gcord { animation:none; opacity:1; } }
  .garland { fill:none;""")
rep('''<path class="garland" d="M35 105 Q160 165 285 105 T535 105 T785 105 T1135 105"/>
<g fill="#2D8A68" opacity=".95">
  <path d="M120 130 l-44 42 48-17-7 45 35-46 42 13-30-39z"/><path d="M1015 132 l-38 44 48-18-5 43 34-46 42 13-29-39z"/>
  <path d="M420 118 l-35 39 44-14-4 37 29-39 36 10-24-33z"/><path d="M740 118 l-35 39 44-14-4 37 29-39 36 10-24-33z"/>
</g>
<g class="bauble">
  <circle cx="230" cy="144" r="18" fill="#C8372B"/><circle cx="585" cy="118" r="17" fill="#E2C766"/><circle cx="900" cy="143" r="19" fill="#C8372B"/>
  <path d="M230 126v-22 M585 101V84 M900 124v-22" fill="none" stroke="#E2C766" stroke-width="5"/>
</g>''', '''<path class="garland" pathLength="1" d="M35 105 Q160 165 285 105 T535 105 T785 105 T1135 105"/>
<g fill="#2D8A68" opacity=".95">
  <path class="gleaf" style="animation-delay:170ms" d="M120 130 l-44 42 48-17-7 45 35-46 42 13-30-39z"/>
  <path class="gleaf" style="animation-delay:415ms" d="M420 118 l-35 39 44-14-4 37 29-39 36 10-24-33z"/>
  <path class="gleaf" style="animation-delay:677ms" d="M740 118 l-35 39 44-14-4 37 29-39 36 10-24-33z"/>
  <path class="gleaf" style="animation-delay:902ms" d="M1015 132 l-38 44 48-18-5 43 34-46 42 13-29-39z"/>
</g>
<g class="bauble">
  <g class="gball" style="animation-delay:260ms"><path d="M230 126v-22" fill="none" stroke="#E2C766" stroke-width="5"/><circle cx="230" cy="144" r="18" fill="#C8372B"/></g>
  <g class="gball" style="animation-delay:550ms"><path d="M585 101V84" fill="none" stroke="#E2C766" stroke-width="5"/><circle cx="585" cy="118" r="17" fill="#E2C766"/></g>
  <g class="gball" style="animation-delay:808ms"><path d="M900 124v-22" fill="none" stroke="#E2C766" stroke-width="5"/><circle cx="900" cy="143" r="19" fill="#C8372B"/></g>
  <path class="gcord" d="M585 135v22" fill="none" stroke="#E2C766" stroke-width="4"/>
</g>''')
# 4. a little more snow
rep("""  <circle class="xmas-snow xs2" cx="350" cy="2180" r="5"/><circle class="xmas-snow xs3" cx="1100" cy="2260" r="7"/>
</g>""", """  <circle class="xmas-snow xs2" cx="350" cy="2180" r="5"/><circle class="xmas-snow xs3" cx="1100" cy="2260" r="7"/>
  <circle class="xmas-snow xs4" cx="60" cy="760" r="6"/><circle class="xmas-snow" cx="1120" cy="820" r="6"/>
  <circle class="xmas-snow xs3" cx="420" cy="420" r="5"/><circle class="xmas-snow xs2" cx="880" cy="640" r="6"/>
  <circle class="xmas-snow" cx="240" cy="1560" r="7"/><circle class="xmas-snow xs4" cx="640" cy="1600" r="5"/>
  <circle class="xmas-snow xs2" cx="1010" cy="1880" r="6"/><circle class="xmas-snow xs3" cx="110" cy="1980" r="6"/>
</g>""")
rep('<!-- DigiLekha launch splash "kaagaz-v7":',
    '<!-- DigiLekha launch splash "kaagaz-v9" (Christmas: kaagaz-v7 + splash/kaagaz-christmas-corner-splash.svg\'s garland, '
    'ribbon tab, corner brackets, hat and snow, refined: hat and brackets arrive with the phone at 2.25-3.1 s, garland '
    'below the status bar, growing in from left to right (0.1-1.4 s), the MERRY CHRISTMAS tab centred under the gold bauble):')
open(out, 'w').write(s)
