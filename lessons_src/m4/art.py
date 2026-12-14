# 學習地圖四插畫（自製簡單插畫，SVG）。圖裡不放文字。共用前面幾課的畫圖工具。
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("art" + n, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", n, "art.py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A8, A10, A11, A12 = _load("8"), _load("10"), _load("11"), _load("12")
svg, PERSON, GROUND = A8.svg, A8.PERSON, A8.GROUND

ART = {"magician": A8.ART["magician"], "cake": A10.ART["cake"], "dog": A10.ART["dog"], "couple": A12.ART["couple"]}
SKY = "#e6f3fb"; ANCIENT = "#f4ead6"

BUN_T = '<path d="M30 60 Q30 22 80 22 Q130 22 130 60 Z" fill="#e8a64a"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="2.4" ry="1.4" fill="#fff6d6"/>' for x, y in [(60, 36), (80, 30), (100, 38), (70, 48), (94, 50)])
BUN_B = '<path d="M30 90 H130 Q130 106 80 106 Q30 106 30 90 Z" fill="#e8a64a"/>'
MEAT = '<rect x="26" y="74" width="108" height="14" rx="7" fill="#8a4a2a"/>'
LETTUCE = '<path d="M24 70 q8 -8 16 0 q8 -8 16 0 q8 -8 16 0 q8 -8 16 0 q8 -8 16 0 q8 -8 16 0 q8 -8 16 0 v4 H24 Z" fill="#5aa469"/>'
DASH = lambda y: f'<rect x="30" y="{y}" width="100" height="12" rx="6" fill="none" stroke="#c9b18f" stroke-dasharray="5 4" stroke-width="2"/>'
ART["burger1"] = svg(BUN_T.replace('Z"', 'Z" transform="translate(0,6)"') + DASH(68) + BUN_B, bg="#fff6e8")
ART["burger2"] = svg(BUN_T.replace('Z"', 'Z" transform="translate(0,6)"') + MEAT.replace('y="74"', 'y="70"') + BUN_B, bg="#fff6e8")
ART["burger3"] = svg(BUN_T + LETTUCE.replace("M24 70", "M24 62").replace("v4 H24", "v6 H24") + MEAT + BUN_B, bg="#fff6e8")

def KID(x, y, s=1, girl=False, arms="down", c=None):
    c = c or ("#f08cc0" if girl else "#3a7bd5")
    p = PERSON(x, y, c, s, 1 if girl else 2, arms)
    if girl: p += f'<g transform="translate({x},{y + 13 * s:.1f}) scale({s})"><circle cx="-8" cy="-36" r="3.2" fill="{A8.HAIR[1]}"/><circle cx="8" cy="-36" r="3.2" fill="{A8.HAIR[1]}"/></g>'
    return p
def WANG(x, y, s=1, arms="down"):
    """王羲之：古代長袍、髮髻、長鬍子"""
    la = '<path d="M-8 -20 Q-14 -10 -12 -2" stroke="#5b7fa6" stroke-width="6" fill="none" stroke-linecap="round"/>'
    ra = la.replace("M-8", "M8").replace("Q-14", "Q14").replace("-12 -2", "12 -2")
    if arms == "brush": ra = '<path d="M8 -20 Q18 -18 20 -10" stroke="#5b7fa6" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M20 -10 L28 -24" stroke="#8a5a33" stroke-width="2.5"/><path d="M19 -8 l2 -4" stroke="#222" stroke-width="3"/>'
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-12 0 L-9 -24 L9 -24 L12 0 Z" fill="#5b7fa6"/><path d="M0 -24 L-5 -8 M0 -24 L5 -8" stroke="#fff" stroke-width="1.5"/>{la}{ra}'
            '<circle cx="0" cy="-31" r="7.5" fill="#f6d2b0"/><path d="M-7.5 -32 Q-7 -40 0 -40 Q7 -40 7.5 -32 Q3 -36 0 -35.5 Q-3 -36 -7.5 -32Z" fill="#2d2d2d"/><circle cx="0" cy="-42" r="3.5" fill="#2d2d2d"/><rect x="-1" y="-48" width="2" height="8" fill="#c99a1c"/>'
            '<circle cx="-2.6" cy="-31" r=".9" fill="#333"/><circle cx="2.6" cy="-31" r=".9" fill="#333"/><path d="M-3 -27 Q0 -16 3 -27" fill="#2d2d2d"/></g>')
POND = lambda c="#2a2a33", cx=80, rx=58: f'<ellipse cx="{cx}" cy="96" rx="{rx}" ry="16" fill="{c}"/><ellipse cx="{cx}" cy="96" rx="{rx}" ry="16" fill="none" stroke="#9a8a72" stroke-width="5"/>'
DESK = '<rect x="20" y="70" width="120" height="8" fill="#8a5a33"/><rect x="28" y="78" width="6" height="26" fill="#8a5a33"/><rect x="126" y="78" width="6" height="26" fill="#8a5a33"/>'
PAPER = '<rect x="44" y="60" width="50" height="10" fill="#fffdf6" stroke="#c9b18f"/>' + "".join(f'<rect x="{x}" y="62" width="5" height="6" fill="#222"/>' for x in (50, 60, 70, 80))
INKSTONE = '<rect x="102" y="62" width="22" height="8" rx="2" fill="#3a3a44"/>'
ANC = '<rect x="0" y="104" width="160" height="16" fill="#c9b18f"/>'

