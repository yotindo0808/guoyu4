# 紙本學習單（四年級）：詞語、字音字形、句型，標準層（甲）與基礎層（乙）各一份，另附教師版（紅字答案）
# 內容取自各課 lesson.py（和網站練習相同的資料），用注音芫荽排版，再用 Chromium 印成 B5 PDF。
# 用法：python3 tools/sheets4.py 12   → sheets/12/*.pdf
import os, sys, re, json, html, random, importlib.util, asyncio
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import zy
FONTS = os.environ.get("GUOYU_FONTS", os.path.join(os.path.dirname(ROOT), "fonts_src"))

def load(lid):
    def lp(p, n):
        s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
    L = lp(os.path.join(ROOT, "lessons_src", lid, "lesson.py"), "L" + lid).LESSON
    R = lp(os.path.join(ROOT, "lessons_src", lid, "zyrules.py"), "R" + lid).RULES
    A = lp(os.path.join(ROOT, "lessons_src", lid, "art.py"), "A" + lid).ART
    return L, R, A

class Sheet:
    def __init__(s, L, R, A, kind, tier, teacher):
        s.L, s.R, s.A, s.kind, s.tier, s.T = L, R, A, kind, tier, teacher
        s.rng = random.Random(f"{L['id']}-{kind}-{tier}")   # 固定種子：學生版和教師版的題目順序相同
        s.out = []; s.qn = 0
    def z(s, t): return html.escape(zy.apply(t, s.R))          # 加注音讀音（IVS）
    def zt(s, t):
        """句子：{答案} 變成空格（教師版填紅字），〔　〕變成括號空格"""
        t = zy.apply(t, s.R); out = ""; last = 0
        for m in re.finditer(r"\{([^}|]*)(?:\|[^}]*)?\}", t):
            out += html.escape(t[last:m.start()]); a = m.group(1)
            out += f'<span class="bl" style="min-width:{max(3, len(zy.strip(a)) + 1)}em">{html.escape(a) if s.T else ""}</span>'; last = m.end()
        out += html.escape(t[last:])
        return out.replace("〔　〕", '<span class="bl" style="min-width:4em"></span>')
    def pic(s, n, cls="pic"): return f'<span class="{cls}">{s.A[n]}</span>' if n in s.A else ""
    def ans_z(s, t): return f'<span class="ans">{s.z(t)}</span>' if s.T else ""
    def ans(s, t): return f'<b class="ans">{html.escape(t)}</b>' if s.T else ""
    def sec(s, title, hint=""):
        s.qn += 1; no = "一二三四五六七八九十"[s.qn - 1]
        s.out.append(f'<h2><span class="no">{no}、</span>{s.z(title)}{f"<small>{s.z(hint)}</small>" if hint else ""}</h2>')
    def opts(s, opts, ans):
        """三選一：選項打亂，學生圈起來；教師版圈出答案"""
        o = opts[:]; s.rng.shuffle(o)
        if max(len(x) for x in o) > 8:   # 選項是整句：直排，標上代號
            return '<span class="lopts">' + "".join(f'<span class="lop{" ok" if s.T and x == ans else ""}"><b>{"ＡＢＣＤ"[i]}</b>{s.z(x)}</span>' for i, x in enumerate(o)) + "</span>"
        return '<span class="opts">' + "".join(f'<span class="op{" ok" if s.T and x == ans else ""}">{s.z(x)}</span>' for x in o) + "</span>"
    def add(s, h): s.out.append(h)

    # ── 詞語 ──
    def words_std(s):
        L = s.L; F = L["fillw"]
        bank = F["bank"][:]; s.rng.shuffle(bank)
        s.sec("選詞填寫", "從詞庫選出適合的詞語寫在空格裡，詞庫有兩個詞用不到。")
        s.add('<div class="bank">' + "".join(f"<span>{s.z(w)}</span>" for w in bank) + "</div>")
        s.add('<ol class="qs">' + "".join(f"<li>{s.zt(t)}</li>" for t in F["items"]) + "</ol>")
        s.sec("用得對嗎？", "詞語用得對，畫○；用得不對，畫✕。")
        J = L["judge"][:]; s.rng.shuffle(J)
        s.add('<ol class="qs">' + "".join(f'<li><span class="yn">{("○" if x["ok"] else "✕") if s.T else ""}</span>{s.z(x["s"])}</li>' for x in J) + "</ol>")
        M = L.get("multi")
        if M:
            s.sec(f"「{M['w']}」的意思", "看句子，選出「" + M["w"] + "」的意思，寫上①或②。")
            s.add('<div class="sense">' + "".join(f"<span>{'①②③'[i]} {s.z(x)}</span>" for i, x in enumerate(M["senses"])) + "</div>")
            its = M["items"][:]; s.rng.shuffle(its)
            s.add('<ol class="qs">' + "".join(f'<li><span class="bx">{"①②③"[x["ans"]] if s.T else ""}</span>{s.z(x["s"])}</li>' for x in its) + "</ol>")
        A = L.get("anto")
        if A:
            s.sec(A.get("title", "認識詞語"), "圈出最適合的詞語。" + (A.get("hint") or ""))
            s.add('<ol class="qs">' + "".join(f'<li>{s.zt(x["q"])}<br>{s.opts(x["opts"], x["opts"][0])}</li>' for x in A["items"]) + "</ol>")

    def words_base(s):
        L = s.L
        s.sec("看圖圈出正確的詞語")
        s.add('<div class="grid3">' + "".join(f'<div class="pq">{s.pic(p)}{s.opts(ws, ws[0])}</div>' for (w, p), ws in zip(L["kw"], L["wsel"])) + "</div>")
        s.sec("圈出句子裡適合的詞語")
        s.add('<ol class="qs">' + "".join(f'<li>{s.zt(x["t"])}<br>{s.opts(x["opts"], re.search(r"{(.*?)}", x["t"]).group(1))}</li>' for x in L["listen"]) + "</ol>")
        s.sec("看圖照著寫", "照著淡淡的字寫一次，再自己寫一次。")
        rows = ""
        for c in L["must"]:
            w, h = L["mustkw"][c]; cd = next(x for x in L["cards"] if x["c"] == c)
            rows += f'<div class="trace">{s.pic(cd.get("pic", ""), "pic sm")}<span class="tw">{s.z(w)}</span>' + "".join(f'<span class="tb g">{ch}</span>' for ch in w) + "".join('<span class="tb"></span>' for ch in w) + "</div>"
        s.add('<div class="traces">' + rows + "</div>")

    # ── 字音字形 ──
    def zx_std(s):
        L = s.L
        s.sec("部件帶字", "部首加上共同部件，寫出國字，再造一個詞。")
        for Z in L["zz"]:
            cells = ""
            for x, ws in zip(Z["fam"], Z["ws"]):
                cells += f'<div class="zc"><span class="rad">{s.z(x[1])}＋{s.z(Z["id"])}</span><span class="tb big">{x[0] if s.T else ""}</span><span class="ln">{s.z(ws[0]) if s.T else ""}</span></div>'
            s.add(f'<div class="zrow"><span class="zid">共同部件<b>{s.z(Z["id"])}</b></span>{cells}</div>')
        C = L.get("cmp")
        if C:
            a, b = C["pair"][0][0], C["pair"][1][0]
            s.sec(f"比一比：{a}、{b}", "在空格裡寫上正確的字。")
            s.add(f'<p class="note">{s.z(C["note"])}</p>')
            its = []
            for x in L["zx"]:
                if set(x["set"]) == {a, b}: its = x["items"]
            s.add('<ol class="qs">' + "".join(f"<li>{s.zt(t)}</li>" for t in its) + "</ol>")
        s.sec("形近字", "從括號裡的字選出正確的字，寫在空格裡。")
        rows = []
        for x in L["zx"]:
            if C and set(x["set"]) == {C["pair"][0][0], C["pair"][1][0]}: continue
            for t in x["items"]:
                st = x["set"][:]; s.rng.shuffle(st); rows.append(f'<li>{s.zt(t)}<span class="set">（{"、".join(s.z(c) for c in st)}）</span></li>')
        s.add('<ol class="qs two">' + "".join(rows) + "</ol>")
        P = L.get("poly")
        if P:
            s.sec(f"多音字「{P['c']}」", "選出正確的讀音，寫上代號。")
            s.add('<div class="sense">' + "".join(f'<span>{"ＡＢＣ"[i]}　{r["z"]}　{s.z(r["use"])}</span>' for i, r in enumerate(P["rs"])) + "</div>")
            its = P["items"][:]; s.rng.shuffle(its)
            s.add('<ol class="qs">' + "".join(f'<li><span class="bx">{"ＡＢＣ"[x["ans"]] if s.T else ""}</span>{s.zt(x["s"])}</li>' for x in its) + "</ol>")

    def zx_base(s):
        L = s.L
        s.sec("拼一拼", "兩個部件合起來是哪一個字？圈出來，再寫一次。")
        cells = ""
        for c in L["must"]:
            cd = next(x for x in L["cards"] if x["c"] == c)
            p0, p1 = cd["parts"]; d0, d1 = cd.get("pd", ["", ""])
            cand = list(dict.fromkeys([c] + [x for x in [d0 and (d0 + p1), d1 and (p0 + d1)] if x]))
            # 干擾字用同課形近字或其他必學字
            others = [x for x in L["must"] if x != c]; s.rng.shuffle(others)
            opts = [c] + others[:2]
            cells += f'<div class="pq"><span class="rad big2">{s.z(p0)}＋{s.z(p1)}</span>{s.opts(opts, c)}<span class="tb big">{c if s.T else ""}</span></div>'
        s.add('<div class="grid3">' + cells + "</div>")
        s.sec("部首分一分", "把下面的字寫到正確的部首格子裡。")
        allc = [c for r in L["radsort"] for c in r["must"] + r["known"]]; s.rng.shuffle(allc)
        s.add('<div class="bank">' + "".join(f"<span>{s.z(c)}</span>" for c in allc) + "</div>")
        s.add('<div class="rads">' + "".join(f'<div class="rad1">{s.pic(r["img"], "pic sm")}<b>{s.z(r["r"])}</b><div class="rbox">{"、".join(r["must"] + r["known"]) if s.T else ""}</div></div>' for r in L["radsort"]) + "</div>")
        s.sec("圈出一樣的字", "每一行圈出和格子裡一樣的字。")
        rows = ""
        for x in L["zx"]:
            c = next((m for m in x["set"] if m in L["must"]), None)
            if not c: continue
            row = x["set"] * 2; s.rng.shuffle(row)
            rows += f'<div class="same"><span class="tb big">{s.z(c)}</span>' + "".join(f'<span class="op{" ok" if s.T and m == c else ""}">{s.z(m)}</span>' for m in row) + "</div>"
        s.add(rows)

    # ── 句型 ──
    def jx_std(s):
        L = s.L
        for S in L["sents"]:
            s.sec(f"句型：{S['pat']}", S.get("demoHint", ""))
            s.add('<ul class="demo">' + "".join(f"<li>{s.z(S['join'].join(d) + '。')}</li>" for d in S["demos"][:2]) + "</ul>")
            s.add('<p class="sub">選一選：圈出適合的答案。</p>')
            s.add('<ol class="qs">' + "".join(f'<li>{s.zt(x["q"])}<br>{s.opts(x["opts"], x["opts"][0])}</li>' for x in S["judge"]) + "</ol>")
            s.add('<p class="sub">補完句子：可以參考灰色的提示。</p>')
            s.add('<ol class="qs">' + "".join(f'<li>{s.z(x["pre"])}<span class="bl" style="min-width:9em">{s.z(x["ideas"][0]) if s.T else ""}</span>{s.z(x.get("post", "。") or "。")}<br><small class="idea">提示：{"／".join(s.z(i) for i in x["ideas"])}</small></li>' for x in S["fill"]) + "</ol>")
            s.add(f'<p class="sub">自己造句：用「{s.z(S["pat"])}」寫一個句子。</p><div class="lines">{s.ans_z(S.get("ownRef", ""))}</div>')
        for P in L.get("phrase2", []):
            s.sec(f"照樣寫：{P['pat']}", "照例子的樣子寫一寫。")
            s.add(f'<p class="note">例：{s.z(P["orig"])}</p>')
            its = ""
            for it in P["items"]:
                stem = ""; k = 0; banks = it["banks"]
                for part in it["stem"]:
                    if part == 0:
                        stem += f'<span class="bl" style="min-width:4em"></span>'; k += 1
                    else: stem += s.z(part)
                hint = "　".join("（" + "、".join(s.z(w) for w in b) + "）" for b in banks)
                its += f'<li>{stem}<br><small class="idea">可以選：{hint}</small>{"<br>" + s.ans(it["ref"]) if s.T else ""}</li>'
            s.add('<ol class="qs">' + its + "</ol>")

    def jx_base(s):
        L = s.L
        for S in L["sents"]:
            B = S.get("base")
            if not B: continue
            s.sec(f"句型：{S['pat']}", S.get("demoHint", ""))
            s.add('<ul class="demo">' + "".join(f"<li>{s.z(S['join'].join(d) + '。')}</li>" for d in S["demos"][:2]) + "</ul>")
            s.add('<p class="sub">排一排：照順序寫上代號，排成一句話。</p>')
            for cards in [B["cards"], B.get("cards2")]:
                if not cards: continue
                o = list(range(len(cards))); s.rng.shuffle(o)
                lab = "ＡＢＣＤ"; order = "".join(lab[o.index(i)] for i in range(len(cards)))
                s.add('<div class="cards">' + "".join(f'<span class="card"><b>{lab[k]}</b>{s.z(cards[i])}</span>' for k, i in enumerate(o)) + f'<span class="bl" style="min-width:6em">{order if s.T else ""}</span></div>')
            s.add('<p class="sub">選一選：圈出適合的答案。</p>')
            s.add('<ol class="qs">' + "".join(f'<li>{s.zt(x["q"])}<br>{s.opts(x["opts"], x["opts"][0])}</li>' for x in S["judge"][:2]) + "</ol>")
            sw = S.get("swap1")
            if sw:
                s.add('<p class="sub">補完句子：從提示選一個寫上去。</p>')
                s.add(f'<ol class="qs"><li>{s.z(sw["pre"])}<span class="bl" style="min-width:7em">{s.z(sw["opts"][0]) if s.T else ""}</span>{s.z(sw["post"])}<br><small class="idea">提示：{"／".join(s.z(x) for x in sw["opts"])}</small></li></ol>')

