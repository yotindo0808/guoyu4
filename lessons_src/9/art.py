# 第九課插畫（自製簡單插畫，SVG）。圖裡不放文字，避免字型不一致。共用第八課的畫圖工具與幾張圖。
import importlib.util, os
_s = importlib.util.spec_from_file_location("art8", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "8", "art.py"))
A8 = importlib.util.module_from_spec(_s); _s.loader.exec_module(A8)
svg, PERSON, GROUND, CLOUD, SUN, windows, building = A8.svg, A8.PERSON, A8.GROUND, A8.CLOUD, A8.SUN, A8.windows, A8.building

ART = {k: A8.ART[k] for k in ["building", "rainy", "lighthouse", "bridge", "r_soil"]}

SKY = "#e6f3fb"
WATER = lambda y=86, c="#5cb8e6": f'<rect x="0" y="{y}" width="160" height="{120 - y}" fill="{c}"/>' + "".join(f'<path d="M{x} {y + 10} q6 -4 12 0" stroke="#fff" stroke-width="2" fill="none" opacity=".7"/>' for x in range(8, 160, 34))
SAND = '<path d="M0 120 L0 86 Q40 76 80 84 Q120 92 160 80 L160 120 Z" fill="#e9c98b"/>'
HILLS = '<path d="M0 104 Q30 70 64 96 Q96 66 130 92 Q146 82 160 88 L160 120 L0 120 Z" fill="#9ccc84"/>'

def BOAT(x, y, c="#a0522d", s=1, cargo=True):
    out = f'<g transform="translate({x},{y}) scale({s})"><path d="M-24 0 L24 0 L16 9 L-16 9 Z" fill="{c}"/>'
    if cargo: out += '<circle cx="-12" cy="-4" r="4" fill="#ffcf3d"/><circle cx="-4" cy="-4" r="4" fill="#5aa469"/><circle cx="4" cy="-4" r="4" fill="#e0453a"/>'
    return out + "</g>"

def TEMPLE(cx=80, base=104, s=1.0, gold="#e8b93c", roof="#c0392b"):
    g = f'<g transform="translate({cx},{base}) scale({s})">'
    g += '<rect x="-34" y="-8" width="68" height="8" fill="#f4ead2"/><rect x="-28" y="-40" width="56" height="32" fill="#f4ead2" stroke="#d6c39a"/>'
    g += f'<rect x="-8" y="-28" width="16" height="20" fill="{gold}"/>'
    g += f'<polygon points="-40,-40 40,-40 22,-58 -22,-58" fill="{roof}"/><polygon points="-26,-58 26,-58 12,-72 -12,-72" fill="{roof}"/>'
    g += f'<path d="M-40 -40 l-6 -8 M40 -40 l6 -8 M-26 -58 l-5 -7 M26 -58 l5 -7" stroke="{gold}" stroke-width="3" stroke-linecap="round"/>'
    g += f'<polygon points="0,-96 -5,-72 5,-72" fill="{gold}"/></g>'
    return g

def PYRAMID(cx, base, w, c="#d9a95b"):
    return f'<polygon points="{cx - w / 2},{base} {cx + w / 2},{base} {cx},{base - w * .62}" fill="{c}"/><polygon points="{cx},{base - w * .62} {cx + w / 2},{base} {cx + w * .12},{base}" fill="#b9853b"/>'

def WINDMILL(cx=80, base=104, s=1.0, ang=20):
    g = f'<g transform="translate({cx},{base}) scale({s})"><polygon points="-14,0 14,0 9,-50 -9,-50" fill="#8a5a33"/><rect x="-5" y="-14" width="10" height="14" fill="#5a3a1a"/><polygon points="-11,-50 11,-50 0,-62" fill="#5a3a1a"/>'
    g += f'<g transform="translate(0,-52) rotate({ang})">' + "".join(f'<g transform="rotate({a})"><rect x="-3" y="-40" width="6" height="40" fill="#f4ead2" stroke="#8a5a33" stroke-width="1.2"/></g>' for a in (0, 90, 180, 270)) + '<circle r="4" fill="#5a3a1a"/></g></g>'
    return g

def TULIP(x, y, c="#e0453a", s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0 0 V-22" stroke="#4f9d50" stroke-width="2.5"/><path d="M0 -8 q-8 -2 -10 -10 q8 2 10 10z" fill="#5aa469"/>'
            f'<path d="M-7 -32 L-7 -22 Q0 -16 7 -22 L7 -32 L3.5 -27 L0 -33 L-3.5 -27 Z" fill="{c}"/></g>')

def MONK(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-12 0 Q-14 -26 0 -28 Q14 -26 12 0 Z" fill="#f08a24"/><path d="M-6 -27 L12 -6" stroke="#d26d10" stroke-width="3"/>'
            '<circle cx="0" cy="-36" r="8" fill="#f6d2b0"/><circle cx="-2.6" cy="-36" r=".9" fill="#333"/><circle cx="2.6" cy="-36" r=".9" fill="#333"/><path d="M-2 -32.5 q2 1.4 4 0" stroke="#b5533c" stroke-width=".9" fill="none"/></g>')

