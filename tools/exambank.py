"""綜合練習（標準層）題庫：原題之外，自動補齊每個生字的寫國字、寫注音、造詞，
加上各課 lesson.py 的 FIX_MORE（改錯別字）、CIRCLE_MORE（選出適當的詞語）、OWN_MORE（造句），
字音字形的形近字（zx）也變成選擇題。每一大題設 pick：學生每次抽幾題（投影時全部顯示）。"""
PICK = {"wz": 15, "fix": 15, "zyword": 15, "circle": 15, "mc": 15, "mean": 15, "fillpick": 15}  # 老師：每大題抽 15 題
BASE_PICK = 15

def _split(word, ch):
    i = word.index(ch); return word[:i], word[i + 1:]

def build(L, fix_more, circle_more, own_more):
    ex = L["exam"]; types = [E["type"] for E in ex]
    cards = L["cards"]
    # 一、寫國字或注音：每個生字各一題「看注音寫國字」「看國字寫注音」
    wz = ex[types.index("wz")]; have = {(it["ans"] if it["ask"] == "char" else it["t"], it["ask"]) for it in wz["items"]}
    for c in cards:
        ch = c["c"]; words = [w for w in [c.get("word")] + list(c.get("zc", [])) if w and ch in w and len(w) <= 4]
        if not words: continue
        if (ch, "char") not in have:
            w = words[0]; pre, post = _split(w, ch); wz["items"].append({"pre": pre, "t": c["cz"], "post": post, "ask": "char", "ans": ch, "gen": 1})
        if (ch, "zy") not in have:
            w = words[1] if len(words) > 1 else words[0]; pre, post = _split(w, ch); wz["items"].append({"pre": pre, "t": ch, "post": post, "ask": "zy", "ans": c["cz"], "gen": 1})
    # 二、改錯別字
    fx = ex[types.index("fix")]; fx["items"] += [dict(x, gen=1) for x in fix_more]
    # 三、造詞：每個生字（第八課原本沒有這一大題，加在改錯別字後面）
    if "zyword" in types: zw = ex[types.index("zyword")]
    else: zw = {"sec": "造詞", "type": "zyword", "items": []}; ex.insert(types.index("fix") + 1, zw); types = [E["type"] for E in ex]
    have = {it["c"] for it in zw["items"]}
    zw["items"] += [{"c": c["c"], "z": c["cz"], "ref": (c.get("zc") or [c.get("word")])[0], "gen": 1} for c in cards if c["c"] not in have]
    # 四、選出適當的詞語（第八課原本沒有，加在造詞後面）
    if "circle" in types: ci = ex[types.index("circle")]
    else: ci = {"sec": "選出適當的詞語", "type": "circle", "items": []}; ex.insert(types.index("zyword") + 1, ci); types = [E["type"] for E in ex]
    ci["items"] += [{"s": x["s"], "opts": x["opts"], "ans": 0, "gen": 1} for x in circle_more]
    # 五、選出正確的答案：加上形近字（字音字形 zx）
    mc = ex[types.index("mc")]
    for z in L.get("zx", []):
        for s in z["items"]:
            a = s[s.index("{") + 1:s.index("}")]; mc["items"].append({"q": "選出要填的字：" + s.replace("{" + a + "}", "（　）"), "opts": [a] + [o for o in z["set"] if o != a], "ans": 0, "gen": 1})
    # 七、造句
    if own_more: ex[types.index("own")]["items"] += own_more
    # 大題重新編號：一、二、三……
    nums = "一二三四五六七八九十"
    for i, E in enumerate(ex):
        name = E["sec"].split("、", 1)[-1]; E["sec"] = f"{nums[i]}、{name}"
        if E["type"] in PICK and len(E["items"]) > PICK[E["type"]]: E["pick"] = PICK[E["type"]]


def build_base(L):
    """基礎層綜合練習題庫：每個必學字的聽字選字、部首、聽詞選詞、看圖選詞、補字，加上課文聽題選答、聽句子選詞、聽詞選注音與原本的題目。"""
    must = [c for c in L["cards"] if c["c"] in L["must"]]
    kw = {c["c"]: (L.get("mustkw", {}).get(c["c"]) or [c.get("kw") or c["word"], c.get("kwh") or ""]) for c in must}
    sets = {ch: z["set"] for z in L.get("zx", []) for ch in z["set"]}
    out = list(L["rvb"])
    def others(ch, pool, n=2):
        return [x for x in pool if x != ch][:n]
    mchars = [c["c"] for c in must]
    for i, c in enumerate(must):
        ch = c["c"]; w, h = kw[ch]; rot = mchars[i + 1:] + mchars[:i]
        conf = [x for x in sets.get(ch, []) if x != ch]
        out.append({"q": f"聽一聽，哪一個是「{ch}」？", "opts": [ch] + (conf + rot)[:2], "say": f"{ch}，{w}的{ch}"})
        if c.get("ropts"): out.append({"q": f"「{ch}」的部首是哪一個？", "opts": [o["g"] for o in c["ropts"]], "say": f"{ch}的部首是哪一個？"})
        rw = [kw[x][0] for x in rot]
        out.append({"q": f"聽一聽，哪一個詞是「{w}」？", "opts": [w] + rw[:2], "say": w})
        if c.get("pick") and c.get("pics"): out.append({"q": f"哪一張圖是「{c['pick'][0]}」？", "pics": [[a, b] for a, b in zip(c["pick"], c["pics"])], "say": c["pick"][0]})
        if h: out.append({"q": f"「{h}」的□要填哪一個字？", "opts": [ch] + (conf + rot)[:2], "say": w})
    for x in L.get("readb", []):
        out.append({"q": x["q"].replace("【", "").replace("】", ""), "pics": [list(o) for o in x["opts"]], "say": x["q"].replace("【", "").replace("】", "")})
    for x in L.get("listen", []):
        out.append({"q": "聽句子，選出聽到的詞。", "opts": x["opts"], "say": x["t"].replace("{", "").replace("}", "")})
    for x in L.get("zyw", []):
        out.append({"q": f"「{x['w']}」的注音是哪一個？", "opts": [x["z"]] + x["d"], "say": x["w"]})
    seen = set(); bank = []
    for x in out:
        key = (x["q"], x.get("say"))
        if key in seen: continue
        seen.add(key); bank.append(x)
    L["rvb"] = bank; L["rvbPick"] = BASE_PICK