ART["alicejuice"] = svg('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/>' + A11.GIRL(60, 100, 1.5, "up") + A11.GLASS(100, 100, "#ff9a3c", 1.0), bg="#f3ece0")
ART["elfwork"] = svg(f'<rect width="160" height="120" fill="#2e3554"/>' + '<rect x="10" y="78" width="140" height="10" fill="#8a5a33"/><rect x="18" y="88" width="8" height="32" fill="#8a5a33"/><rect x="134" y="88" width="8" height="32" fill="#8a5a33"/>'
                     + A12.ELF(50, 78, 1.3) + A12.ELF(100, 78, 1.3, "#3a7bd5") + A12.HAMMER(116, 46, .5, -60) + '<path d="M60 72 q8 -4 16 0" stroke="#a8683a" stroke-width="5"/>' + '<circle cx="140" cy="20" r="10" fill="#fff6c8"/>', bg=None)
ART["kid1"] = svg(GROUND + KID(80, 84, 1.8, True), bg=SKY)
ART["kid2"] = svg(GROUND + KID(80, 84, 1.8), bg=SKY)
ART["wang"] = svg(ANC + DESK + PAPER + INKSTONE + WANG(80, 104, 1.5, "brush").replace(f'translate(80,104)', 'translate(80,70)'), bg=ANCIENT)
ART["p_sad"] = svg(GROUND + '<rect x="20" y="70" width="120" height="8" fill="#c97a3a"/>' + '<rect x="50" y="58" width="44" height="12" fill="#fff" stroke="#9aa6b2"/><path d="M56 62 l6 4 M68 60 l-4 8 M80 62 l6 5" stroke="#222" stroke-width="2"/>' + KID(110, 76, 1.5, False) + '<path d="M104 46 q6 -4 12 0" stroke="#333" fill="none"/><circle cx="122" cy="30" r="3" fill="#7fb8d8"/>', bg=SKY)
ART["timemachine"] = svg('<rect width="160" height="120" fill="#2e3554"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="1.5" fill="#fff"/>' for x, y in [(14, 20), (40, 10), (130, 16), (150, 40), (20, 90), (146, 96)])
                         + '<ellipse cx="80" cy="66" rx="56" ry="30" fill="#9aa9df"/><ellipse cx="80" cy="56" rx="34" ry="22" fill="#cfe9f9" opacity=".9"/>' + KID(68, 62, .9, True) + KID(92, 62, .9) + '<path d="M24 74 Q80 104 136 74" stroke="#ffcf3d" stroke-width="3" fill="none"/><path d="M10 50 Q0 66 10 82 M150 50 Q160 66 150 82" stroke="#ffcf3d" stroke-width="3" fill="none"/>', bg=None)
ART["p_meet"] = svg(ANC + KID(34, 90, 1.2, True, "wave") + KID(60, 90, 1.2) + WANG(118, 104, 1.6) + '<path d="M70 30 l3 7 l7 1 l-5 5 l1 7 l-6 -3 l-6 3 l1 -7 l-5 -5 l7 -1z" fill="#ffcf3d"/>', bg=ANCIENT)
ART["inkpond"] = svg(ANC + POND() + '<path d="M40 40 Q50 20 70 30 Q90 16 110 32 Q130 24 140 44" fill="none" stroke="#5aa469" stroke-width="6"/>' + KID(26, 70, 1.0, False, "up") + WANG(140, 86, 1.1), bg=ANCIENT)
ART["p_ask"] = svg(ANC + POND(cx=108, rx=46) + KID(36, 88, 1.4, True) + '<path d="M84 22 q0 -10 10 -10 q10 0 10 10 q0 7 -8 10 v6" stroke="#9b6bd3" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="96" cy="46" r="3" fill="#9b6bd3"/>', bg=ANCIENT)
ART["p_wash"] = svg(ANC + POND("#4a4a58", 112, 44) + WANG(44, 106, 1.5) + '<path d="M60 76 L84 92" stroke="#8a5a33" stroke-width="3"/><path d="M82 90 l5 5" stroke="#222" stroke-width="4"/><path d="M90 98 q8 4 16 0 M100 104 q8 4 16 0" stroke="#9aa6b2" stroke-width="2" fill="none"/>', bg=ANCIENT)
ART["p_practice"] = svg(GROUND + '<rect x="20" y="70" width="120" height="8" fill="#c97a3a"/><rect x="40" y="56" width="54" height="14" fill="#fffdf6" stroke="#c9b18f"/>' + "".join(f'<rect x="{x}" y="59" width="7" height="8" fill="#222"/>' for x in (46, 58, 70, 82))
                        + KID(118, 76, 1.5, False, "up") + '<path d="M130 22 l3 6 l6 1 l-4 4 l1 6 l-6 -3 l-6 3 l1 -6 l-4 -4 l6 -1z" fill="#ffcf3d"/>', bg=SKY)