def NOTE(x, y, c="#3a4654", s=1):
    return f'<g transform="translate({x},{y}) scale({s})" fill="{c}"><ellipse cx="0" cy="0" rx="5" ry="3.6" transform="rotate(-20)"/><rect x="3.6" y="-20" width="2" height="20"/><path d="M5.6 -20 q8 3 6 11 q0 -6 -6 -7z"/></g>'

def SUNAT(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffcf3d"/>' + "".join(f'<line x1="{cx + r * 1.3 * c:.1f}" y1="{cy + r * 1.3 * s:.1f}" x2="{cx + r * 1.8 * c:.1f}" y2="{cy + r * 1.8 * s:.1f}" stroke="#ffb31a" stroke-width="3" stroke-linecap="round"/>' for c, s in [(1, 0), (.71, .71), (0, 1), (-.71, .71), (-1, 0), (-.71, -.71), (0, -1), (.71, -.71)])

# ── 課文與語詞 ──
ART["temple"] = svg(GROUND + TEMPLE(80, 104), bg=SKY)
ART["crown"] = svg('<path d="M30 90 L36 40 L58 66 L80 30 L102 66 L124 40 L130 90 Z" fill="#f2c14e" stroke="#c99a1c" stroke-width="3"/>'
                   '<rect x="30" y="88" width="100" height="12" rx="3" fill="#e0a81e"/><circle cx="80" cy="62" r="7" fill="#e0453a"/><circle cx="56" cy="76" r="5" fill="#3a7bd5"/><circle cx="104" cy="76" r="5" fill="#3cb371"/>'
                   + "".join(f'<path d="M{x} {y} l3 -8 l3 8 l8 3 l-8 3 l-3 8 l-3 -8 l-8 -3z" fill="#fff6c2"/>' for x, y in [(16, 30), (136, 24), (140, 92)]), bg="#fdf3e0")
ART["library"] = svg('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/><rect x="8" y="14" width="44" height="86" fill="#a0724a"/>'
                     + "".join(f'<rect x="{12 + (k % 5) * 8}" y="{20 + (k // 5) * 20}" width="6" height="16" fill="{["#e0453a", "#3a7bd5", "#5aa469", "#ffcf3d", "#9b6bd3"][k % 5]}"/>' for k in range(20))
                     + '<rect x="70" y="72" width="80" height="6" fill="#8a5a33"/><rect x="76" y="78" width="4" height="22" fill="#8a5a33"/><rect x="140" y="78" width="4" height="22" fill="#8a5a33"/>'
                     + PERSON(96, 78, "#4a90d9", .8) + PERSON(126, 78, "#e0703a", .8, 2) + '<rect x="90" y="62" width="14" height="10" fill="#fff" stroke="#999"/><rect x="120" y="62" width="14" height="10" fill="#fff" stroke="#999"/>', bg="#f6f1e6")
ART["monk"] = svg(GROUND + TEMPLE(120, 104, .7) + MONK(46, 104, 1.6), bg=SKY)
ART["floatmarket"] = svg(WATER(70, "#6cb7a8") + '<rect x="0" y="56" width="160" height="14" fill="#a0724a"/>' + "".join(f'<rect x="{x}" y="34" width="22" height="22" fill="#d9b37c"/><polygon points="{x - 3},34 {x + 25},34 {x + 11},24" fill="#8a5a33"/>' for x in (8, 60, 112))
                         + BOAT(40, 84) + BOAT(112, 98, "#8b4513") + BOAT(70, 108, "#a0522d", .8)
                         + "".join(f'<g transform="translate({x},{y})"><path d="M-10 -2 L10 -2 L0 -10 Z" fill="#e9d38b"/></g>' for x, y in [(40, 76), (112, 90), (70, 101)]), bg="#e7f4ee")
ART["nightmarket"] = svg('<rect x="0" y="100" width="160" height="20" fill="#5a5a6a"/>' + "".join(f'<rect x="{x}" y="58" width="34" height="42" fill="#f4e3c3"/><rect x="{x - 2}" y="50" width="38" height="10" fill="{c}"/>' for x, c in [(6, "#e0453a"), (62, "#3a7bd5"), (118, "#5aa469")])
                         + '<path d="M0 22 Q80 40 160 22" stroke="#555" stroke-width="1.5" fill="none"/>' + "".join(f'<circle cx="{x}" cy="{24 + 12 * (1 - ((x - 80) / 80) ** 2)}" r="5" fill="#ffcf3d"/>' for x in range(10, 160, 20))
                         + "".join(PERSON(x, 116, ["#e0703a", "#4a90d9", "#9b6bd3", "#5aa469"][k % 4], .6, k) for k, x in enumerate(range(16, 160, 16))), bg="#2e3554")
ART["pyramid"] = svg('<circle cx="130" cy="26" r="12" fill="#ffcf3d"/>' + SAND + PYRAMID(62, 96, 90) + PYRAMID(122, 92, 54), bg="#fbe9c9")
ART["desert"] = svg('<circle cx="124" cy="28" r="14" fill="#ffb31a"/>' + '<path d="M0 120 L0 74 Q40 60 80 76 Q120 92 160 70 L160 120 Z" fill="#e9c98b"/><path d="M0 120 L0 96 Q50 84 100 98 Q130 106 160 96 L160 120 Z" fill="#dcb46e"/>'
                    + '<g transform="translate(40,64)"><rect x="-2" y="-22" width="5" height="26" rx="2" fill="#5aa469"/><path d="M-2 -10 h-6 v-8" stroke="#5aa469" stroke-width="4" fill="none"/><path d="M3 -6 h6 v-8" stroke="#5aa469" stroke-width="4" fill="none"/></g>', bg="#fff1d2")
ART["nile"] = svg(SAND + '<path d="M60 0 Q90 30 70 60 Q50 90 84 120 L104 120 Q72 90 90 60 Q110 30 80 0 Z" fill="#4aa8d8"/>'
                  + '<path d="M50 50 q-6 -14 0 -26 M128 70 q6 -12 0 -24" stroke="#5aa469" stroke-width="4" fill="none"/>' + PYRAMID(130, 104, 34), bg="#fbe9c9")
ART["slope"] = svg('<path d="M0 120 L0 40 Q40 36 80 70 Q120 104 160 104 L160 120 Z" fill="#9ccc84"/>' + PERSON(28, 40, "#e0703a", .8)
                   + '<path d="M40 30 L130 92" stroke="#e0453a" stroke-width="2.5" stroke-dasharray="5 4"/><polygon points="134,96 124,94 130,86" fill="#e0453a"/>', bg=SKY)
ART["lowland"] = svg('<path d="M0 50 L40 50 Q60 50 66 84 L94 84 Q100 50 120 50 L160 50 L160 120 L0 120 Z" fill="#b8865a"/><path d="M66 84 L94 84 L92 74 L68 74 Z" fill="#5cb8e6"/>'
                     + CLOUD(54, 18, "#9aa6b2") + "".join(f'<line x1="{x}" y1="34" x2="{x - 3}" y2="42" stroke="#4a90d9" stroke-width="2"/>' for x in (56, 66, 76, 86, 96))
                     + '<path d="M30 44 Q50 50 64 70" stroke="#3a7bd5" stroke-width="2.5" fill="none" stroke-dasharray="4 3"/><path d="M130 44 Q110 50 96 70" stroke="#3a7bd5" stroke-width="2.5" fill="none" stroke-dasharray="4 3"/>', bg=SKY)
DIKE = ('<rect x="0" y="40" width="58" height="80" fill="#4aa8d8"/>' + "".join(f'<path d="M{x} 52 q5 -4 10 0" stroke="#fff" stroke-width="2" fill="none"/>' for x in (6, 26, 44))
        + '<polygon points="50,120 58,34 78,34 90,120" fill="#8f8f8f"/><polygon points="58,34 78,34 76,30 60,30" fill="#6e6e6e"/>'
        + '<rect x="90" y="90" width="70" height="30" fill="#9ccc84"/>')
ART["dike"] = svg(DIKE + '<rect x="110" y="66" width="22" height="24" fill="#f4e3c3"/><polygon points="106,66 136,66 121,54" fill="#c0392b"/>' + TULIP(146, 100, "#e0453a", .8), bg=SKY)
ART["drybox"] = svg('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/><rect x="44" y="34" width="72" height="66" rx="6" fill="#dff1fb" stroke="#7fb8d8" stroke-width="3"/><rect x="40" y="26" width="80" height="12" rx="4" fill="#3a7bd5"/>'
                    + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#e0b16a" stroke="#b9853b" stroke-width="1.5"/>' for x, y in [(62, 86), (82, 86), (102, 86), (72, 68), (92, 68)])
                    + '<path d="M18 30 q4 -8 0 -14 M28 40 q4 -8 0 -14" stroke="#9aa6b2" stroke-width="2" fill="none"/><path d="M10 50 l20 20 M30 50 l-20 20" stroke="#e0453a" stroke-width="3"/>', bg="#f3f6f8")
ART["tulip"] = svg('<rect x="0" y="96" width="160" height="24" fill="#7cbf6a"/>' + "".join(TULIP(x, 104 - (k % 2) * 6, ["#e0453a", "#ffcf3d", "#f08cc0", "#9b6bd3", "#fff"][k % 5], 1.4) for k, x in enumerate(range(14, 160, 20))), bg=SKY)
ART["windmill"] = svg(GROUND + WINDMILL(80, 104, 1.1), bg=SKY)
ART["festival"] = svg('<rect x="0" y="100" width="160" height="20" fill="#cfe3c2"/><rect x="40" y="40" width="80" height="34" fill="#f4e3c3"/><polygon points="36,40 124,40 80,18" fill="#c0392b"/>'
                      + '<path d="M0 10 Q40 22 80 10 Q120 22 160 10" stroke="#888" fill="none"/>' + "".join(f'<polygon points="{x},{12 + (3 if (x // 16) % 2 else 0)} {x + 8},{12 + (3 if (x // 16) % 2 else 0)} {x + 4},{22 + (3 if (x // 16) % 2 else 0)}" fill="{["#e0453a", "#ffcf3d", "#3a7bd5", "#5aa469"][(x // 16) % 4]}"/>' for x in range(4, 160, 16))
                      + "".join(PERSON(x, 116, c, .7, k, "up" if k % 2 else "wave") for k, (x, c) in enumerate([(20, "#e0703a"), (44, "#4a90d9"), (68, "#9b6bd3"), (92, "#5aa469"), (116, "#e0453a"), (140, "#ffb31a")]))
                      + NOTE(56, 56, "#3a4654", .9) + NOTE(104, 50, "#3a4654", .9), bg="#fff7e8")
ART["rowing"] = svg(WATER(70) + HILLS.replace("104", "70").replace("96", "66").replace("92", "64").replace("88", "62").replace('L160 120 L0 120', 'L160 72 L0 72')
                    + '<path d="M40 92 L120 92 L110 104 L50 104 Z" fill="#c97a3a"/>' + PERSON(80, 92, "#e0453a", .9, 0, "up")
                    + '<path d="M60 70 L104 112" stroke="#8a5a33" stroke-width="3"/><ellipse cx="106" cy="114" rx="6" ry="3" fill="#8a5a33"/>', bg=SKY)
ART["plain"] = svg('<rect x="0" y="0" width="160" height="120" fill="#f6f1e6"/>' + PERSON(52, 104, "#a8a29a", 1.8, 2)
                   + '<g transform="translate(120,104)">' + PERSON(0, 0, "#f08cc0", 1.0, 1)[0:0] + '</g>'
                   + '<path d="M104 30 h34 l6 70 h-46 Z" fill="#c8bfb2"/><path d="M112 30 q9 10 18 0" stroke="#8a8378" stroke-width="2" fill="none"/>', bg="#f6f1e6")
ART["music"] = svg('<rect x="0" y="100" width="160" height="20" fill="#e8dcc4"/>'
                   + '<g transform="translate(64,62) rotate(-25)"><ellipse cx="0" cy="14" rx="16" ry="20" fill="#b8651e"/><ellipse cx="0" cy="-14" rx="12" ry="15" fill="#b8651e"/><rect x="-3" y="-56" width="6" height="34" fill="#5a3a1a"/><path d="M-6 6 h12 M-5 -6 h10" stroke="#3b1f08" stroke-width="2"/></g>'
                   + '<path d="M70 40 L132 20" stroke="#8a5a33" stroke-width="2.5"/>' + NOTE(116, 60, "#3a4654", 1.3) + NOTE(140, 40, "#e0453a", 1.1) + NOTE(26, 38, "#3a7bd5", 1.1), bg="#fbf3e6")
# ── 背景知識 ──
WORLD = ('<rect x="0" y="0" width="200" height="120" fill="#bfe3f7"/>'
         '<path d="M70 20 Q100 8 140 18 Q170 24 186 44 Q176 60 150 58 Q140 72 124 70 Q112 60 100 66 Q86 54 72 50 Q60 36 70 20 Z" fill="#d8e6c4"/>'   # 歐亞（示意）
         '<path d="M74 58 Q96 56 104 72 Q110 92 96 110 Q84 116 80 100 Q70 84 74 58 Z" fill="#e8d6a8"/>')   # 非洲（示意）
PINS = [(140, 64, "#e0453a"), (94, 64, "#e8b93c"), (84, 34, "#f08cc0"), (98, 36, "#3a7bd5")]
ART["bg1"] = svg(WORLD + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}" stroke="#fff" stroke-width="2"/>' for x, y, c in PINS)
                 + f'<g transform="translate(200,0)"><rect width="166" height="120" fill="#eef6fb"/>'
                 + f'<g transform="translate(-38,-6) scale(.55)">{TEMPLE(110, 110)}</g><g transform="translate(46,0) scale(.55)">{PYRAMID(80, 104, 70)}</g>'
                 + f'<g transform="translate(-8,52) scale(.55)">{WINDMILL(80, 112)}</g><g transform="translate(70,58) scale(.55)">{NOTE(60, 80, "#3a4654", 2)}{NOTE(100, 70, "#e0453a", 2)}</g>'
                 + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}" stroke="#fff" stroke-width="2"/>' for (x, y), (_, _, c) in zip([(8, 10), (90, 10), (8, 66), (90, 66)], PINS)) + '</g>',
                 vb="0 0 366 120", bg="#eef6fb")
