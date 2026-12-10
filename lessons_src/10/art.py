# 第十課插畫（自製簡單插畫，SVG）。圖裡不放文字，避免字型不一致。共用第八、九課的畫圖工具與幾張圖。
import importlib.util, os
def _load(n):
    s = importlib.util.spec_from_file_location("art" + n, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", n, "art.py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A8, A9 = _load("8"), _load("9")
svg, PERSON, GROUND, CLOUD = A8.svg, A8.PERSON, A8.GROUND, A8.CLOUD
NOTE, SUNAT, WATER, HILLS, MONK = A9.NOTE, A9.SUNAT, A9.WATER, A9.HILLS, A9.MONK

ART = {k: A8.ART[k] for k in ["magician", "umbrella", "star", "coins", "podium"]}
ART["r_door"] = A8.ART["door"]
ART.update({k: A9.ART[k] for k in ["music", "swim", "sleep", "desert", "sea", "monk", "pyramid", "windmill", "school", "r_walk", "rainy", "forest", "shopping"]})

NIGHT = "#2e3554"
SKY = "#e6f3fb"
GOLD, GOLD2 = "#f2c14e", "#c99a1c"
def STARS(pts):
    return "".join(f'<path d="M{x} {y} l2 -6 l2 6 l6 2 l-6 2 l-2 6 l-2 -6 l-6 -2z" fill="#fff6c2"/>' for x, y in pts)
def CARPET(x, y, s=1, c="#9b3d8f", b="#f2c14e"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-44 0 Q-22 -8 0 0 Q22 8 44 0 L40 14 Q18 22 -4 14 Q-26 6 -48 14 Z" fill="{c}" stroke="{b}" stroke-width="2.5"/>'
            f'<path d="M-30 6 Q-14 2 0 7 Q14 12 28 8" stroke="{b}" stroke-width="1.6" fill="none" stroke-dasharray="3 3"/>'
            + "".join(f'<line x1="{xx}" y1="{yy}" x2="{xx - 3}" y2="{yy + 6}" stroke="{b}" stroke-width="1.6"/>' for xx, yy in [(-48, 14), (-44, 13), (44, 0), (40, 2)]) + '</g>')
def LAMP(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-30 0 Q-30 -18 0 -18 Q26 -18 30 -6 L48 -20 Q52 -22 50 -16 L34 2 Q30 8 0 8 Q-24 8 -30 0 Z" fill="{GOLD}" stroke="{GOLD2}" stroke-width="2"/>'
            f'<path d="M-30 -4 Q-46 -6 -44 6 Q-42 14 -30 4" fill="none" stroke="{GOLD2}" stroke-width="3"/><ellipse cx="0" cy="-20" rx="12" ry="4" fill="{GOLD2}"/><path d="M-6 -24 Q0 -34 6 -24 Z" fill="{GOLD}" stroke="{GOLD2}"/>'
            f'<rect x="-14" y="8" width="28" height="5" rx="2" fill="{GOLD2}"/></g>')
def CAVE(open_=True, gold=True):
    g = '<path d="M0 120 L0 40 Q30 8 80 10 Q130 8 160 40 L160 120 Z" fill="#9a7b5a"/><path d="M0 120 L0 60 Q20 46 30 60 L30 120 Z M160 120 L160 64 Q144 50 132 64 L132 120Z" fill="#7d6247"/>'
    if open_:
        g += '<path d="M40 120 L44 70 Q80 34 116 70 L120 120 Z" fill="#3a2a1c"/>'
        g += "".join(f'<polygon points="{x},{y} {x + 6},{y} {x + 3},{y + 12}" fill="#e8e0d0"/>' for x, y in [(52, 62), (64, 52), (78, 48), (92, 52), (104, 62)])
        if gold:
            g += "".join(f'<ellipse cx="{x}" cy="{y}" rx="8" ry="3.5" fill="{GOLD}" stroke="{GOLD2}"/>' for x, y in [(64, 112), (80, 110), (96, 112), (72, 104), (88, 104), (80, 98)])
            g += '<rect x="96" y="92" width="18" height="14" fill="#a0522d"/><rect x="96" y="88" width="18" height="6" fill="#c0703a"/><rect x="103" y="94" width="4" height="4" fill="' + GOLD + '"/>'
    else:
        g += '<path d="M44 120 L46 72 Q80 40 114 72 L116 120 Z" fill="#6e5640"/><path d="M80 44 L80 120" stroke="#4a3a2a" stroke-width="3"/>'
    return g
def GENIE(x, y, s=1, c="#5bb0a2"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0 40 Q-24 30 -6 14 Q-30 6 -16 -10 Q20 -16 22 8 Q24 30 0 40Z" fill="{c}" opacity=".85"/>'
            f'<path d="M-22 -10 Q-26 -36 0 -38 Q26 -36 22 -10 Z" fill="{c}"/><path d="M-22 -24 q-14 -2 -18 -14 M22 -24 q14 -2 18 -14" stroke="{c}" stroke-width="7" stroke-linecap="round" fill="none"/>'
            f'<circle cx="0" cy="-50" r="13" fill="{c}"/><path d="M-13 -56 Q0 -72 13 -56 Z" fill="#fff"/><circle cx="0" cy="-62" r="3" fill="#e0453a"/>'
            f'<circle cx="-5" cy="-50" r="1.6" fill="#223"/><circle cx="5" cy="-50" r="1.6" fill="#223"/><path d="M-5 -44 Q0 -40 5 -44" stroke="#223" stroke-width="1.6" fill="none"/>'
            f'<rect x="-26" y="-30" width="6" height="5" fill="{GOLD}"/><rect x="20" y="-30" width="6" height="5" fill="{GOLD}"/></g>')
def THIEF(x, y, s=1, c="#3a4654"):
    return (f'<g transform="translate({x},{y}) scale({s})">' + PERSON(0, 0, c, 1.0, 2)
            + '<path d="M-8 -33 Q0 -31 8 -33 L8 -30 Q0 -28 -8 -30Z" fill="#222"/><path d="M-9 -38 Q0 -46 9 -38 L10 -36 Q0 -40 -10 -36Z" fill="#c0392b"/>'
            + f'<path d="M6 -10 Q20 -18 22 -2 Q20 8 8 4 Z" fill="#c9a46a" stroke="#8a6a3a"/></g>')
def SACK(x, y, s=1):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-10 0 Q-14 -16 -4 -20 L4 -20 Q14 -16 10 0 Z" fill="#c9a46a" stroke="#8a6a3a"/><path d="M-4 -20 L0 -26 L4 -20" stroke="#8a6a3a" fill="none" stroke-width="2"/></g>'
def EYE(x, y, open_=1.0, s=1):
    if open_ <= 0: return f'<g transform="translate({x},{y}) scale({s})"><path d="M-18 0 Q0 10 18 0" stroke="#333" stroke-width="3" fill="none"/>' + "".join(f'<line x1="{a}" y1="5" x2="{a * 1.15:.1f}" y2="11" stroke="#333" stroke-width="2"/>' for a in (-10, 0, 10)) + '</g>'
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-18 0 Q0 -14 18 0 Q0 14 -18 0Z" fill="#fff" stroke="#333" stroke-width="2.5"/>'
            '<circle cx="0" cy="0" r="6.5" fill="#5a3a22"/><circle cx="0" cy="0" r="3" fill="#111"/><circle cx="2" cy="-2" r="1.4" fill="#fff"/></g>')