NAMES = {"words": "詞語", "zx": "字音字形", "jx": "句型"}
CSS = """
@font-face { font-family: Bpmf; src: url('file://%s') ; }
@page { size: 182mm 257mm; margin: 11mm 12mm; }
body { font-family: Bpmf; font-size: 14pt; line-height: 1.95; color: #111; margin: 0; }
h1 { font-size: 18pt; margin: 0 0 3mm; padding-bottom: 1mm; border-bottom: 2px solid #333; display: flex; align-items: flex-end; gap: 4mm; line-height: 1.6; }
h1 .ttl small { display: block; font-size: 12pt; font-weight: 400; }
h1 .nm i { display: inline-block; width: 30mm; border-bottom: 1.5px solid #333; }
h1 .tier { font-size: 11pt; border: 1.5px solid #333; border-radius: 50%%; width: 7mm; height: 7mm; display: inline-grid; place-items: center; line-height: 1; }
h1 .nm { font-size: 12pt; font-weight: 400; margin-left: auto; }
h2 { font-size: 14.5pt; margin: 4mm 0 1.5mm; padding: 0 3mm; background: #e9eef3; border-radius: 2mm; break-after: avoid; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h2 small { font-size: 12pt; font-weight: 400; margin-left: 3mm; color: #333; }
.qs { margin: 0; padding-left: 8mm; } .qs li { margin: .6mm 0; break-inside: avoid; }
.qs.two { columns: 1; }
.bl { display: inline-block; border-bottom: 1.5px solid #333; text-align: center; margin: 0 1mm; color: #c0392b; line-height: 1.6; vertical-align: baseline; }
.bank { border: 1.5px dashed #888; border-radius: 3mm; padding: 1mm 3mm; margin: 1mm 0 2mm; display: flex; flex-wrap: wrap; gap: 1mm 6mm; justify-content: center; }
.opts { display: inline-flex; gap: 6mm; margin-left: 4mm; } .op { padding: 0 2mm; }
.lopts { display: block; margin: 0 0 0 4mm; } .lop { display: block; } .lop b { display: inline-grid; place-items: center; width: 7mm; height: 7mm; margin-right: 2mm; }
.lop.ok b { border: 2px solid #c0392b; border-radius: 50%%; color: #c0392b; }
.op.ok { border: 2px solid #c0392b; border-radius: 50%%; }
.ans { color: #c0392b; }
.yn, .bx { display: inline-grid; place-items: center; width: 9mm; height: 9mm; border: 1.5px solid #333; margin-right: 2mm; color: #c0392b; vertical-align: middle; line-height: 1; }
.tag { font-size: 11pt; color: #555; margin-left: 2mm; }
.sense { display: flex; gap: 8mm; flex-wrap: wrap; padding: 1mm 3mm; background: #f5f5f5; border-radius: 2mm; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm 4mm; }
.pq { border: 1.5px solid #ccc; border-radius: 3mm; padding: 2mm; text-align: center; break-inside: avoid; }
.pq .opts { display: flex; flex-wrap: wrap; justify-content: center; gap: 1mm 3mm; margin: 1mm 0 0; font-size: 13pt; }
.pic svg { width: 100%%; height: auto; max-height: 28mm; } .pic { display: block; }
.pic.sm { width: 22mm; display: inline-block; vertical-align: middle; } .pic.sm svg { max-height: 16mm; }
.traces { display: grid; gap: 2mm; } .trace { display: flex; align-items: center; gap: 2mm; break-inside: avoid; }
.tw { width: 28mm; font-size: 14pt; }
.tb { display: inline-grid; place-items: center; width: 14mm; height: 14mm; border: 1.5px solid #555; font-size: 30pt; line-height: 1; color: #c0392b;
  background-image: linear-gradient(to right, transparent 49.5%%, #ddd 49.5%%, #ddd 50.5%%, transparent 50.5%%), linear-gradient(to bottom, transparent 49.5%%, #ddd 49.5%%, #ddd 50.5%%, transparent 50.5%%); -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.tb.g { color: #c8c8c8; } .tb.big { width: 16mm; height: 16mm; font-size: 32pt; }
.zrow { display: grid; grid-template-columns: 26mm repeat(3, 1fr); gap: 2mm; align-items: center; margin: 2mm 0; break-inside: avoid; }
.zid { font-size: 11pt; text-align: center; } .zid b { display: block; font-size: 24pt; }
.zc { display: grid; justify-items: center; gap: 1mm; border: 1.5px solid #ccc; border-radius: 2mm; padding: 1mm; }
.rad { font-size: 13pt; } .rad.big2 { font-size: 18pt; display: block; }
.ln { display: block; width: 90%%; border-bottom: 1.5px solid #333; min-height: 9mm; color: #c0392b; text-align: center; font-size: 13pt; }
.note { background: #fff8e1; padding: 1mm 3mm; border-radius: 2mm; margin: 1mm 0; font-size: 13pt; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.set { margin-left: 3mm; font-size: 13pt; color: #333; }
.rads { display: grid; grid-template-columns: repeat(2, 1fr); gap: 3mm; } .rad1 { border: 1.5px solid #ccc; border-radius: 2mm; padding: 1mm 2mm; display: flex; align-items: center; gap: 2mm; break-inside: avoid; }
.rad1 b { font-size: 22pt; } .rbox { flex: 1; min-height: 14mm; border-bottom: 1.5px solid #333; color: #c0392b; }
.same { display: flex; align-items: center; gap: 5mm; margin: 2mm 0; font-size: 20pt; break-inside: avoid; }
.demo { margin: 0; padding-left: 8mm; background: #f5f5f5; border-radius: 2mm; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.sub { margin: 2mm 0 0; font-weight: 700; font-size: 13pt; }
.idea { color: #777; font-size: 11pt; }
.lines { border-bottom: 1.5px solid #333; min-height: 11mm; margin: 1mm 0 2mm; }
.lines::after { content: ""; display: block; border-bottom: 1.5px solid #333; height: 11mm; }
.cards { display: flex; flex-wrap: wrap; gap: 3mm; align-items: center; margin: 1mm 0 2mm; } .card { border: 1.5px solid #555; border-radius: 2mm; padding: 0 3mm; } .card b { margin-right: 2mm; color: #2f6fb3; }
"""