ART["bg2"] = svg('<rect x="0" y="0" width="346" height="120" fill="#e6f3fb"/><rect x="0" y="30" width="120" height="90" fill="#4aa8d8"/>'
                 + "".join(f'<path d="M{x} 44 q6 -5 12 0" stroke="#fff" stroke-width="2" fill="none"/>' for x in (10, 40, 70, 96))
                 + '<line x1="0" y1="30" x2="346" y2="30" stroke="#1f6fd1" stroke-width="1.5" stroke-dasharray="6 4"/>'
                 + '<polygon points="112,120 124,22 150,22 166,120" fill="#8f8f8f"/>'
                 + '<rect x="166" y="66" width="180" height="54" fill="#9ccc84"/><rect x="166" y="60" width="180" height="6" fill="#7cbf6a"/>'
                 + '<rect x="250" y="88" width="60" height="10" fill="#7fc3e6"/>' + WINDMILL(232, 66, .8)
                 + '<path d="M240 30 Q210 10 180 26" stroke="#3a7bd5" stroke-width="2.5" fill="none" stroke-dasharray="4 3"/><polygon points="176,28 186,20 186,32" fill="#3a7bd5"/>'
                 + "".join(TULIP(x, 66, c, .7) for x, c in [(270, "#e0453a"), (286, "#ffcf3d"), (302, "#f08cc0"), (318, "#9b6bd3")]), vb="0 0 346 120", bg=None)
