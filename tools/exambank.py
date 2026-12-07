"""綜合練習（標準層）題庫：原題之外，自動補齊每個生字的寫國字、寫注音、造詞，
加上各課 lesson.py 的 FIX_MORE（改錯別字）、CIRCLE_MORE（選出適當的詞語）、OWN_MORE（造句），
字音字形的形近字（zx）也變成選擇題。每一大題設 pick：學生每次抽幾題（投影時全部顯示）。"""
PICK = {"wz": 10, "fix": 5, "zyword": 5, "circle": 5, "mc": 5, "mean": 3, "fillpick": 4}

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
