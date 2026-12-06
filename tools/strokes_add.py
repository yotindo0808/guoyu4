"""把生字的標準筆畫（每一筆的中線）從 hanzi-writer-data 取出，存到 tools/strokes/strokes.json。
用法：python3 tools/strokes_add.py <hanzi-writer-data 解開的資料夾> 課次 [課次…]
資料來源：Hanzi Writer Data（源自 Make Me a Hanzi，Arphic Public License，授權全文見 tools/strokes/ARPHICPL.TXT）。
座標轉成 0～1024、y 向下；每一筆重新取樣成 8 個點，檔案才小。"""
import json, math, os, sys, importlib.util
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "tools", "strokes", "strokes.json")
def resample(pts, n=8):
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; tot = sum(seg) or 1
    out = []
    for k in range(n):
        t = tot * k / (n - 1); i = 0
        while i < len(seg) - 1 and t > seg[i]: t -= seg[i]; i += 1
        a, b = pts[i], pts[min(i + 1, len(pts) - 1)]; f = 0 if not seg or seg[i] == 0 else min(1, t / seg[i])
        out += [round(a[0] + (b[0] - a[0]) * f), round(900 - (a[1] + (b[1] - a[1]) * f))]
    return out
def main():
    src, lids = sys.argv[1], sys.argv[2:]
    db = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
    for lid in lids:
        sp = importlib.util.spec_from_file_location("L", os.path.join(ROOT, "lessons_src", lid, "lesson.py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        for c in m.LESSON["cards"]:
            ch = c["c"]; f = os.path.join(src, ch + ".json")
            if not os.path.exists(f): print("沒有筆畫資料：", ch); continue
            db[ch] = [resample(md) for md in json.load(open(f, encoding="utf-8"))["medians"]]
    json.dump(db, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("共", len(db), "字")
main()