# ── 生字字義圖 ──
ART["buddha"] = svg('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/><ellipse cx="80" cy="98" rx="46" ry="8" fill="#c0392b"/>'
                    '<path d="M40 96 Q42 64 80 60 Q118 64 120 96 Z" fill="#e8b93c"/><path d="M56 86 Q80 76 104 86" stroke="#c99a1c" stroke-width="3" fill="none"/>'
                    '<circle cx="80" cy="42" r="18" fill="#e8b93c"/><circle cx="80" cy="22" r="7" fill="#e8b93c"/><path d="M72 42 q3 2 6 0 M82 42 q3 2 6 0" stroke="#a5790e" stroke-width="1.5" fill="none"/>'
                    '<circle cx="80" cy="42" r="30" fill="none" stroke="#ffe08a" stroke-width="3" opacity=".7"/>', bg="#fdf3e0")
ART["peace"] = svg(GROUND + SUNAT(132, 26, 12) + '<rect x="30" y="60" width="54" height="44" fill="#f4e3c3"/><polygon points="24,62 90,62 57,36" fill="#c0392b"/><rect x="50" y="80" width="14" height="24" fill="#8a5a33"/>'
                   + PERSON(104, 104, "#e0703a", .8, 0, "wave") + PERSON(124, 104, "#4a90d9", .8, 1) + PERSON(142, 104, "#f08cc0", .6, 2, "wave"), bg=SKY)
