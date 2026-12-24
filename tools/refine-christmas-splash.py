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
# 5. a Christmas tree behind the book and the phone, growing from the bottom up, its star a little below the banner
rep("<!-- ============ Kaagaz: the open bahi-khata ============ -->", '<!-- Christmas tree behind the book and the phone, wider than the phone so it shows round it: grows from the bottom up (trunk, four tiers, then the star, 1.3-2.75 s) -->\n<g class="xtree" pointer-events="none">\n  <rect class="ttier" style="animation-delay:1300ms" x="540" y="1470" width="90" height="70" rx="10" fill="#5A3A1E"/>\n  <g class="ttier" style="animation-delay:1400ms">\n    <path d="M585 1060 L1105 1500 Q975 1534 845 1500 Q715 1534 585 1500 Q455 1534 325 1500 Q195 1534 65 1500 Z" fill="url(#treeG)"/>\n    <path d="M169 1328 Q585 1418 1001 1328" fill="none" stroke="#E2C766" stroke-width="7" stroke-linecap="round" opacity=".75"/>\n    <circle class="tlight" style="animation-delay:1800ms" cx="165" cy="1455" r="13" fill="#F5C542"/>\n    <circle class="tlight" style="animation-delay:1970ms" cx="250" cy="1385" r="13" fill="#E8473C"/>\n    <circle class="tlight" style="animation-delay:2140ms" cx="925" cy="1395" r="13" fill="#FFF4D1"/>\n    <circle class="tlight" style="animation-delay:2310ms" cx="1010" cy="1455" r="13" fill="#F5C542"/>\n  </g>\n  <g class="ttier" style="animation-delay:1580ms">\n    <path d="M585 880 L1025 1240 Q915 1274 805 1240 Q695 1274 585 1240 Q475 1274 365 1240 Q255 1274 145 1240 Z" fill="url(#treeG)"/>\n    <path d="M233 1092 Q585 1182 937 1092" fill="none" stroke="#E2C766" stroke-width="7" stroke-linecap="round" opacity=".75"/>\n    <circle class="tlight" style="animation-delay:1980ms" cx="225" cy="1205" r="13" fill="#FFF4D1"/>\n    <circle class="tlight" style="animation-delay:2150ms" cx="295" cy="1135" r="13" fill="#F5C542"/>\n    <circle class="tlight" style="animation-delay:2320ms" cx="880" cy="1140" r="13" fill="#E8473C"/>\n    <circle class="tlight" style="animation-delay:2490ms" cx="950" cy="1210" r="13" fill="#FFF4D1"/>\n  </g>\n  <g class="ttier" style="animation-delay:1760ms">\n    <path d="M585 730 L955 1000 Q862 1034 770 1000 Q678 1034 585 1000 Q492 1034 400 1000 Q308 1034 215 1000 Z" fill="url(#treeG)"/>\n    <path d="M289 879 Q585 969 881 879" fill="none" stroke="#E2C766" stroke-width="7" stroke-linecap="round" opacity=".75"/>\n    <circle class="tlight" style="animation-delay:2160ms" cx="262" cy="985" r="13" fill="#E8473C"/>\n    <circle class="tlight" style="animation-delay:2330ms" cx="330" cy="930" r="13" fill="#FFF4D1"/>\n    <circle class="tlight" style="animation-delay:2500ms" cx="845" cy="930" r="13" fill="#F5C542"/>\n    <circle class="tlight" style="animation-delay:2670ms" cx="905" cy="985" r="13" fill="#E8473C"/>\n  </g>\n  <g class="ttier" style="animation-delay:1940ms">\n    <path d="M585 590 L885 800 Q810 834 735 800 Q660 834 585 800 Q510 834 435 800 Q360 834 285 800 Z" fill="url(#treeG)"/>\n    <path d="M345 697 Q585 787 825 697" fill="none" stroke="#E2C766" stroke-width="7" stroke-linecap="round" opacity=".75"/>\n    <circle class="tlight" style="animation-delay:2340ms" cx="560" cy="620" r="13" fill="#FFF4D1"/>\n    <circle class="tlight" style="animation-delay:2510ms" cx="612" cy="628" r="13" fill="#F5C542"/>\n  </g>\n  <path class="tstar" d="M585 540 l12 26 28 3-21 19 6 28-25-14-25 14 6-28-21-19 28-3z" fill="#F5C542" stroke="#FFF4D1" stroke-width="4"/>\n</g>\n' + "<!-- ============ Kaagaz: the open bahi-khata ============ -->")
rep("<defs>", '<defs>\n  <linearGradient id="treeG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E8B5E"/><stop offset="1" stop-color="#14503A"/></linearGradient>')
rep(".xmas-snow {", '  /* Christmas tree: tiers grow up from their base, one after another; lights twinkle; the star pops last */\n  .ttier { transform-box:fill-box; transform-origin:50% 100%; animation: tierIn 480ms both cubic-bezier(.2,.9,.25,1.25); }\n  @keyframes tierIn { from { opacity:0; transform:scale(.55,.15); } to { opacity:1; transform:none; } }\n  .tlight { transform-box:fill-box; transform-origin:center; animation: tLight 1.8s ease-in-out infinite both; }\n  @keyframes tLight { 0%,100% { opacity:.45; transform:scale(.8); } 50% { opacity:1; transform:scale(1.15); } }\n  .tstar { transform-box:fill-box; transform-origin:center; animation: tStar 600ms 2150ms both cubic-bezier(.2,.9,.25,1.5); }\n  @keyframes tStar { from { opacity:0; transform:scale(.2) rotate(-90deg); } to { opacity:1; transform:none; } }\n  @media (prefers-reduced-motion: reduce) { .ttier,.tstar,.tlight { animation:none; opacity:1; } }\n' + "  .xmas-snow {")
rep('<!-- DigiLekha launch splash "kaagaz-v7":',
    '<!-- DigiLekha launch splash "kaagaz-v9" (Christmas: kaagaz-v7 + splash/kaagaz-christmas-corner-splash.svg\'s garland, '
    'ribbon tab, corner brackets, hat and snow, refined: hat and brackets arrive with the phone at 2.25-3.1 s, garland '
    'below the status bar, growing in from left to right (0.1-1.4 s), the MERRY CHRISTMAS tab centred under the gold bauble; '
    'a Christmas tree behind the book and phone growing from the bottom up, 1.3-2.75 s):')
open(out, 'w').write(s)