def page(L, kind, tier, body, teacher):
    les = f'{zy.apply(L["no"], [])}〈{zy.apply(L["title"], [])}〉'; title = f'{NAMES[kind]}學習單'; les += "　教師版（紅字是答案）" if teacher else ""
    return (f'<!DOCTYPE html><html lang="zh-Hant-TW"><head><meta charset="utf-8"><style>{CSS % os.path.join(FONTS, "BpmfIansui_400Regular.ttf")}</style></head><body>'
            f'<h1><span class="ttl"><small>{html.escape(les)}</small>{html.escape(title)}</span><span class="nm">姓名：<i></i></span><span class="tier">{"甲" if tier == "std" else "乙"}</span></h1>{body}</body></html>')

async def render(jobs):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        for h, out in jobs:
            tmp = out + ".html"; open(tmp, "w", encoding="utf-8").write(h)
            await pg.goto("file://" + tmp); await pg.wait_for_timeout(400)
            await pg.pdf(path=out, prefer_css_page_size=True, print_background=True); os.remove(tmp)
        await b.close()

def main(lid):
    L, R, A = load(lid)
    out = os.path.join(ROOT, "sheets", lid); os.makedirs(out, exist_ok=True)
    jobs = []; made = {}
    for kind in ["words", "zx", "jx"]:
        for tier in ["std", "base"]:
            for teacher in [False, True]:
                S = Sheet(L, R, A, kind, tier, teacher); getattr(S, f"{kind}_{tier}")()
                if not S.out: continue
                fn = f"{kind}_{tier}{'_teacher' if teacher else ''}.pdf"
                jobs.append((page(L, kind, tier, "".join(S.out), teacher), os.path.join(out, fn)))
                made.setdefault(kind, {}).setdefault(tier, {})["t" if teacher else "s"] = f"sheets/{lid}/{fn}"
    asyncio.run(render(jobs))
    idx = os.path.join(ROOT, "sheets", "index.json")
    J = json.load(open(idx)) if os.path.exists(idx) else {}
    J[lid] = made; json.dump(J, open(idx, "w"), ensure_ascii=False, indent=1)
    print(lid, json.dumps(made, ensure_ascii=False))

if __name__ == "__main__":
    for lid in sys.argv[1:]: main(lid)