ART["shopping"] = svg('<rect x="0" y="100" width="160" height="20" fill="#bfb7ad"/>' + "".join(f'<rect x="{x}" y="30" width="46" height="70" fill="{c}"/><rect x="{x + 6}" y="56" width="34" height="30" fill="#dff1fb"/><rect x="{x}" y="30" width="46" height="10" fill="#fff" opacity=".5"/>' for x, c in [(4, "#f2b8a0"), (56, "#b8d8a8"), (108, "#b8c8f0")])
                      + PERSON(44, 112, "#e0703a", .9, 1) + '<rect x="50" y="86" width="12" height="14" fill="#e0453a"/><path d="M52 86 q4 -6 8 0" stroke="#e0453a" stroke-width="1.5" fill="none"/>'
                      + PERSON(104, 112, "#4a90d9", .9, 3) + '<rect x="110" y="88" width="12" height="14" fill="#ffcf3d"/>', bg=SKY)
ART["dust"] = svg('<rect x="0" y="100" width="160" height="20" fill="#cdbda6"/><rect x="24" y="60" width="112" height="10" fill="#a0724a"/><rect x="30" y="70" width="8" height="30" fill="#a0724a"/><rect x="122" y="70" width="8" height="30" fill="#a0724a"/>'
                  + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9b9488" opacity=".55"/>' for x, y, r in [(40, 58, 2), (56, 57, 1.6), (70, 58, 2.2), (96, 57, 1.8), (118, 58, 2), (60, 40, 3), (90, 30, 4), (110, 44, 2.5), (74, 22, 2)])
                  + '<path d="M84 58 v-4 M100 58 v-3" stroke="#9b9488"/><path d="M62 52 q20 -8 40 0" stroke="#bbb" stroke-width="1.5" fill="none" stroke-dasharray="3 3"/>', bg="#efe8dc")
ART["row"] = svg('<rect x="0" y="92" width="160" height="28" fill="#d9c7a6"/><rect x="8" y="78" width="144" height="14" fill="#a0724a"/>'
                 + "".join(f'<rect x="{14 + k * 24}" y="{50}" width="18" height="28" rx="3" fill="{c}"/><rect x="{16 + k * 24}" y="44" width="14" height="8" rx="2" fill="#fff"/>' for k, c in enumerate(["#e0453a", "#ffcf3d", "#5aa469", "#3a7bd5", "#9b6bd3", "#f08cc0"])), bg="#f6f1e6")
ART["puddle"] = svg('<rect x="0" y="0" width="160" height="120" fill="#b8a48a"/><ellipse cx="80" cy="80" rx="56" ry="18" fill="#7fc3e6"/><ellipse cx="80" cy="80" rx="36" ry="9" fill="#a8d8f0"/>'
                    + PERSON(118, 70, "#ffcf3d", 1.0, 1) + '<path d="M60 56 q4 -6 8 0" stroke="#fff" stroke-width="2" fill="none"/>', bg=None)
ART["firetruck"] = svg('<rect x="0" y="100" width="160" height="20" fill="#8d98a3"/><rect x="14" y="48" width="104" height="44" rx="4" fill="#e0453a"/><rect x="118" y="58" width="30" height="34" rx="4" fill="#e0453a"/><rect x="124" y="62" width="18" height="14" fill="#bfe3f7"/>'
                       + '<path d="M20 44 L110 30" stroke="#ddd" stroke-width="5"/>' + "".join(f'<line x1="{20 + k * 15}" y1="{44 - k * 2.3:.1f}" x2="{20 + k * 15}" y2="{38 - k * 2.3:.1f}" stroke="#ddd" stroke-width="3"/>' for k in range(7))
                       + '<rect x="128" y="50" width="12" height="8" fill="#3a7bd5"/><rect x="20" y="70" width="90" height="4" fill="#fff"/>'
                       + "".join(f'<circle cx="{x}" cy="96" r="9" fill="#333"/><circle cx="{x}" cy="96" r="4" fill="#aaa"/>' for x in (36, 96, 134)), bg=SKY)