def FACE(x, y, r=26, h=0):
    hair = A8.HAIR[h % 4]
    return (f'<g transform="translate({x},{y})"><circle r="{r}" fill="#f6d2b0"/><path d="M{-r} -2 Q{-r} {-r - 6} 0 {-r - 4} Q{r} {-r - 6} {r} -2 Q{r * .6} {-r * .55} 0 {-r * .6} Q{-r * .6} {-r * .55} {-r} -2Z" fill="{hair}"/>'
            f'<circle cx="{-r * .35:.1f}" cy="2" r="2.6" fill="#333"/><circle cx="{r * .35:.1f}" cy="2" r="2.6" fill="#333"/><path d="M-6 {r * .45:.1f} Q0 {r * .62:.1f} 6 {r * .45:.1f}" stroke="#b5533c" stroke-width="2.2" fill="none"/>'
            f'<circle cx="{-r * .6:.1f}" cy="{r * .3:.1f}" r="4" fill="#f2a7a0" opacity=".6"/><circle cx="{r * .6:.1f}" cy="{r * .3:.1f}" r="4" fill="#f2a7a0" opacity=".6"/></g>')
def MTN(x, base, w, h, c="#6aa86a", snow=False):
    g = f'<polygon points="{x - w / 2},{base} {x + w / 2},{base} {x},{base - h}" fill="{c}"/>'
    if snow: g += f'<polygon points="{x - w * .12:.1f},{base - h * .76:.1f} {x + w * .12:.1f},{base - h * .76:.1f} {x},{base - h}" fill="#fff"/>'
    return g
