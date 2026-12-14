# 第十一課插畫（自製簡單插畫，SVG）。圖裡不放文字。共用第八～十課的畫圖工具與幾張圖。
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("art" + n, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", n, "art.py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A8, A9, A10 = _load("8"), _load("9"), _load("10")
svg, PERSON, GROUND, CLOUD = A8.svg, A8.PERSON, A8.GROUND, A8.CLOUD
FACE, BOWL, TREE, STARS = A10.FACE, A10.BOWL, A10.TREE, A10.STARS

ART = {k: A8.ART[k] for k in ["umbrella", "rabbit", "door"]}
ART.update({k: A9.ART[k] for k in ["sleep", "r_water"]})
ART.update({k: A10.ART[k] for k in ["dog", "cake", "r_door", "clock"]})

SKY = "#e6f3fb"; FLOOR = '<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/>'
GOLD, GOLD2 = "#f2c14e", "#c99a1c"

def GIRL(x, y, s=1, arms="down", c="#5aa0e0"):
    """愛麗絲：金色長髮、藍色洋裝、白圍裙；y 是腳底"""
    la = '<path d="M-7 -20 Q-12 -12 -11 -5" stroke="#f6d2b0" stroke-width="4" fill="none" stroke-linecap="round"/>'
    ra = '<path d="M7 -20 Q12 -12 11 -5" stroke="#f6d2b0" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if arms == "up": ra = '<path d="M7 -20 Q13 -28 12 -36" stroke="#f6d2b0" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if arms == "both": la = '<path d="M-7 -20 Q-13 -28 -12 -36" stroke="#f6d2b0" stroke-width="4" fill="none" stroke-linecap="round"/>'; ra = '<path d="M7 -20 Q13 -28 12 -36" stroke="#f6d2b0" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-5" y="-8" width="3.5" height="8" fill="#f6d2b0"/><rect x="1.5" y="-8" width="3.5" height="8" fill="#f6d2b0"/>'
            '<ellipse cx="-3.5" cy="0" rx="3.5" ry="1.6" fill="#333"/><ellipse cx="3.5" cy="0" rx="3.5" ry="1.6" fill="#333"/>'
            f'{la}{ra}<path d="M-11 -6 L-7 -24 L7 -24 L11 -6 Z" fill="{c}"/><path d="M-6 -7 L-4 -22 L4 -22 L6 -7 Z" fill="#fff"/>'
            '<path d="M-9 -30 Q-11 -14 -6 -20 M9 -30 Q11 -14 6 -20" stroke="#f2c14e" stroke-width="5" fill="none"/>'
            '<circle cx="0" cy="-31" r="7.5" fill="#f6d2b0"/><path d="M-8 -31 Q-8 -40 0 -40 Q8 -40 8 -31 Q4 -36 0 -35.5 Q-4 -36 -8 -31Z" fill="#f2c14e"/>'
            '<path d="M-7 -37 Q0 -42 7 -37" stroke="#222" stroke-width="2" fill="none"/>'
            '<circle cx="-2.6" cy="-30.5" r=".9" fill="#333"/><circle cx="2.6" cy="-30.5" r=".9" fill="#333"/><path d="M-2 -27.6 Q0 -26 2 -27.6" stroke="#b5533c" stroke-width=".9" fill="none"/></g>')
def BUNNY(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="-4" cy="-46" rx="3.5" ry="11" fill="#fff" stroke="#c9c9c9"/><ellipse cx="4" cy="-46" rx="3.5" ry="11" fill="#fff" stroke="#c9c9c9"/>'
            '<circle cx="0" cy="-30" r="9" fill="#fff" stroke="#c9c9c9"/><circle cx="-3" cy="-31" r="1.2" fill="#e0453a"/><circle cx="3" cy="-31" r="1.2" fill="#e0453a"/>'
            '<path d="M-9 -2 L-8 -21 L8 -21 L9 -2 Z" fill="#f2d14e"/><path d="M-8 -2 L-6 0 M8 -2 L6 0" stroke="#fff" stroke-width="3"/>'
            f'<circle cx="12" cy="-12" r="5" fill="{GOLD}" stroke="{GOLD2}"/><path d="M8 -14 L4 -18" stroke="{GOLD2}" stroke-width="1.5"/></g>')
