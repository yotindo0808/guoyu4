# 第十二課插畫（自製簡單插畫，SVG）。圖裡不放文字。共用第八～十一課的畫圖工具與幾張圖。
import importlib.util, os, math
def _load(n):
    s = importlib.util.spec_from_file_location("art" + n, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", n, "art.py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A8, A9, A10, A11 = _load("8"), _load("9"), _load("10"), _load("11")
svg, PERSON, GROUND = A8.svg, A8.PERSON, A8.GROUND
FACE, TREE = A10.FACE, A10.TREE

ART = {k: A8.ART[k] for k in ["heart", "coins"]}
ART.update({k: A9.ART[k] for k in ["sleep", "car"]})
ART.update({k: A10.ART[k] for k in ["clock", "rock", "thief", "dog", "cake"]})
ART.update({k: A11.ART[k] for k in ["schoolbag", "pencil", "shoe", "coat", "hat", "cry"]})

SKY = "#e6f3fb"; FLOOR = '<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/>'
SHOP = "#f3ece0"; LEATHER = "#a8683a"

def inner(name, src):
    """取出別張圖的內容（去掉背景框），方便縮放放進新圖"""
    b = src.split('">', 1)[1].rsplit("</svg>", 1)[0]
    return b.split("/>", 1)[1] if b.startswith("<rect width=\"100%\"") else b

def OLDMAN(x, y, s=1, arms="down", c="#7a5c3e"):
    """老鞋匠：白髮、白鬍子、皮圍裙"""
    p = PERSON(x, y, c, s, 0, arms)
    p = p.replace(f'fill="{A8.HAIR[0]}"', 'fill="#e8e8e8"')
    return p + f'<g transform="translate({x},{y + 13 * s:.1f}) scale({s})"><path d="M-5 -29 Q0 -22 5 -29 Q4 -25 0 -24 Q-4 -25 -5 -29Z" fill="#f0f0f0"/><rect x="-6" y="-20" width="12" height="12" rx="2" fill="{LEATHER}"/></g>'
def OLDWOMAN(x, y, s=1, arms="down", c="#c0587a"):
    p = PERSON(x, y, c, s, 1, arms).replace(f'fill="{A8.HAIR[1]}"', 'fill="#d9d9d9"')
    return p + f'<g transform="translate({x},{y + 13 * s:.1f}) scale({s})"><circle cx="0" cy="-42" r="4" fill="#d9d9d9"/></g>'
def ELF(x, y, s=1, c="#5aa469", clothes=False, arms="down"):
    """小精靈：尖耳、尖帽；clothes=False 時衣服有補丁、光腳"""
    body = "#8a7a66" if not clothes else c
    shoe = "" if not clothes else '<ellipse cx="-3.5" cy="0" rx="4" ry="2" fill="#c0392b"/><ellipse cx="3.5" cy="0" rx="4" ry="2" fill="#c0392b"/>'
    la = '<path d="M-6 -16 Q-10 -10 -9 -5" stroke="#f6d2b0" stroke-width="3" fill="none" stroke-linecap="round"/>'
    ra = '<path d="M6 -16 Q10 -10 9 -5" stroke="#f6d2b0" stroke-width="3" fill="none" stroke-linecap="round"/>'
    if arms == "up": la = '<path d="M-6 -16 Q-11 -22 -10 -28" stroke="#f6d2b0" stroke-width="3" fill="none" stroke-linecap="round"/>'; ra = '<path d="M6 -16 Q11 -22 10 -28" stroke="#f6d2b0" stroke-width="3" fill="none" stroke-linecap="round"/>'
    patch = '' if clothes else '<rect x="-4" y="-14" width="4" height="4" fill="#c9b18f"/><path d="M2 -8 l3 2" stroke="#5a4a3a"/>'
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-4" y="-6" width="3" height="6" fill="#f6d2b0"/><rect x="1" y="-6" width="3" height="6" fill="#f6d2b0"/>{shoe}'
            f'{la}{ra}<path d="M-7 -5 L-6 -18 L6 -18 L7 -5 Z" fill="{body}"/>{patch}'
            '<polygon points="-8,-27 -13,-30 -7,-23" fill="#f6d2b0"/><polygon points="8,-27 13,-30 7,-23" fill="#f6d2b0"/>'
            '<circle cx="0" cy="-25" r="6.5" fill="#f6d2b0"/><circle cx="-2.2" cy="-25" r=".8" fill="#333"/><circle cx="2.2" cy="-25" r=".8" fill="#333"/>'
            '<path d="M-2 -22.4 Q0 -21 2 -22.4" stroke="#b5533c" stroke-width=".8" fill="none"/>'
            f'<path d="M-7 -28 Q0 -44 6 -46 Q4 -36 7 -28 Z" fill="{c if clothes else "#c0392b"}"/></g>')