ART["tide"] = svg('<rect x="0" y="0" width="160" height="120" fill="#e9d4a6"/>' + '<path d="M0 0 L160 0 L160 40 Q120 60 80 44 Q40 30 0 52 Z" fill="#4aa8d8"/><path d="M0 52 Q40 30 80 44 Q120 60 160 40" stroke="#fff" stroke-width="4" fill="none"/>'
                  + '<path d="M0 70 Q40 50 80 64 Q120 80 160 60" stroke="#4aa8d8" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/>'
                  + '<path d="M80 98 v-20" stroke="#e0453a" stroke-width="3"/><polygon points="74,80 86,80 80,70" fill="#e0453a"/>', bg=None)
ART["gloomy"] = svg(CLOUD(52, 26, "#9aa6b2", 1.3) + "".join(f'<line x1="{x}" y1="52" x2="{x - 3}" y2="62" stroke="#7fa0c0" stroke-width="2"/>' for x in (56, 70, 84, 98))
                    + '<circle cx="80" cy="92" r="20" fill="#f6d2b0"/><circle cx="73" cy="88" r="1.8" fill="#333"/><circle cx="87" cy="88" r="1.8" fill="#333"/><path d="M72 101 Q80 95 88 101" stroke="#b5533c" stroke-width="2" fill="none"/><path d="M68 82 l8 3 M92 82 l-8 3" stroke="#333" stroke-width="1.5"/>', bg="#e3e8ee")
# ── 必學字看圖選詞 ──
ART["school"] = svg(GROUND + '<rect x="30" y="44" width="100" height="60" fill="#f4e3c3"/><polygon points="24,46 136,46 80,22" fill="#c0392b"/>' + windows(34, 52, 92, 26, 4, 1) + '<rect x="70" y="80" width="20" height="24" fill="#8a5a33"/><rect x="78" y="8" width="2" height="16" fill="#555"/><rect x="80" y="8" width="12" height="8" fill="#3a7bd5"/>'
                    + PERSON(140, 104, "#4a90d9", .7, 1), bg=SKY)
ART["sleep"] = svg('<rect x="0" y="0" width="160" height="120" fill="#2e3554"/><circle cx="130" cy="24" r="12" fill="#ffe08a"/><circle cx="136" cy="20" r="11" fill="#2e3554"/><rect x="20" y="70" width="120" height="30" rx="4" fill="#8a5a33"/><rect x="24" y="62" width="112" height="14" rx="4" fill="#9ec5f0"/>'
                   + '<circle cx="40" cy="62" r="10" fill="#f6d2b0"/><path d="M36 62 h4 M42 62 h4" stroke="#333" stroke-width="1.5"/><rect x="26" y="52" width="26" height="10" rx="4" fill="#fff"/><path d="M60 40 h8 l-8 8 h8 M74 30 h6 l-6 6 h6" stroke="#fff" stroke-width="2" fill="none"/>', bg=None)
ART["park"] = svg(GROUND + '<circle cx="36" cy="60" r="22" fill="#5aa469"/><rect x="33" y="76" width="6" height="28" fill="#8a5a33"/><circle cx="124" cy="56" r="26" fill="#4f9d50"/><rect x="121" y="76" width="6" height="28" fill="#8a5a33"/>'
                  + '<rect x="62" y="84" width="40" height="5" fill="#a0724a"/><rect x="64" y="89" width="4" height="15" fill="#a0724a"/><rect x="96" y="89" width="4" height="15" fill="#a0724a"/><rect x="62" y="74" width="40" height="4" fill="#a0724a"/>', bg=SKY)
ART["bus"] = svg('<rect x="0" y="100" width="160" height="20" fill="#8d98a3"/><rect x="14" y="40" width="132" height="54" rx="8" fill="#ffcf3d"/>' + windows(18, 46, 124, 22, 5, 1, "#bfe3f7") + '<rect x="128" y="70" width="14" height="22" fill="#bfe3f7"/>'
                 + "".join(f'<circle cx="{x}" cy="96" r="9" fill="#333"/>' for x in (40, 120)), bg=SKY)
ART["train"] = svg('<rect x="0" y="100" width="160" height="20" fill="#a59a8a"/><path d="M0 104 h160" stroke="#555" stroke-width="2"/>' + "".join(f'<rect x="{x}" y="56" width="44" height="40" rx="4" fill="{c}"/>' + windows(x + 2, 60, 40, 16, 2, 1) for x, c in [(6, "#3a7bd5"), (56, "#3a7bd5")])
                   + '<path d="M106 56 h30 q18 0 18 20 v20 h-48 Z" fill="#3a7bd5"/><rect x="112" y="60" width="20" height="14" fill="#bfe3f7"/>' + "".join(f'<circle cx="{x}" cy="98" r="6" fill="#333"/>' for x in (18, 44, 68, 94, 120, 144)), bg=SKY)
ART["sweat"] = svg('<circle cx="80" cy="60" r="34" fill="#f6d2b0"/><circle cx="68" cy="54" r="3" fill="#333"/><circle cx="92" cy="54" r="3" fill="#333"/><path d="M68 74 Q80 82 92 74" stroke="#b5533c" stroke-width="3" fill="none"/>'
                   + "".join(f'<path d="M{x} {y} q-4 8 0 10 q4 -2 0 -10z" fill="#5cb8e6"/>' for x, y in [(50, 34), (112, 40), (118, 62), (44, 66)]) + SUNAT(140, 18, 9), bg="#fff3d6")