def TREE(x, y, s=1, c="#5aa469"):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-3" y="-16" width="6" height="16" fill="#8a5a33"/><circle cx="0" cy="-26" r="14" fill="{c}"/></g>'
def BOWL(x, y, s=1, c="#fff"):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-20 0 Q-20 16 0 16 Q20 16 20 0 Z" fill="{c}" stroke="#9aa6b2" stroke-width="1.5"/><ellipse cx="0" cy="0" rx="20" ry="4" fill="#eee" stroke="#9aa6b2" stroke-width="1.5"/></g>'

# ── 課文 ──
ART["carpet"] = svg(STARS([(20, 22), (136, 16), (110, 46)]) + '<circle cx="132" cy="96" r="0"/>' + CLOUD(14, 96, "#cfd6ee", .8) + CLOUD(108, 104, "#cfd6ee", .7)
                    + CARPET(80, 72, 1.2) + PERSON(70, 70, "#e0703a", .8, 0, "wave") + PERSON(92, 72, "#4a90d9", .8, 1, "up"), bg="#5a5f9e")
ART["cave"] = svg(CAVE(True, True), bg=SKY)
ART["cavedoor"] = svg(CAVE(False), bg=SKY)
ART["lamp"] = svg('<rect x="0" y="96" width="160" height="24" fill="#c9a46a"/>' + LAMP(74, 90, 1.4) + STARS([(108, 40), (126, 26), (40, 34)]), bg="#3e2f52")
ART["genie"] = svg(LAMP(54, 108, .8) + '<path d="M84 98 Q100 84 96 70" stroke="#5bb0a2" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>' + GENIE(98, 66, .95) + STARS([(24, 24), (140, 20)]), bg="#3e2f52")
ART["sesame"] = svg('<rect x="0" y="96" width="160" height="24" fill="#d9c7a6"/>' + BOWL(56, 80, 1.3, "#fbe6c8")
                    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="2.6" ry="1.4" fill="#f4ead2" stroke="#b9a37a" stroke-width=".6" transform="rotate({(x * 7) % 60 - 30} {x} {y})"/>' for x, y in [(44, 76), (52, 74), (60, 77), (68, 75), (48, 79), (56, 80), (64, 79), (40, 78), (72, 78)])
                    + '<path d="M118 100 V40" stroke="#4f9d50" stroke-width="4"/>' + "".join(f'<path d="M118 {y} q{d * 14} -4 {d * 18} -16" stroke="#5aa469" stroke-width="5" fill="none" stroke-linecap="round"/>' for y, d in [(86, 1), (74, -1), (62, 1)])
                    + "".join(f'<rect x="114" y="{y}" width="8" height="12" rx="3" fill="#9ccc84"/>' for y in (44, 54)), bg="#fbf3e6")
