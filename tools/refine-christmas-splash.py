# Refines splash/kaagaz-christmas-corner-splash.svg (hat and brackets arrive with the phone, garland and tab below the status bar, more snow):
# python3 tools/refine-christmas-splash.py splash/kaagaz-christmas-corner-splash.svg /tmp/refined.svg
# then: python3 tools/add-santa-to-splash.py /tmp/refined.svg effects/santa.svg splash/kaagaz-v9.svg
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
rep(".ribbon-tab { transform-origin:950px 250px;", ".ribbon-tab { transform-box:fill-box; transform-origin:100% 0; transform:translate(0,110px) scale(.82);")
rep("@keyframes tabIn { from {opacity:0; transform:translate(80px,-70px) rotate(12deg) scale(.6)} to {opacity:1; transform:none} }",
    "@keyframes tabIn { from {opacity:0; transform:translate(80px,40px) rotate(12deg) scale(.5)} to {opacity:1; transform:translate(0,110px) scale(.82)} }")
rep("<!-- folded Christmas corner tab -->", "<!-- folded Christmas corner tab (below the garland, a little smaller: clear of the coin) -->")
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
    'ribbon tab, corner brackets, hat and snow, refined: hat and brackets arrive with the phone at 2.25-3.1 s, garland and tab '
    'below the status bar; + Santa\'s sleigh once round the phone, 0.4-7.4 s, by tools/add-santa-to-splash.py):')
open(out, 'w').write(s)