ART["car"] = svg('<rect x="0" y="100" width="160" height="20" fill="#8d98a3"/><path d="M20 90 L30 66 Q36 56 50 56 L104 56 Q118 56 126 70 L140 74 Q148 76 148 90 Z" fill="#3a7bd5"/><path d="M38 70 L46 60 L76 60 L76 70 Z M82 60 L102 60 Q110 60 116 70 L82 70 Z" fill="#bfe3f7"/>'
                 + PERSON(66, 82, "#e0703a", .5) + "".join(f'<circle cx="{x}" cy="92" r="10" fill="#333"/><circle cx="{x}" cy="92" r="4" fill="#aaa"/>' for x in (46, 122)), bg=SKY)
ART["bike"] = svg(GROUND + '<circle cx="46" cy="88" r="16" fill="none" stroke="#333" stroke-width="3"/><circle cx="114" cy="88" r="16" fill="none" stroke="#333" stroke-width="3"/><path d="M46 88 L70 60 L100 60 L114 88 M70 60 L80 88 L100 60 M80 88 L46 88 M96 52 L104 52" stroke="#e0453a" stroke-width="3" fill="none"/>'
                  + PERSON(80, 60, "#4a90d9", .8, 0), bg=SKY)
# ── 課文聽題選答 ──
ART["factory"] = svg(GROUND + '<path d="M10 104 V60 L40 76 V60 L70 76 V60 L100 76 V44 H120 V104 Z" fill="#9aa9b8"/><rect x="104" y="20" width="12" height="26" fill="#7d8fa3"/>' + CLOUD(108, 10, "#ccd3da", .6) + windows(14, 80, 80, 14, 4, 1, "#ffe08a"), bg=SKY)
ART["supermarket"] = svg('<rect x="0" y="100" width="160" height="20" fill="#e8e8e8"/>' + "".join(f'<rect x="{x}" y="20" width="40" height="80" fill="#f4f4f4" stroke="#bbb"/>' + "".join(f'<rect x="{x + 4 + (k % 4) * 9}" y="{26 + (k // 4) * 18}" width="7" height="12" fill="{["#e0453a", "#ffcf3d", "#5aa469", "#3a7bd5"][k % 4]}"/>' for k in range(16)) for x in (6, 60))
                         + '<path d="M110 70 h40 l-6 22 h-30 Z" fill="none" stroke="#555" stroke-width="3"/><path d="M104 64 h8" stroke="#555" stroke-width="3"/><circle cx="118" cy="98" r="4" fill="#555"/><circle cx="142" cy="98" r="4" fill="#555"/>', bg="#fafafa")
ART["forest"] = svg(GROUND + "".join(f'<polygon points="{x},{30 + (k % 2) * 10} {x - 18},{86} {x + 18},{86}" fill="{["#3f8a4a", "#5aa469"][k % 2]}"/><rect x="{x - 3}" y="86" width="6" height="18" fill="#8a5a33"/>' for k, x in enumerate(range(16, 160, 26))), bg=SKY)
ART["sea"] = svg(WATER(56, "#3a9bd5") + '<circle cx="124" cy="28" r="12" fill="#ffcf3d"/>' + '<path d="M30 60 q10 -6 20 0" stroke="#fff" stroke-width="2" fill="none"/>', bg=SKY)
ART["fan"] = svg('<rect x="0" y="104" width="160" height="16" fill="#d9c7a6"/><circle cx="80" cy="48" r="34" fill="#eef6fb" stroke="#7d8fa3" stroke-width="3"/>' + "".join(f'<ellipse cx="80" cy="30" rx="8" ry="16" fill="#7fb8d8" transform="rotate({a} 80 48)"/>' for a in (0, 120, 240)) + '<circle cx="80" cy="48" r="5" fill="#555"/><rect x="77" y="82" width="6" height="18" fill="#7d8fa3"/><ellipse cx="80" cy="102" rx="22" ry="5" fill="#7d8fa3"/>', bg="#f3f6f8")
ART["bucket"] = svg('<rect x="0" y="104" width="160" height="16" fill="#d9c7a6"/><path d="M48 46 L112 46 L104 104 L56 104 Z" fill="#3a7bd5"/><ellipse cx="80" cy="46" rx="32" ry="8" fill="#5cb8e6"/><path d="M48 46 Q80 0 112 46" stroke="#555" stroke-width="3" fill="none"/>', bg="#f3f6f8")
ART["clogs"] = svg('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/>' + "".join(f'<path d="M{x} 96 Q{x - 2} 70 {x + 14} 68 Q{x + 44} 66 {x + 56} 86 Q{x + 58} 96 {x + 50} 98 Z" fill="#ffcf3d" stroke="#c99a1c" stroke-width="2"/><ellipse cx="{x + 14}" cy="76" rx="9" ry="5" fill="#8a5a33"/><path d="M{x + 28} 84 q6 -6 12 0" stroke="#e0453a" stroke-width="2" fill="none"/>' for x in (14, 88)), bg="#fdf6e6")
ART["sneaker"] = svg('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/>' + "".join(f'<path d="M{x} 96 L{x} 74 Q{x} 66 {x + 12} 68 L{x + 24} 74 Q{x + 50} 78 {x + 56} 90 L{x + 56} 96 Z" fill="#7fa6c9"/><rect x="{x}" y="92" width="56" height="6" fill="#fff"/><path d="M{x + 16} 74 l6 6 M{x + 22} 72 l6 6" stroke="#fff" stroke-width="2"/>' for x in (14, 88)), bg="#fdf6e6")
ART["rainboot"] = svg('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/>' + "".join(f'<path d="M{x} 30 h22 v52 q20 2 22 14 h-44 Z" fill="#e0453a"/><rect x="{x - 2}" y="28" width="26" height="6" fill="#b92f26"/>' for x in (30, 96)) + CLOUD(4, 10, "#cfd8e0", .5), bg="#fdf6e6")
ART["sunflower"] = svg(GROUND + '<path d="M80 104 V54" stroke="#4f9d50" stroke-width="4"/><path d="M80 84 q-16 -2 -20 -14 q16 0 20 14z" fill="#5aa469"/>' + "".join(f'<ellipse cx="80" cy="26" rx="6" ry="14" fill="#ffcf3d" transform="rotate({a} 80 44)"/>' for a in range(0, 360, 30)) + '<circle cx="80" cy="44" r="12" fill="#8a5a33"/>', bg=SKY)
ART["rose"] = svg(GROUND + '<path d="M80 104 V56" stroke="#4f9d50" stroke-width="4"/><path d="M80 80 q-14 -4 -16 -14 q14 2 16 14z M80 74 q14 -4 16 -14 q-14 2 -16 14z" fill="#5aa469"/>'
                  + '<circle cx="80" cy="44" r="16" fill="#e0453a"/><path d="M70 42 q10 -10 20 0 q-10 8 -20 0z M74 50 q6 -6 12 0" stroke="#a52a22" stroke-width="2" fill="none"/>', bg=SKY)