def HAMMER(x, y, s=1, rot=-30):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-3" y="-4" width="6" height="40" rx="2" fill="#a0724a"/><rect x="-14" y="-12" width="28" height="12" rx="2" fill="#8d98a3"/></g>'
def BELL(x, y, s=1, c="#e8b93c"):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-22 10 Q-20 -26 0 -28 Q20 -26 22 10 Z" fill="{c}"/><rect x="-26" y="8" width="52" height="6" rx="3" fill="#c99a1c"/><circle cx="0" cy="18" r="5" fill="#c99a1c"/><rect x="-3" y="-34" width="6" height="8" fill="#c99a1c"/></g>'
def STOREFRONT(roof="#c0392b", goods=""):
    return ('<rect x="20" y="40" width="120" height="64" fill="#f6e3c4"/><path d="M14 40 L30 20 H130 L146 40 Z" fill="' + roof + '"/>'
            + "".join(f'<rect x="{x}" y="34" width="16" height="8" fill="#fff" opacity=".55"/>' for x in (22, 54, 86, 118))
            + '<rect x="30" y="54" width="56" height="40" fill="#bfe0f5" stroke="#8a5a33" stroke-width="3"/><rect x="98" y="54" width="30" height="50" fill="#8a5a33"/>' + goods)

# ── 生字卡與語詞 ──
ART["couple"] = svg(FLOOR + OLDMAN(58, 88, 1.6) + OLDWOMAN(104, 88, 1.6) + '<path d="M78 50 q3 -5 6 0 q3 -5 6 0 q-6 8 -6 8 q0 0 -6 -8z" fill="#e0453a"/>', bg=SHOP)
ART["patient"] = svg(FLOOR + PERSON(56, 88, "#4a90d9", 1.6, 1) + PERSON(108, 92, "#f2c14e", 1.2, 2) + '<rect x="94" y="74" width="28" height="18" fill="#fff" stroke="#9aa6b2"/><path d="M98 80 h18 M98 86 h12" stroke="#9aa6b2"/><circle cx="76" cy="40" r="3" fill="#7fb8d8"/><circle cx="84" cy="34" r="4" fill="#7fb8d8"/>', bg="#fdf3e0")
ART["leather"] = svg(f'<path d="M30 30 Q50 18 80 26 Q112 16 132 32 Q144 60 130 92 Q100 104 80 96 Q50 106 30 92 Q18 60 30 30Z" fill="{LEATHER}"/><path d="M40 40 Q60 32 80 36 Q104 30 122 42 Q130 62 120 84 Q96 92 80 86 Q56 94 40 84 Q32 62 40 40Z" fill="none" stroke="#7a4a2a" stroke-dasharray="4 3" stroke-width="2"/>', bg=SHOP)
ART["double"] = svg(FLOOR + "".join(f'<circle cx="{x}" cy="80" r="9" fill="#f08cc0"/>' for x in (34, 54)) + '<path d="M70 70 L86 70 M80 64 L86 70 L80 76" stroke="#7d8fa3" stroke-width="4" fill="none"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#f08cc0"/>' for x, y in [(104, 80), (124, 80), (104, 60), (124, 60)]), bg="#fdf0f4")
ART["riddle"] = svg(f'<rect x="30" y="20" width="100" height="80" rx="10" fill="#9b6bd3"/>' + '<path d="M66 46 q0 -14 14 -14 q14 0 14 12 q0 9 -12 13 v9" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="82" cy="84" r="4.5" fill="#fff"/>', bg="#f1ebfa")
ART["elf"] = svg(FLOOR + ELF(56, 104, 2.0) + ELF(108, 104, 1.9, "#3a7bd5"), bg=SHOP)
ART["amazed"] = svg(GROUND + PERSON(50, 92, "#e0703a", 1.5, 0, "wave") + PERSON(110, 92, "#4a90d9", 1.5, 2, "up") + '<path d="M72 20 l4 10 l10 2 l-8 6 l2 10 l-8 -6 l-8 6 l2 -10 l-8 -6 l10 -2z" fill="#ffcf3d"/>', bg=SKY)
ART["foot"] = svg(GROUND + PERSON(66, 88, "#3a7bd5", 1.6, 0, "up") + '<circle cx="112" cy="94" r="12" fill="#fff" stroke="#333" stroke-width="2"/><polygon points="112,89 117,92.5 115,98 109,98 107,92.5" fill="#333"/>', bg=SKY)
ART["dance"] = svg(GROUND + PERSON(80, 84, "#f08cc0", 1.8, 1, "up").replace('Q-12 -12 -11 -5', 'Q-14 -28 -13 -34') + A9.NOTE(124, 40, "#3a4654", 1) + A9.NOTE(30, 50, "#e0453a", .9), bg=SKY)
ART["jump"] = svg(GROUND + '<ellipse cx="80" cy="108" rx="16" ry="3" fill="#00000022"/>' + PERSON(80, 64, "#5aa469", 1.6, 2, "up") + '<path d="M60 90 q-6 6 -2 12 M100 90 q6 6 2 12" stroke="#7fb8d8" stroke-width="2" fill="none"/>', bg=SKY)
ART["indoor"] = svg('<rect x="0" y="0" width="160" height="120" fill="#f6e9d6"/><rect x="0" y="96" width="160" height="24" fill="#c9a77a"/><rect x="20" y="20" width="50" height="40" fill="#bfe0f5" stroke="#8a5a33" stroke-width="4"/><path d="M45 20 V60 M20 40 H70" stroke="#8a5a33" stroke-width="3"/>' + '<path d="M24 26 l4 6 M34 24 l4 6 M54 28 l4 6" stroke="#5cb8e6" stroke-width="2"/>' + PERSON(110, 86, "#e0703a", 1.5, 0), bg=None)
ART["market"] = svg(GROUND + '<rect x="20" y="64" width="120" height="40" fill="#c97a3a"/><path d="M14 30 H146 L136 50 H24 Z" fill="#e0453a"/><path d="M14 30 H146" stroke="#fff" stroke-width="3" stroke-dasharray="12 12"/>' + "".join(f'<circle cx="{x}" cy="60" r="8" fill="{c}"/>' for x, c in [(34, "#5aa469"), (50, "#5aa469"), (70, "#e0453a"), (86, "#e0453a"), (106, "#f2a65a"), (122, "#f2a65a")]) + PERSON(80, 90, "#4a90d9", 1.0, 2, "wave"), bg=SKY)
ART["garden"] = svg('<rect x="0" y="80" width="160" height="40" fill="#8a6a4a"/>' + "".join(f'<path d="M{x} 82 q-6 -14 0 -22 q6 8 0 22" fill="#5aa469"/>' for x in (24, 52, 80, 108, 136)) + PERSON(130, 64, "#e0703a", 1.2, 0), bg=SKY)
ART["washveg"] = svg('<rect x="30" y="66" width="100" height="40" rx="6" fill="#d5dde4" stroke="#9aa6b2" stroke-width="3"/><rect x="36" y="72" width="88" height="22" fill="#cfe9f9"/><path d="M110 30 v20 q0 6 -6 6" stroke="#9aa6b2" stroke-width="5" fill="none"/><path d="M104 60 v8" stroke="#5cb8e6" stroke-width="3"/>' + '<circle cx="64" cy="76" r="9" fill="#5aa469"/><circle cx="82" cy="78" r="8" fill="#e0453a"/>', bg="#f3f6f8")
ART["knock"] = svg(GROUND + '<rect x="92" y="14" width="50" height="90" fill="#a0724a"/><circle cx="102" cy="62" r="3" fill="#e8b93c"/>' + PERSON(58, 90, "#5aa469", 1.6, 1, "up") + '<path d="M86 30 q6 4 0 8 M90 26 q10 8 0 16" stroke="#e0453a" stroke-width="2" fill="none"/>', bg=SKY)
ART["closedoor"] = svg(GROUND + '<rect x="60" y="14" width="56" height="90" fill="#a0724a"/><circle cx="70" cy="62" r="3" fill="#e8b93c"/>' + PERSON(40, 90, "#9b6bd3", 1.4, 2, "wave"), bg=SKY)
ART["window"] = svg('<rect x="34" y="18" width="92" height="80" fill="#bfe3f7" stroke="#8a5a33" stroke-width="5"/><path d="M80 18 V98 M34 58 H126" stroke="#8a5a33" stroke-width="4"/>' + A8.CLOUD(50, 34, "#fff", .5) + '<rect x="28" y="96" width="104" height="8" fill="#8a5a33"/>', bg="#f6e9d6")
ART["hammer"] = svg(HAMMER(80, 40, 2.0, -30), bg=SHOP)
ART["scissors"] = svg('<g transform="translate(80,60) rotate(-20)"><circle cx="-26" cy="14" r="11" fill="none" stroke="#e0453a" stroke-width="5"/><circle cx="-26" cy="-14" r="11" fill="none" stroke="#e0453a" stroke-width="5"/><path d="M-16 8 L44 -8 M-16 -8 L44 8" stroke="#8d98a3" stroke-width="6" stroke-linecap="round"/></g>', bg=SKY)
ART["read"] = svg(FLOOR + PERSON(80, 82, "#4a90d9", 1.6, 1) + '<path d="M64 70 L80 74 L96 70 L96 86 L80 90 L64 86 Z" fill="#fff" stroke="#3a7bd5" stroke-width="2"/><path d="M80 74 V90" stroke="#3a7bd5"/>', bg="#fdf3e0")
ART["walk"] = svg(GROUND + PERSON(80, 88, "#5aa469", 1.6, 0) + '<path d="M50 104 h-10 M56 98 h-14" stroke="#7fb8d8" stroke-width="2"/>', bg=SKY)
ART["shoeshop"] = svg(GROUND + STOREFRONT("#c0392b", inner("shoe", A11.ART["shoe"]).join(['<g transform="translate(32,60) scale(.32)">', "</g>"]) + inner("shoe", A11.ART["shoe"]).join(['<g transform="translate(56,64) scale(.25)">', "</g>"])) + PERSON(148, 90, "#4a90d9", .9, 2) + PERSON(10, 90, "#f2c14e", .9, 1), bg=SKY)
ART["bakery"] = svg(GROUND + STOREFRONT("#e8963c", '<ellipse cx="46" cy="84" rx="10" ry="6" fill="#d9a04a"/><ellipse cx="68" cy="84" rx="10" ry="6" fill="#d9a04a"/>'), bg=SKY)
ART["bookshop"] = svg(GROUND + STOREFRONT("#3a7bd5", "".join(f'<rect x="{x}" y="70" width="8" height="22" fill="{c}"/>' for x, c in [(36, "#e0453a"), (46, "#5aa469"), (56, "#f2c14e"), (66, "#9b6bd3"), (76, "#e0703a")])), bg=SKY)
ART["paper"] = svg('<rect x="44" y="18" width="72" height="88" fill="#fff" stroke="#9aa6b2" stroke-width="2"/><path d="M54 36 h52 M54 50 h52 M54 64 h40" stroke="#c9d3dc" stroke-width="3"/>', bg=SKY)
ART["happy"] = svg(FACE(80, 62, 36, 1) + '<path d="M60 70 Q80 92 100 70" stroke="#b5533c" stroke-width="3" fill="#fff"/>', bg="#fff3e6")
ART["angry"] = svg(FACE(80, 62, 36, 2).replace('Q0 24.8 6 16.2', 'Q0 12 6 16.2') + '<path d="M60 52 l12 4 M100 52 l-12 4" stroke="#333" stroke-width="3"/><path d="M118 26 l6 6 M124 26 l-6 6" stroke="#e0453a" stroke-width="3"/>', bg="#fde8e6")
ART["think"] = svg(GROUND + PERSON(60, 88, "#9b6bd3", 1.6, 1) + '<circle cx="86" cy="44" r="3" fill="#c9d3dc"/><circle cx="96" cy="34" r="5" fill="#c9d3dc"/>' + A8.CLOUD(104, 14, "#e3e9ee", .8) + '<path d="M118 22 q0 -7 6 -7 q6 0 6 6 q0 4 -5 6 v3" stroke="#9b6bd3" stroke-width="3" fill="none"/>', bg=SKY)
ART["bell"] = svg(BELL(80, 58, 1.6) + '<path d="M30 46 q-8 12 0 24 M20 40 q-12 18 0 36 M130 46 q8 12 0 24 M140 40 q12 18 0 36" stroke="#e8b93c" stroke-width="3" fill="none"/>', bg="#fdf3e0")
ART["hand5"] = svg('<g transform="translate(80,100)" fill="#f6d2b0" stroke="#d9a77a" stroke-width="2"><rect x="-22" y="-40" width="44" height="40" rx="12"/>' + "".join(f'<rect x="{x}" y="{y}" width="10" height="{h}" rx="5"/>' for x, y, h in [(-22, -74, 38), (-10, -82, 46), (2, -80, 44), (14, -70, 36)]) + '<rect x="-40" y="-40" width="10" height="30" rx="5" transform="rotate(-30 -35 -25)"/></g>', bg=SKY)
ART["gift"] = svg(FLOOR + inner("coat", A11.ART["coat"]).join(['<g transform="translate(14,30) scale(.5)">', "</g>"]) + inner("shoe", A11.ART["shoe"]).join(['<g transform="translate(78,46) scale(.45)">', "</g>"]) + '<path d="M70 40 q4 -6 8 0 q4 -6 8 0 q-8 10 -8 10 q0 0 -8 -10z" fill="#e0453a"/>', bg="#fdf0f4")
# ── 背景知識 ──
ART["bg1"] = svg('<rect width="366" height="120" fill="#f6e9d6"/>' + "".join(f'<g transform="translate({40 + i * 64},16)"><rect width="46" height="64" rx="3" fill="{c}"/><rect x="6" y="8" width="34" height="18" fill="#fff" opacity=".7"/><rect x="0" y="0" width="6" height="64" fill="#00000022"/></g>' for i, c in enumerate(["#c0392b", "#3a7bd5", "#5aa469", "#9b6bd3", "#e8963c"]))
                 + '<rect x="0" y="80" width="366" height="40" fill="#c9a77a"/>' + ELF(300, 110, 1.4) + PERSON(70, 98, "#4a90d9", 1.0, 2), vb="0 0 366 120", bg=None)