def TABLE3(x, y, s=1, face=True):
    g = f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="-40" rx="34" ry="8" fill="#c97a3a"/><rect x="-34" y="-40" width="68" height="5" fill="#a85f2a"/>'
    g += '<path d="M-24 -35 L-30 0 M24 -35 L30 0 M0 -34 L0 2" stroke="#8a5a33" stroke-width="5" stroke-linecap="round"/>'
    if face: g += '<circle cx="-8" cy="-22" r="2.2" fill="#333"/><circle cx="8" cy="-22" r="2.2" fill="#333"/><path d="M-6 -16 Q0 -12 6 -16" stroke="#333" stroke-width="1.6" fill="none"/>'
    return g + "</g>"
def KEY(x, y, s=1, c=GOLD):
    return f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="0" r="9" fill="none" stroke="{c}" stroke-width="5"/><path d="M9 0 H40 M32 0 V8 M24 0 V7" stroke="{c}" stroke-width="5" stroke-linecap="round"/></g>'
def GLASS(x, y, c="#ff9a3c", s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-14 -40 L14 -40 L10 0 L-10 0 Z" fill="#eef6fb" stroke="#9aa6b2" stroke-width="2"/><path d="M-12 -28 L12 -28 L10 -2 L-10 -2 Z" fill="{c}"/></g>'
def CLOTH(x, y, c, kind="vest", s=1):
    if kind == "vest":
        b = f'<path d="M-24 -40 L-12 -46 Q0 -30 12 -46 L24 -40 L24 0 L-24 0 Z" fill="{c}"/><path d="M0 -32 V0" stroke="#fff" stroke-width="1.5"/>' + "".join(f'<circle cx="4" cy="{yy}" r="1.8" fill="#fff"/>' for yy in (-26, -16, -6))
    elif kind == "coat":
        b = f'<path d="M-24 -40 L-12 -46 Q0 -34 12 -46 L24 -40 L38 -6 L30 -2 L24 -20 L24 4 L-24 4 L-24 -20 L-30 -2 L-38 -6 Z" fill="{c}"/><path d="M0 -36 V4" stroke="#00000033" stroke-width="2"/>'
    else:
        b = f'<path d="M-24 -8 Q-24 -40 0 -40 Q24 -40 24 -8 Z" fill="{c}"/><rect x="-34" y="-10" width="68" height="8" rx="4" fill="{c}"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{b}</g>'

# ── 人物、課文 ──
ART["alice"] = svg(GROUND + GIRL(80, 104, 1.8, "up"), bg=SKY)
ART["table"] = svg(FLOOR + TABLE3(80, 100, 1.4) + KEY(66, 34, .45), bg="#f3ece0")
ART["pocketwatch"] = svg(f'<path d="M80 18 Q80 8 88 6" stroke="{GOLD2}" stroke-width="3" fill="none"/><circle cx="80" cy="64" r="40" fill="{GOLD}" stroke="{GOLD2}" stroke-width="4"/><circle cx="80" cy="64" r="32" fill="#fffbe8"/><circle cx="80" cy="22" r="5" fill="none" stroke="{GOLD2}" stroke-width="3"/>'
                         + "".join(f'<circle cx="{80 + 26 * __import__("math").cos(k * 0.5236):.1f}" cy="{64 + 26 * __import__("math").sin(k * 0.5236):.1f}" r="2" fill="#555"/>' for k in range(12))
                         + '<path d="M80 64 V44 M80 64 L96 70" stroke="#333" stroke-width="3" stroke-linecap="round"/>', bg="#fbf3e6")
ART["falling"] = svg(GROUND + TREE(60, 104, 1.6, "#5aa469") + "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="2.6" fill="#e8963c" transform="rotate({x % 60 - 30} {x} {y})"/>' for x, y in [(100, 40), (116, 62), (104, 82), (128, 96)])
                    + '<path d="M96 46 q10 10 4 20 M112 68 q8 8 0 16" stroke="#e8963c" stroke-width="1.5" fill="none" stroke-dasharray="3 3"/>', bg=SKY)
ART["hole"] = svg('<rect x="0" y="0" width="160" height="50" fill="#9ccc84"/><rect x="0" y="50" width="160" height="70" fill="#8a6a4a"/><ellipse cx="80" cy="54" rx="40" ry="10" fill="#2a1d12"/><path d="M40 54 Q60 120 80 120 Q100 120 120 54 Z" fill="#2a1d12"/>'
                  + GIRL(78, 96, .7, "both") + '<path d="M70 70 L74 60 M88 70 L84 60" stroke="#fff" stroke-width="1.5" opacity=".6"/>', bg=SKY)
ART["lock"] = svg('<rect x="40" y="10" width="80" height="104" fill="#c9b18f"/><rect x="48" y="18" width="64" height="40" fill="#b89c76"/><rect x="48" y="64" width="64" height="40" fill="#b89c76"/>'
                  + '<path d="M86 52 V44 Q86 34 96 34 Q106 34 106 44 V52" stroke="#7d8fa3" stroke-width="5" fill="none"/><rect x="82" y="52" width="28" height="22" rx="3" fill="#e8b93c" stroke="#b88a12" stroke-width="2"/><circle cx="96" cy="62" r="3" fill="#6e4b0e"/>', bg=SKY)
ART["key"] = svg(KEY(42, 60, 1.6), bg="#fbf6e2")
ART["spoon"] = svg(FLOOR + BOWL(70, 80, 1.4, "#fff") + '<ellipse cx="70" cy="80" rx="24" ry="4" fill="#f0c27a"/><g transform="rotate(-35 110 56)"><ellipse cx="110" cy="40" rx="9" ry="13" fill="#d5dde4" stroke="#9aa6b2" stroke-width="2"/><rect x="107" y="52" width="6" height="40" rx="3" fill="#d5dde4" stroke="#9aa6b2" stroke-width="1.5"/></g>', bg="#fbf3e6")
ART["juice"] = svg(FLOOR + GLASS(64, 100, "#ff9a3c", 1.5) + '<circle cx="110" cy="84" r="14" fill="#ff9a3c"/><path d="M110 70 q4 -6 10 -4" stroke="#5aa469" stroke-width="3" fill="none"/><circle cx="130" cy="92" r="9" fill="#f6c343"/>', bg="#fff3e6")
ART["milk"] = svg(FLOOR + GLASS(80, 100, "#ffffff", 1.5), bg="#e8f2fb")
ART["water"] = svg(FLOOR + GLASS(80, 100, "#cfe9f9", 1.5), bg="#f3f6f8")
ART["sign"] = svg('<rect x="20" y="20" width="120" height="70" rx="6" fill="#2e9b5c"/><rect x="26" y="26" width="108" height="58" rx="4" fill="none" stroke="#fff" stroke-width="2"/>'
                  + '<g transform="translate(66,78)" stroke="#fff" stroke-width="6" stroke-linecap="round" fill="none"><circle cx="0" cy="-36" r="5" fill="#fff" stroke="none"/><path d="M0 -28 L-4 -12 L8 0 M-4 -12 L-14 -2 M-1 -24 L10 -18 M-1 -24 L-12 -26"/></g>'
                  + '<path d="M96 56 H124 M114 46 L124 56 L114 66" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/><rect x="76" y="90" width="8" height="24" fill="#8d98a3"/>', bg=SKY)
ART["eager"] = svg(FLOOR + PERSON(56, 100, "#4a90d9", 1.4, 1, "up") + '<path d="M28 60 h-14 M30 70 h-18 M28 80 h-12" stroke="#7fb8d8" stroke-width="3" stroke-linecap="round"/>' + A10.ART["cake"].split('">', 1)[1].rsplit("</svg>", 1)[0].replace('<rect width="100%" height="100%" rx="10" fill="#fdf0f4"/>', "").replace('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/>', "").join(['<g transform="translate(70,30) scale(.55)">', "</g>"]), bg="#fdf3e0")
ART["pocket"] = svg(CLOTH(80, 104, "#4a7fb8", "coat", 1.6) + '<rect x="50" y="76" width="22" height="18" rx="3" fill="#3a6a9e" stroke="#fff" stroke-dasharray="3 2"/><rect x="88" y="76" width="22" height="18" rx="3" fill="#3a6a9e" stroke="#fff" stroke-dasharray="3 2"/>' + KEY(94, 72, .35), bg=SKY)
ART["vest"] = svg(CLOTH(80, 104, "#f2d14e", "vest", 1.7), bg=SKY)
ART["coat"] = svg(CLOTH(80, 104, "#c0392b", "coat", 1.5), bg=SKY)
ART["hat"] = svg(CLOTH(80, 90, "#3a7bd5", "hat", 1.4), bg=SKY)
ART["schoolbag"] = svg('<rect x="44" y="30" width="72" height="76" rx="14" fill="#e0453a"/><rect x="52" y="60" width="56" height="34" rx="6" fill="#c0392b"/><path d="M60 30 Q60 14 80 14 Q100 14 100 30" stroke="#8a2a20" stroke-width="5" fill="none"/>', bg=SKY)
ART["shoe"] = svg(FLOOR + '<path d="M30 96 L30 66 Q30 56 44 58 L60 66 Q100 70 120 84 Q132 90 130 96 Z" fill="#7fa6c9"/><rect x="28" y="92" width="104" height="8" rx="3" fill="#fff"/>', bg=SKY)
ART["box"] = svg(FLOOR + '<rect x="40" y="56" width="80" height="44" fill="#f08cc0"/><rect x="34" y="46" width="92" height="14" rx="3" fill="#e0609e"/><rect x="74" y="46" width="12" height="54" fill="#ffcf3d"/>', bg="#fdf0f4")
ART["cup"] = svg(FLOOR + '<path d="M50 50 H104 L98 100 H56 Z" fill="#fff" stroke="#9aa6b2" stroke-width="2"/><path d="M104 60 Q126 62 120 80 Q116 90 100 88" stroke="#9aa6b2" stroke-width="4" fill="none"/>', bg="#f3f6f8")
ART["bowl"] = svg(FLOOR + BOWL(80, 76, 2.0, "#fff"), bg="#f3f6f8")
ART["handfan"] = svg('<g transform="translate(80,96)">' + "".join(f'<path d="M0 0 L{60 * __import__("math").cos(a):.1f} {-60 * __import__("math").sin(a):.1f}" stroke="#8a5a33" stroke-width="2"/>' for a in [x * 0.1745 for x in range(3, 16)])
                     + '<path d="M0 0 L-55 -26 A60 60 0 0 1 55 -26 Z" fill="#f08cc0" opacity=".85"/><path d="M-40 -18 A44 44 0 0 1 40 -18" stroke="#fff" stroke-width="2" fill="none"/><rect x="-3" y="-2" width="6" height="20" fill="#8a5a33"/></g>', bg="#fdf3e0")
ART["pencil"] = svg('<g transform="rotate(-30 80 60)"><rect x="20" y="52" width="100" height="16" fill="#ffcf3d"/><polygon points="120,52 140,60 120,68" fill="#f6d2b0"/><polygon points="134,58 140,60 134,62" fill="#333"/><rect x="12" y="52" width="10" height="16" fill="#f08cc0"/></g>', bg=SKY)
ART["cry"] = svg(FACE(80, 62, 36, 0).replace('<path d="M-6 16.2 Q0 22.3 6 16.2"', '<path d="M-8 22 Q0 14 8 22"') + '<path d="M66 66 q-4 12 0 18 q4 -6 0 -18z M94 66 q-4 12 0 18 q4 -6 0 -18z" fill="#5cb8e6"/>', bg="#e8f2fb")
ART["sing"] = svg(GROUND + PERSON(70, 104, "#e0703a", 1.6, 0, "up") + A9.NOTE(110, 40, "#3a4654", 1.2) + A9.NOTE(126, 60, "#e0453a", 1.0), bg=SKY)
ART["giant"] = svg('<rect x="0" y="104" width="160" height="16" fill="#d9c7a6"/>' + A8.ART["door"].split('">', 1)[1].rsplit("</svg>", 1)[0].replace('<rect width="100%" height="100%" rx="10" fill="#eef6fb"/>', "").join(['<g transform="translate(100,64) scale(.3)">', "</g>"]) + GIRL(60, 116, 3.0), bg="#f3ece0")
ART["tiny"] = svg('<rect x="0" y="104" width="160" height="16" fill="#d9c7a6"/>' + TABLE3(80, 104, 1.8, False) + GIRL(110, 104, .5), bg="#f3ece0")
ART["late"] = svg(GROUND + '<g transform="translate(116,30) scale(.32)">' + A10.ART["clock"].split('">', 1)[1].rsplit("</svg>", 1)[0].replace('<rect width="100%" height="100%" rx="10" fill="#f3f6f8"/>', "") + '</g>'
                  + A8.RUNNER(60, "#4a90d9") + '<path d="M30 60 h-14 M34 70 h-20 M30 80 h-12" stroke="#7fb8d8" stroke-width="3" stroke-linecap="round"/>', bg=SKY)
ART["cat"] = svg(GROUND + '<g transform="translate(80,100)"><ellipse cx="0" cy="-16" rx="22" ry="16" fill="#f2a65a"/><circle cx="0" cy="-40" r="14" fill="#f2a65a"/><polygon points="-12,-48 -10,-62 -2,-52" fill="#f2a65a"/><polygon points="12,-48 10,-62 2,-52" fill="#f2a65a"/>'
                 + '<circle cx="-5" cy="-42" r="2" fill="#333"/><circle cx="5" cy="-42" r="2" fill="#333"/><path d="M-3 -35 q3 2 6 0" stroke="#333" fill="none"/><path d="M22 -14 q16 -6 12 -24" stroke="#f2a65a" stroke-width="5" fill="none" stroke-linecap="round"/></g>', bg=SKY)
ART["lookaround"] = svg(GROUND + PERSON(80, 104, "#9b6bd3", 1.7, 2) + '<path d="M46 34 q-12 6 -14 18 M114 34 q12 6 14 18" stroke="#7fb8d8" stroke-width="3" fill="none"/><polygon points="30,52 28,42 38,46" fill="#7fb8d8"/><polygon points="130,52 132,42 122,46" fill="#7fb8d8"/>', bg=SKY)
ART["doubt"] = svg(GROUND + PERSON(64, 104, "#5aa469", 1.7, 1) + '<path d="M104 26 q0 -14 12 -14 q12 0 12 12 q0 8 -10 12 v8" stroke="#e0453a" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="118" cy="58" r="3.5" fill="#e0453a"/>', bg=SKY)
# ── 背景知識 ──
ART["bg1"] = svg('<rect width="366" height="120" fill="#e6f3fb"/><rect x="0" y="78" width="366" height="42" fill="#9ccc84"/>' + TREE(50, 82, 2.0, "#5aa469")
                 + GIRL(96, 100, 1.2) + BUNNY(170, 100, 1.2) + '<path d="M150 88 h-14" stroke="#7fb8d8" stroke-width="3"/>'
                 + '<ellipse cx="270" cy="96" rx="40" ry="10" fill="#2a1d12"/><path d="M230 96 Q250 120 270 120 Q290 120 310 96 Z" fill="#2a1d12"/>'
                 + '<path d="M196 80 Q236 60 262 92" stroke="#e0453a" stroke-width="2" stroke-dasharray="4 3" fill="none"/>', vb="0 0 366 120", bg=None)
ART["bg2"] = svg('<rect width="366" height="120" fill="#7a2f3f"/><rect x="0" y="96" width="366" height="24" fill="#a0724a"/>'
                 + '<path d="M0 0 Q30 60 0 120 Z M366 0 Q336 60 366 120 Z" fill="#b23a48"/><path d="M0 0 H366 V14 Q183 30 0 14 Z" fill="#b23a48"/>'
                 + GIRL(110, 100, 1.3, "up") + '<g transform="translate(168,0)">' + A8.ART["door"].split('">', 1)[1].rsplit("</svg>", 1)[0].replace('<rect width="100%" height="100%" rx="10" fill="#eef6fb"/>', "").replace('<rect x="0" y="104" width="160" height="16" fill="#d9cdb6"/>', "").join(['<g transform="translate(0,30) scale(.6)">', "</g>"]) + '</g>'
                 + TABLE3(270, 100, 1.0) + '<path d="M130 34 Q150 20 170 30" stroke="#fff" stroke-width="2" fill="none"/>', vb="0 0 366 120", bg=None)
# ── 部首卡 ──
ART["r_dish"] = svg(FLOOR + BOWL(56, 80, 1.3, "#fff") + '<path d="M96 92 h44 l-4 8 h-36 z" fill="#fff" stroke="#9aa6b2" stroke-width="2"/><ellipse cx="118" cy="92" rx="22" ry="4" fill="#eee" stroke="#9aa6b2"/>', bg="#f3f6f8")
ART["r_cloth"] = svg(CLOTH(80, 104, "#9b6bd3", "coat", 1.5), bg=SKY)
ART["r_body"] = svg(GROUND + PERSON(80, 104, "#e0703a", 2.0, 0, "up") + '<path d="M96 70 q14 -2 18 8" stroke="#e0453a" stroke-width="2" fill="none" stroke-dasharray="3 3"/>', bg=SKY)