ART["swim"] = svg(WATER(50, "#5cc3ef") + '<circle cx="60" cy="58" r="8" fill="#f6d2b0"/><path d="M52 52 q8 -8 16 0" fill="#3b2a20"/><path d="M68 62 L100 58" stroke="#f6d2b0" stroke-width="5" stroke-linecap="round"/><path d="M50 64 L30 50" stroke="#f6d2b0" stroke-width="5" stroke-linecap="round"/>'
                  + '<path d="M70 66 q20 2 40 0" stroke="#fff" stroke-width="2" fill="none"/>', bg=SKY)
ART["paint"] = svg('<rect x="0" y="104" width="160" height="16" fill="#d9c7a6"/><path d="M56 104 L80 30 L104 104 M68 80 h24" stroke="#8a5a33" stroke-width="4" fill="none"/><rect x="52" y="26" width="56" height="44" fill="#fff" stroke="#8a5a33" stroke-width="2"/>'
                   + '<circle cx="70" cy="40" r="6" fill="#ffcf3d"/><path d="M56 64 L72 50 L84 60 L94 46 L106 64 Z" fill="#5aa469"/>' + PERSON(128, 104, "#e0703a", .9, 1, "up") + '<path d="M140 64 l6 -12" stroke="#e0453a" stroke-width="3"/>', bg="#f6f1e6")
ART["fishing"] = svg(WATER(70) + '<rect x="0" y="62" width="60" height="10" fill="#a0724a"/>' + PERSON(30, 62, "#4a90d9", .9, 0) + '<path d="M38 36 L110 14" stroke="#8a5a33" stroke-width="2.5"/><path d="M110 14 L112 96" stroke="#555" stroke-width="1"/>'
                     + '<path d="M106 102 q8 -6 16 0 q-8 6 -16 0z M122 102 l6 -4 v8z" fill="#ff8f3d"/>', bg=SKY)
# ── 部首卡 ──
ART["r_water"] = svg(WATER(40, "#5cb8e6") + "".join(f'<path d="M{x} 20 q-6 10 0 14 q6 -4 0 -14z" fill="#3a9bd5"/>' for x in (50, 80, 110)), bg=SKY)
ART["r_hill"] = svg('<path d="M0 120 L0 90 Q30 40 70 60 Q100 20 130 54 Q150 70 160 64 L160 120 Z" fill="#b8865a"/><path d="M60 64 L78 50" stroke="#8e643f" stroke-width="3"/>' + PERSON(104, 42, "#e0703a", .7), bg=SKY)
ART["r_knife"] = svg('<path d="M30 76 L120 34 Q134 30 128 44 L42 86 Z" fill="#cfd8de" stroke="#7d8fa3" stroke-width="2"/><rect x="14" y="78" width="30" height="14" rx="4" fill="#8a5a33" transform="rotate(-25 29 85)"/>', bg="#f3f6f8")
ART["r_walk"] = svg('<path d="M0 104 Q80 80 160 104 L160 120 L0 120 Z" fill="#d9c7a6"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="8" fill="#8a7a66" transform="rotate(70 {x} {y})"/>' for x, y in [(26, 100), (46, 92), (70, 98), (92, 90), (116, 96)]) + PERSON(138, 92, "#4a90d9", .9, 1), bg=SKY)