ART["bg2"] = svg(f'<rect width="366" height="120" fill="{SHOP}"/><rect x="0" y="96" width="366" height="24" fill="#c9a77a"/><rect x="120" y="70" width="140" height="10" fill="#8a5a33"/><rect x="130" y="80" width="8" height="20" fill="#8a5a33"/><rect x="242" y="80" width="8" height="20" fill="#8a5a33"/>'
                 + f'<path d="M140 64 Q150 56 166 60 Q180 56 186 64 Z" fill="{LEATHER}"/>' + inner("scissors", ART["scissors"]).join(['<g transform="translate(186,40) scale(.3)">', "</g>"]) + HAMMER(234, 54, .9, -60)
                 + OLDMAN(80, 82, 1.4, "up"), vb="0 0 366 120", bg=None)
# ── 部首卡 ──
ART["r_foot"] = svg(GROUND + '<path d="M60 104 Q56 80 64 60 Q70 46 82 50 Q92 56 90 72 L96 96 Q100 104 88 104 Z" fill="#f6d2b0" stroke="#d9a77a" stroke-width="2"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#f6d2b0" stroke="#d9a77a"/>' for x, y in [(98, 98), (100, 90), (99, 83)]), bg=SKY)
ART["r_metal"] = svg(BELL(52, 60, 1.0, "#e8b93c") + HAMMER(110, 40, 1.3, -20), bg="#f3f6f8")
ART["r_shell"] = svg('<g transform="translate(80,64)"><path d="M0 -40 Q40 -36 44 10 Q20 30 0 30 Q-20 30 -44 10 Q-40 -36 0 -40Z" fill="#f6c7a8" stroke="#d98b6a" stroke-width="3"/>' + "".join(f'<path d="M0 -36 L{x} 26" stroke="#d98b6a" stroke-width="2"/>' for x in (-30, -15, 0, 15, 30)) + '</g>', bg="#fdf3e0")
ART["r_hit"] = svg('<g transform="translate(70,40) rotate(-35)"><rect x="-4" y="0" width="8" height="64" rx="3" fill="#a0724a"/></g><path d="M64 96 h50" stroke="#8a5a33" stroke-width="10" stroke-linecap="round"/><path d="M100 80 l6 -8 M110 84 l10 -4 M90 78 l0 -10" stroke="#e0453a" stroke-width="3"/>' + '<circle cx="54" cy="44" r="10" fill="#f6d2b0" stroke="#d9a77a" stroke-width="2"/>', bg=SKY)
# 義賣：攤位上擺著物品，紅色愛心布條，旁邊有捐款箱
ART["charity"] = svg(GROUND + '<rect x="20" y="66" width="104" height="38" fill="#c97a3a"/><rect x="20" y="62" width="104" height="6" fill="#a85f2a"/>'
                     + '<rect x="18" y="14" width="108" height="22" rx="4" fill="#e0453a"/><path d="M66 20 q3 -5 6 0 q3 -5 6 0 q-6 8 -6 8 q0 0 -6 -8z" fill="#fff"/>'
                     + '<rect x="22" y="36" width="4" height="30" fill="#8a5a33"/><rect x="118" y="36" width="4" height="30" fill="#8a5a33"/>'
                     + '<rect x="32" y="50" width="16" height="12" fill="#5aa469"/><circle cx="62" cy="56" r="6" fill="#f2c14e"/><rect x="74" y="48" width="12" height="14" fill="#3a7bd5"/><path d="M96 62 l6 -12 l6 12z" fill="#f08cc0"/>'
                     + '<rect x="132" y="80" width="20" height="24" fill="#fff" stroke="#e0453a" stroke-width="2"/><rect x="137" y="83" width="10" height="3" fill="#333"/><path d="M137 92 q2 -3 4 0 q2 -3 4 0 q-4 5 -4 5 q0 0 -4 -5z" fill="#e0453a"/>'
                     + PERSON(70, 92, "#4a90d9", .9, 1, "wave"), bg=SKY)