ART["thief"] = svg('<rect x="0" y="96" width="160" height="24" fill="#6a5a6e"/>' + THIEF(64, 96, 1.6) + SACK(116, 100, 1.6) + STARS([(130, 24), (24, 20)]), bg=NIGHT)
ART["password"] = svg(CAVE(False) + PERSON(130, 104, "#e0703a", .9, 0, "wave")
                      + '<path d="M118 66 q-10 -4 -14 -14" stroke="#fff" stroke-width="2.5" fill="none"/><path d="M116 60 q-6 -4 -8 -10" stroke="#fff" stroke-width="2" fill="none"/>'
                      + "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="#ffe08a"/>' for x, y in [(96, 48), (90, 40), (100, 38)]), bg="#ffe9c4")
ART["stride"] = svg(GROUND + '<path d="M20 112 h120" stroke="#b9a37a" stroke-width="2" stroke-dasharray="6 6"/>'
                    + '<g transform="translate(80,104)"><path d="M-2 -24 L-22 0" stroke="#3e4c5e" stroke-width="6" stroke-linecap="round"/><path d="M2 -24 L24 -2" stroke="#3e4c5e" stroke-width="6" stroke-linecap="round"/>'
                    + '<ellipse cx="-24" cy="0" rx="6" ry="3" fill="#333"/><ellipse cx="27" cy="-2" rx="6" ry="3" fill="#333"/><path d="M-9 -24 Q-9 -46 0 -46 Q9 -46 9 -24 Z" fill="#e0703a"/>'
                    + '<path d="M-8 -42 L-20 -30 M8 -42 L20 -52" stroke="#e0703a" stroke-width="5" stroke-linecap="round"/><circle cx="0" cy="-55" r="8" fill="#f6d2b0"/><path d="M-8 -56 Q-8 -65 0 -64 Q8 -65 8 -56 Q4 -60 0 -60 Q-4 -60 -8 -56Z" fill="#3b2a20"/></g>'
                    + '<path d="M40 70 h-16 M44 80 h-22 M40 90 h-14" stroke="#7fb8d8" stroke-width="3" stroke-linecap="round"/>', bg=SKY)
ART["face"] = svg(FACE(80, 62, 36, 1) + '<path d="M36 62 q-8 0 -8 8 M124 62 q8 0 8 8" stroke="#e0453a" stroke-width="2" fill="none" stroke-dasharray="3 3"/>', bg="#fdf0e4")
ART["feast"] = svg('<rect x="0" y="80" width="160" height="40" fill="#c97a3a"/><rect x="0" y="76" width="160" height="6" fill="#a85f2a"/>'
                   + '<ellipse cx="46" cy="76" rx="30" ry="8" fill="#fff" stroke="#bbb"/><path d="M26 74 Q46 50 66 74 Z" fill="#e8a05a"/><path d="M36 68 l20 -4" stroke="#fff" stroke-width="2"/>'
                   + '<ellipse cx="112" cy="76" rx="30" ry="8" fill="#fff" stroke="#bbb"/><path d="M90 74 Q100 60 120 64 Q132 66 136 74 Z" fill="#f08a6a"/><path d="M134 70 l8 -6 l0 12z" fill="#f08a6a"/><circle cx="100" cy="68" r="1.6" fill="#333"/>'
                   + BOWL(80, 92, .9, "#fff") + '<ellipse cx="80" cy="92" rx="16" ry="3" fill="#f2c14e"/>' + '<path d="M70 20 q4 -8 0 -14 M80 22 q4 -8 0 -14 M90 20 q4 -8 0 -14" stroke="#ccc" stroke-width="2" fill="none"/>', bg="#fbf3e6")
ART["treasure"] = svg('<rect x="0" y="100" width="160" height="20" fill="#c9a46a"/><rect x="40" y="58" width="80" height="44" rx="4" fill="#a0522d" stroke="#6e3a1e" stroke-width="2"/>'
                      + '<path d="M38 60 Q80 20 122 60 Z" fill="#c0703a" stroke="#6e3a1e" stroke-width="2"/><rect x="74" y="62" width="12" height="14" fill="' + GOLD + '"/>'
                      + "".join(f'<ellipse cx="{x}" cy="{y}" rx="8" ry="3.5" fill="{GOLD}" stroke="{GOLD2}"/>' for x, y in [(30, 104), (44, 108), (124, 106), (136, 102), (130, 110)])
                      + '<polygon points="20,96 26,86 32,96" fill="#e0453a"/><polygon points="140,92 146,82 152,92" fill="#3a7bd5"/>' + STARS([(64, 30), (100, 24)]), bg="#fbf6e2")
ART["palace"] = svg(GROUND + '<rect x="30" y="56" width="100" height="48" fill="#f4ead2"/><path d="M60 56 Q80 18 100 56 Z" fill="' + GOLD + '"/>'
                    + '<rect x="24" y="40" width="14" height="64" fill="#f4ead2"/><path d="M24 40 Q31 22 38 40Z" fill="' + GOLD + '"/><rect x="122" y="40" width="14" height="64" fill="#f4ead2"/><path d="M122 40 Q129 22 136 40Z" fill="' + GOLD + '"/>'
                    + '<path d="M70 104 V82 Q80 70 90 82 V104 Z" fill="#8a5a33"/>' + "".join(f'<path d="M{x} 92 V78 Q{x + 5} 72 {x + 10} 78 V92 Z" fill="#3a7bd5"/>' for x in (40, 106)), bg=SKY)
ART["mountains"] = svg(MTN(30, 90, 70, 58, "#7fb069") + MTN(80, 90, 90, 76, "#5f9a58", True) + MTN(130, 90, 70, 56, "#7fb069")
                       + '<path d="M0 90 L160 90 L160 120 L0 120Z" fill="#9ccc84"/><path d="M10 120 Q40 96 80 104 Q120 112 150 92" stroke="#5cb8e6" stroke-width="8" fill="none"/>'
                       + PERSON(112, 102, "#e0703a", .6, 0), bg=SKY)
ART["farm"] = svg('<rect x="0" y="80" width="160" height="40" fill="#9ccc84"/>' + "".join(f'<path d="M{x} 120 L{x + 20} 80" stroke="#7fb069" stroke-width="2"/>' for x in range(-20, 160, 18))
                  + '<rect x="104" y="44" width="44" height="36" fill="#c0392b"/><polygon points="100,46 152,46 126,24" fill="#8a2a20"/><rect x="118" y="58" width="16" height="22" fill="#f4e3c3"/>'
                  + PERSON(40, 96, "#4a90d9", .9, 1, "up") + PERSON(70, 98, "#e0703a", .8, 0) + '<path d="M50 70 l10 -12" stroke="#8a5a33" stroke-width="3"/>' + SUNAT(26, 22, 9), bg=SKY)
ART["blink"] = svg('<path d="M10 40 L150 40" stroke="#ddd" stroke-width="1"/>' + EYE(50, 60, 1, 1.4) + '<path d="M80 60 h18" stroke="#e0453a" stroke-width="3"/><polygon points="98,54 106,60 98,66" fill="#e0453a"/>' + EYE(130, 60, 0, 1.2), bg="#f3f6f8")
ART["meteor"] = svg(STARS([(24, 90), (50, 30), (140, 100), (110, 20)]) + '<path d="M20 20 L110 80" stroke="#fff6c2" stroke-width="3" opacity=".7"/><path d="M60 46 L110 80" stroke="#fff" stroke-width="4"/><circle cx="112" cy="82" r="6" fill="#fff6c2"/>', bg=NIGHT)
ART["spin"] = svg(GROUND + '<g transform="translate(80,60)"><path d="M0 -30 L26 12 L-26 12 Z" fill="#e0453a"/><path d="M-26 12 L26 12 L0 34 Z" fill="#3a7bd5"/><rect x="-2" y="-40" width="4" height="12" fill="#8a5a33"/></g>'
                  + '<path d="M38 60 A42 16 0 1 0 122 60" stroke="#7fb8d8" stroke-width="3" fill="none"/><polygon points="122,52 128,62 116,62" fill="#7fb8d8"/>', bg=SKY)
ART["test"] = svg('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/><rect x="40" y="14" width="80" height="90" fill="#fff" stroke="#9aa6b2" stroke-width="2"/>'
                  + "".join(f'<rect x="50" y="{y}" width="40" height="4" fill="#c8d0d8"/><path d="M96 {y + 2} l4 4 l8 -10" stroke="#e0453a" stroke-width="3" fill="none"/>' for y in (30, 50, 70))
                  + '<path d="M120 30 l24 -18 l6 6 l-24 18 l-8 2 z" fill="#ffcf3d" stroke="#c99a1c"/>', bg="#f3f6f8")
ART["teeth"] = svg('<path d="M30 40 Q80 20 130 40 Q130 96 80 100 Q30 96 30 40Z" fill="#e0607a"/><path d="M40 46 Q80 32 120 46 L120 56 Q80 44 40 56 Z" fill="#fff"/>'
                   + "".join(f'<path d="M{x} 50 v8" stroke="#ddd"/>' for x in (56, 68, 80, 92, 104)) + '<path d="M44 84 Q80 96 116 84 L116 76 Q80 88 44 76 Z" fill="#fff"/>'
                   + '<path d="M60 70 Q80 64 100 70" stroke="#c04060" stroke-width="3" fill="none"/>', bg="#fde8ec")
ART["brush"] = svg(FACE(56, 60, 28, 0) + '<rect x="70" y="66" width="70" height="8" rx="4" fill="#4a90d9" transform="rotate(-10 70 66)"/><rect x="70" y="58" width="16" height="10" fill="#fff" stroke="#bbb" transform="rotate(-10 70 66)"/>'
                   + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#bde"/>' for x, y in [(40, 92), (48, 100), (34, 100)] for r in [4]), bg="#e6f6fb")
ART["trapped"] = svg('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/><rect x="40" y="30" width="80" height="72" fill="none" stroke="#7d8fa3" stroke-width="3"/>'
                     + "".join(f'<line x1="{x}" y1="30" x2="{x}" y2="102" stroke="#7d8fa3" stroke-width="3"/>' for x in range(52, 120, 12)) + '<path d="M36 30 Q80 10 124 30" stroke="#7d8fa3" stroke-width="3" fill="none"/>'
                     + '<g transform="translate(80,96)"><ellipse cx="0" cy="-12" rx="16" ry="12" fill="#f2a65a"/><circle cx="0" cy="-30" r="11" fill="#f2a65a"/><polygon points="-10,-36 -8,-46 -2,-38" fill="#f2a65a"/><polygon points="10,-36 8,-46 2,-38" fill="#f2a65a"/>'
                     + '<circle cx="-4" cy="-31" r="1.6" fill="#333"/><circle cx="4" cy="-31" r="1.6" fill="#333"/><path d="M-3 -25 q3 -2 6 0" stroke="#333" fill="none"/></g>', bg="#f3f6f8")
ART["tangyuan"] = svg('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/>' + BOWL(110, 84, 1.1)
                      + "".join(f'<circle cx="{x}" cy="80" r="6" fill="{c}"/>' for x, c in [(100, "#fff"), (112, "#f6b9c6"), (122, "#fff")])
                      + '<g transform="translate(46,70)"><path d="M-30 -4 Q-14 -14 0 -6 L-2 6 Q-16 0 -30 8 Z" fill="#f6d2b0"/><path d="M30 4 Q14 14 0 6 L2 -6 Q16 0 30 -8 Z" fill="#f2c4a0"/><circle cx="0" cy="0" r="7" fill="#fff" stroke="#ddd"/></g>'
                      + '<path d="M20 50 q6 -6 12 0 M60 50 q6 -6 12 0" stroke="#bbb" stroke-width="2" fill="none"/>', bg="#fdf3e0")
ART["medal"] = svg('<path d="M62 10 L80 50 L98 10 Z" fill="#e0453a"/><path d="M72 10 L80 30 L88 10 Z" fill="#3a7bd5"/><circle cx="80" cy="74" r="30" fill="' + GOLD + '" stroke="' + GOLD2 + '" stroke-width="4"/>'
                   + '<polygon points="80,56 85,68 98,69 88,77 91,90 80,83 69,90 72,77 62,69 75,68" fill="#fff6c2"/>', bg="#fbf6e2")
ART["leaves"] = svg('<rect x="0" y="80" width="160" height="40" fill="#e8d4a6"/>' + TREE(30, 82, 1.4, "#e8963c") + TREE(130, 82, 1.2, "#d9722e")
                    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="2.6" fill="{c}" transform="rotate({(x * 13) % 80 - 40} {x} {y})"/>' for k, (x, y) in enumerate([(12, 92), (26, 104), (42, 96), (56, 110), (70, 92), (82, 102), (94, 114), (104, 94), (118, 106), (134, 96), (148, 110), (18, 114), (62, 100), (90, 88), (140, 116), (110, 118), (76, 114), (48, 88)]) for c in [["#e8963c", "#d9722e", "#f2c14e"][k % 3]]), bg=SKY)
ART["pole"] = svg(GROUND + '<path d="M18 52 Q80 40 142 52" stroke="#8a5a33" stroke-width="6" fill="none" stroke-linecap="round"/>' + PERSON(80, 104, "#5aa469", 1.3, 3)
                  + "".join(f'<path d="M{x} 50 L{x - 8} 80 M{x} 50 L{x + 8} 80" stroke="#8a7a66" stroke-width="1.5"/><path d="M{x - 14} 80 h28 l-4 18 h-20 Z" fill="#c9a46a"/>' for x in (26, 134)), bg=SKY)
ART["broom"] = svg(GROUND + '<path d="M60 14 L90 82" stroke="#a0724a" stroke-width="6" stroke-linecap="round"/><path d="M76 78 L104 74 L122 104 L84 108 Z" fill="#e8c56a"/>' + "".join(f'<path d="M{86 + k * 6} 80 L{88 + k * 8} 106" stroke="#c9a03a"/>' for k in range(5)), bg=SKY)
ART["redbean"] = svg('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/>' + BOWL(80, 80, 1.5, "#fff") + "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3.6" fill="#8b1e2a"/>' for x, y in [(62, 78), (72, 76), (82, 78), (92, 76), (100, 79), (68, 81), (88, 81), (78, 73), (96, 73)]), bg="#fbf3e6")
ART["rice"] = svg('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/>' + BOWL(80, 82, 1.5, "#e8f0fb") + '<path d="M50 82 Q80 52 110 82 Z" fill="#fff" stroke="#ddd"/>' + '<path d="M118 40 L84 74 M126 44 L90 78" stroke="#a0724a" stroke-width="3"/>', bg="#fbf3e6")
ART["rock"] = svg(GROUND + '<path d="M30 104 Q24 70 60 62 Q90 50 120 70 Q140 84 132 104 Z" fill="#9a9a9a"/><path d="M60 72 Q76 66 90 74" stroke="#7a7a7a" stroke-width="3" fill="none"/>', bg=SKY)
ART["cake"] = svg('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/><ellipse cx="80" cy="96" rx="50" ry="8" fill="#fff" stroke="#ccc"/><rect x="44" y="58" width="72" height="36" fill="#f6d2b0"/><rect x="44" y="52" width="72" height="12" rx="4" fill="#fff"/>'
                  + "".join(f'<circle cx="{x}" cy="54" r="4" fill="#e0453a"/>' for x in (56, 80, 104)) + "".join(f'<rect x="{x}" y="34" width="4" height="18" fill="#7fb8d8"/><path d="M{x + 2} 26 q4 4 0 8 q-4 -4 0 -8z" fill="#ffb31a"/>' for x in (64, 78, 92)), bg="#fdf0f4")
ART["egg"] = svg('<rect x="0" y="100" width="160" height="20" fill="#d9c7a6"/><ellipse cx="80" cy="80" rx="50" ry="16" fill="#555"/><path d="M130 78 L156 70" stroke="#333" stroke-width="6"/>'
                 + '<path d="M50 78 Q56 62 74 66 Q92 58 104 72 Q114 84 96 88 Q70 94 54 88 Z" fill="#fff"/><circle cx="80" cy="76" r="9" fill="#ffb31a"/>', bg="#fbf3e6")
ART["dog"] = svg(GROUND + '<g transform="translate(80,100)"><ellipse cx="0" cy="-20" rx="30" ry="14" fill="#c98a4a"/><circle cx="30" cy="-36" r="13" fill="#c98a4a"/><ellipse cx="24" cy="-40" rx="5" ry="10" fill="#8a5a2a" transform="rotate(20 24 -40)"/>'
                 + '<circle cx="34" cy="-38" r="1.8" fill="#333"/><circle cx="42" cy="-33" r="2.4" fill="#333"/><rect x="-24" y="-10" width="7" height="14" fill="#c98a4a"/><rect x="14" y="-10" width="7" height="14" fill="#c98a4a"/><path d="M-30 -24 q-14 -8 -10 -20" stroke="#c98a4a" stroke-width="5" fill="none" stroke-linecap="round"/></g>', bg=SKY)
ART["wish"] = svg(GENIE(56, 80, .8) + '<g transform="translate(118,54)"><polygon points="0,-26 7,-8 26,-8 11,4 16,22 0,11 -16,22 -11,4 -26,-8 -7,-8" fill="#ffcf3d" stroke="#e8a71c" stroke-width="2"/></g>' + STARS([(100, 20), (146, 96), (24, 22)]), bg="#3e2f52")
ART["oldbook"] = svg('<rect x="0" y="100" width="160" height="20" fill="#c9a46a"/><path d="M80 34 Q56 24 26 30 L26 96 Q56 90 80 100 Q104 90 134 96 L134 30 Q104 24 80 34Z" fill="#f4ead2" stroke="#a0724a" stroke-width="2"/>'
                    + '<path d="M80 34 V100" stroke="#a0724a" stroke-width="2"/>' + "".join(f'<path d="M{x} {y} h30" stroke="#c8b48a" stroke-width="2"/>' for x in (36, 90) for y in (46, 56, 66, 76))
                    + CARPET(56, 18, .35) + '<g transform="translate(110,22) scale(.4)">' + LAMP(0, 0) + '</g>' + STARS([(140, 14), (16, 14)]), bg="#3e2f52")
ART["clock"] = svg('<circle cx="80" cy="60" r="44" fill="#fff" stroke="#3a4654" stroke-width="4"/>' + "".join(f'<circle cx="{80 + 36 * __import__("math").cos(k * 0.5236):.1f}" cy="{60 + 36 * __import__("math").sin(k * 0.5236):.1f}" r="2.4" fill="#3a4654"/>' for k in range(12))
                   + '<path d="M80 60 L80 30" stroke="#3a4654" stroke-width="4" stroke-linecap="round"/><path d="M80 60 L104 70" stroke="#e0453a" stroke-width="3" stroke-linecap="round"/>'
                   + '<path d="M112 22 A44 44 0 0 1 124 44" stroke="#7fb8d8" stroke-width="4" fill="none"/><polygon points="126,48 118,42 128,38" fill="#7fb8d8"/>', bg="#f3f6f8")
ART["whisper"] = svg(PERSON(64, 104, "#e0703a", 1.4, 0) + PERSON(100, 104, "#4a90d9", 1.4, 1)
                     + '<path d="M74 52 Q84 30 104 34 Q116 38 108 48 Q100 54 84 52 L76 58 Z" fill="#fff" stroke="#9aa6b2" stroke-width="1.5"/>'
                     + "".join(f'<circle cx="{x}" cy="43" r="2.4" fill="#9aa6b2"/>' for x in (88, 96, 104)), bg="#fdf3e0")
ART["greedy"] = svg(CAVE(True, True) + THIEF(118, 104, .9, "#7a5a3a") + '<path d="M100 60 q8 -10 18 -2" stroke="#e0453a" stroke-width="2" fill="none"/>', bg=SKY)
ART["dream"] = svg(CLOUD(20, 70, "#f4e6ff", 1.2) + CLOUD(96, 80, "#e6f0ff", 1.0) + '<path d="M40 40 Q80 0 120 40" stroke="#f08cc0" stroke-width="6" fill="none"/><path d="M44 44 Q80 8 116 44" stroke="#ffcf3d" stroke-width="6" fill="none"/><path d="M48 48 Q80 16 112 48" stroke="#7fb8d8" stroke-width="6" fill="none"/>'
                   + STARS([(20, 20), (140, 24), (80, 100)]), bg="#e9e2f8")
# ── 背景知識 ──
MIDEAST = ('<rect x="0" y="0" width="200" height="120" fill="#bfe3f7"/>'
           '<path d="M10 30 Q50 10 100 20 Q150 12 196 30 L196 60 Q170 70 150 66 Q140 80 120 70 Q104 56 90 64 Q70 60 54 50 Q30 52 10 46 Z" fill="#d8e6c4"/>'
           '<path d="M60 62 Q84 58 92 76 Q98 98 84 114 Q70 116 66 100 Q56 84 60 62 Z" fill="#e8d6a8"/>'
           '<path d="M100 62 Q120 58 132 72 Q128 90 112 92 Q100 80 100 62 Z" fill="#e8c98b"/>'
           '<path d="M170 64 Q180 72 176 86" stroke="#d8e6c4" stroke-width="8" fill="none"/>')
ART["bg1"] = svg(MIDEAST + '<circle cx="114" cy="74" r="6" fill="#e0453a" stroke="#fff" stroke-width="2"/><circle cx="176" cy="74" r="5" fill="#3a7bd5" stroke="#fff" stroke-width="2"/>'
                 + '<path d="M120 72 Q150 54 172 72" stroke="#e0453a" stroke-width="2" stroke-dasharray="4 3" fill="none"/>'
                 + '<g transform="translate(200,0)"><rect width="166" height="120" fill="#3e2f52"/>' + '<g transform="translate(-2,0)">' + ART["oldbook"].split('">', 1)[1].rsplit("</svg>", 1)[0].replace('<rect width="100%" height="100%" rx="10" fill="#3e2f52"/>', "") + '</g></g>',
                 vb="0 0 366 120", bg="#bfe3f7")
ART["bg2"] = svg('<rect width="366" height="120" fill="#3e2f52"/>' + STARS([(30, 16), (190, 14), (340, 20), (260, 100)])
                 + CARPET(62, 66, .9) + '<g transform="translate(130,0) scale(.68)">' + CAVE(True, True).replace('fill="#9a7b5a"', 'fill="#9a7b5a"') + '</g>'
                 + LAMP(300, 86, 1.0), vb="0 0 366 120", bg=None)
# ── 部首卡 ──
ART["r_eye"] = svg(EYE(80, 60, 1, 2.6), bg="#f3f6f8")
ART["r_hand"] = svg('<g transform="translate(80,64)"><path d="M-24 40 L-24 -4 Q-24 -10 -18 -10 Q-12 -10 -12 -4 L-12 -30 Q-12 -36 -6 -36 Q0 -36 0 -30 L0 -36 Q0 -42 6 -42 Q12 -42 12 -36 L12 -30 Q12 -36 18 -36 Q24 -36 24 -30 L24 20 Q24 40 4 40 Z" fill="#f6d2b0" stroke="#d9a07a" stroke-width="2"/></g>', bg="#fdf0e4")
ART["r_roof"] = svg(GROUND + '<rect x="40" y="56" width="80" height="48" fill="#f4e3c3"/><polygon points="28,58 132,58 80,20" fill="#c0392b"/><rect x="70" y="74" width="20" height="30" fill="#8a5a33"/>', bg=SKY)
ART["r_grass"] = svg('<rect x="0" y="96" width="160" height="24" fill="#b8865a"/>' + "".join(f'<path d="M{x} 98 Q{x - 6} 74 {x - 2} 56 M{x} 98 Q{x + 6} 70 {x + 10} 60" stroke="#4f9d50" stroke-width="4" fill="none" stroke-linecap="round"/>' for x in (30, 66, 102, 134)), bg=SKY)
ART["r_horse"] = svg(GROUND + '<g transform="translate(80,100)"><ellipse cx="0" cy="-34" rx="34" ry="16" fill="#8a5a33"/><path d="M24 -44 L40 -76 L54 -70 L40 -40 Z" fill="#8a5a33"/><circle cx="48" cy="-72" r="2" fill="#222"/>'
                     + '<path d="M30 -60 q-8 -10 2 -20 q-4 12 6 14" fill="#3a2a1c"/>' + "".join(f'<rect x="{x}" y="-24" width="6" height="24" fill="#8a5a33"/>' for x in (-26, -14, 12, 22)) + '<path d="M-34 -36 q-14 4 -12 22" stroke="#3a2a1c" stroke-width="5" fill="none"/></g>', bg=SKY)
