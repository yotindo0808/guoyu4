/* ══════════ 四年級：標準層／基礎層兩條路徑 ══════════
   投影上課：同一套卡片，提問分基礎（👆）與標準（💬）兩種圖示。
   學生練習：老師在後台設定層級，學生畫面不顯示層級名稱。 */

/* ── 層級與報讀 ── */
function tier() {
  if (FORCE_TIER) return FORCE_TIER;
  if (proj()) return "proj";
  if (!LOCK) return load("demotier") === "base" ? "base" : "std";   /* 老師電腦示範時可切換 */
  const s = String(load("who") || "").trim();
  const t = CFG.tiers || {}; const v = (WHOK && t[WHOK]) || (s && t[s]) || t._default;
  return v === "base" ? "base" : "std";
}
/* 報讀等級：all 全部報讀；q 題目報讀、必學字不報讀；none 不報讀（老師在後台逐步關閉） */
function ttsLevel() {
  if (proj() || !LOCK) return load("demotts") || "all";
  if (ttsLocked()) return "none";
  const s = String(load("who") || "").trim(); const t = CFG.ttsLv || {};
  return (WHOK && t[WHOK]) || (s && t[s]) || t._default || "all";
}
const MUST = () => new Set((L && L.must) || []);
/* 資料字串轉 HTML：【字】必學字標橘色 */
function mk(t) { return String(t).replace(/【([^】]+)】/g, '<span class="must">$1</span>'); }
const unmark = t => String(t).replace(/[【】]/g, "");
/* 報讀文字：必學字不報讀時，把橘色字換成停頓，讓學生自己讀 */
function sayText(t) {
  let s = plainText(String(t).replace(/<span class="must">([^<]+)<\/span>/g, "【$1】"));
  if (ttsLevel() === "q") s = s.replace(/【[^】]+】/g, "，，");
  return s.replace(/[【】]/g, "");
}
/* 填空字串 "…{答案}…" → fillLine 用的 parts */
function bparts(t) { const out = []; String(t).split(/(\{[^}]*\})/).forEach(p => { if (!p) return; const m = p.match(/^\{([^}|]*)(?:\|([^}]*))?\}$/); if (m) out.push({ ans: m[1], h: m[2] || m[1] }); else out.push(mk(p)); }); return out; }
const blankless = t => String(t).replace(/\{([^}|]*)(?:\|[^}]*)?\}/g, "$1");
const IMG = n => `${LBASE}${cur.lesson}/img/${n}.svg`;
function pic(n, alt) { return `<img class="pic" src="${IMG(n)}" alt="${esc(alt || "")}" loading="lazy" draggable="false">`; }
/* 不顯示注音的字（題目在考讀音或寫字時用） */
const nz = t => `<span class="nozy">${t}</span>`;
const ICON_B = '<span class="qi qb" title="基礎提問" aria-label="基礎提問">👆</span>', ICON_S = '<span class="qi qs2" title="標準提問" aria-label="標準提問">💬</span>';

/* ── 自讀成功次數（學生按「我讀完了」）── */
function selfRead(label) { const q = qid(`自讀：${label}`); const r = REC[recKey()] || (REC[recKey()] = {}); const e = r[q.id] || (r[q.id] = { label: q.label, sec: curSec(), selfread: 0 }); return () => { e.selfread++; e.text = `自己讀完 ${e.selfread} 次`; }; }

/* ── 我會的字：看詞寫字累積答對三次，存在這台裝置（依學生名字分開）── */
const KNOWN_N = 3;
function knownKey() { return "known-" + (String(load("who") || "").trim() || "_"); }
function knownGet() { try { return JSON.parse(load(knownKey()) || "{}"); } catch (e) { return {}; } }
function knownHit(ch, word, wh) {
  if (proj()) return null; const k = knownGet(); const o = k[ch] || (k[ch] = { n: 0, w: word, wh, l: cur.lesson });
  o.n++; o.w = word; o.wh = wh; store(knownKey(), JSON.stringify(k)); return o;
}

/* ── 共用題型 ── */
/* 選擇題（第一個選項是答案，出題時打亂順序） */
/* 學生作答時題目順序打亂（對／不對、①② 這類固定選項的題目，避免答案有規律）；作答紀錄仍用原本題號 */
function stuOrder(a) { const p = a.map((x, i) => [x, i]); return proj() ? p : shuffle(p); }
function choiceShuf(stem, opts, label) { const o = shuffle(opts.map((t, k) => k)); return choiceQ(stem, o.map(k => opts[k]), o.indexOf(0), label); }
/* 選擇題：選項可配圖；o.auto 題目出現時自動報讀；o.self 自讀挑戰（先按「我讀完了」才能聽） */
function picQ(stem, opts, ans, label, o = {}) {
  const id = qid(label); const q = el("div", { class: "q qs picq" + (o.self ? " selfq" : "") });
  const st = el("div", { class: "stem" }, mk(stem)); const LET = "ABC"; const btns = []; let wrong = 0;
  const say = sayBtn(() => o.say ? o.say : sayText(mk(stem)), "唸題目"); const head = el("div", { class: "stemrow" }); head.append(say, st);
  if (o.self) {
    say.hidden = true; const done = selfRead(label);
    const b = el("button", { type: "button", class: "btn solid readdone only-stu" }, "我讀完了"); b.onclick = () => { done(); b.remove(); say.hidden = false; say.click(); };
    head.append(b);
  }
  const box = el("div", { class: "popts" + (opts.some(x => x[1]) ? " withpic" : "") });
  const order = o.keep ? opts.map((x, k) => k) : shuffle(opts.map((x, k) => k));
  order.forEach((k, i) => {
    const [t, p] = opts[k];
    const b = el("button", { type: "button", class: "popt" }, `<span class="olab">${LET[i]}</span>${p ? pic(p, unmark(t)) : ""}<span class="otx">${mk(t)}</span>`); btns.push([b, k]);
    const cell = el("div", { class: "pcell" }); cell.append(b, sayBtn(() => `${LET[i]}，${sayText(mk(t))}`, `唸選項 ${LET[i]}`)); box.append(cell);
    b.onclick = () => {
      if (proj()) { btns.forEach(([x]) => x.classList.remove("sel")); b.classList.add("sel"); return; }
      if (q.classList.contains("answered")) return;
      logAns(id, k === ans, `${LET[i]} ${unmark(t)}`);
      if (k === ans) { b.classList.add("ok"); q.classList.add("answered"); }
      else { b.classList.add("no", "shake"); setTimeout(() => b.classList.remove("shake"), 400); if (++wrong >= 2) { const r = btns.find(([x, kk]) => kk !== ans && !x.classList.contains("no")); if (r) r[0].classList.add("elim"); } }
    };
  });
  if (o.lead || o.after) { const lc = el("div", { class: "qlead" }); [].concat(o.lead || []).forEach(n => lc.append(n)); lc.append(head); [].concat(o.after || []).forEach(n => lc.append(n)); q.append(lc, box); } else q.append(head, box);
  q.reveal = () => { const r = btns.find(([, k]) => k === ans); r[0].classList.add("ok"); q.classList.add("revealed"); };
  q.autoSay = () => { if (o.auto && !proj() && ttsLevel() !== "none" && !o.self) setTimeout(() => { if (q.isConnected) say.click(); }, 350); };
  return q;
}
function picSlide(stem, opts, ans, label, o) { const q = picQ(stem, opts, ans, label, o); const s = slide("", q); s.reveal = q.reveal; s.onshow = q.autoSay; return s; }
/* 聽一聽再選：大喇叭＋三個字／詞卡 */
function listenQ(sayWhat, opts, ans, label, o = {}) {
  const id = qid(label); const q = el("div", { class: "q lq" }); let wrong = 0;
  const big = sayBtn(() => sayWhat, "再聽一次"); big.classList.add("bigsay");
  const row = el("div", { class: "lqhead" }); row.append(big, el("span", { class: "hint" }, o.hint || "聽一聽，按出正確的答案。"));
  const box = el("div", { class: "lopts" }); const btns = [];
  shuffle(opts.map((x, k) => k)).forEach(k => {
    const b = el("button", { type: "button", class: "lopt" + (o.cls ? " " + o.cls : "") }, o.html ? o.html(opts[k]) : nz(opts[k])); btns.push([b, k]); box.append(b);
    b.onclick = () => { if (proj()) { btns.forEach(([x]) => x.classList.remove("sel")); b.classList.add("sel"); return; } if (q.classList.contains("answered")) return; logAns(id, k === ans, typeof opts[k] === "string" ? opts[k] : opts[k][0]);
      if (k === ans) { b.classList.add("ok"); q.classList.add("answered"); } else { b.classList.add("no", "shake"); setTimeout(() => b.classList.remove("shake"), 400); if (++wrong >= 2) { const r = btns.find(([x, kk]) => kk !== ans && !x.classList.contains("no")); if (r) r[0].classList.add("elim"); } } };
  });
  q.append(row, box); q.reveal = () => btns.find(([, k]) => k === ans)[0].classList.add("ok");
  q.autoSay = () => { if (!proj() && ttsLevel() !== "none") setTimeout(() => { if (q.isConnected) big.click(); }, 350); };
  return q;
}
function listenSlide(sayWhat, opts, ans, label, o) { const q = listenQ(sayWhat, opts, ans, label, o); const st = o && o.stem ? (o.stem instanceof Node ? o.stem : el("div", { class: "stem", style: "text-align:center" }, o.stem)) : null; const s = slide("", st, q); s.reveal = q.reveal; s.onshow = q.autoSay; return s; }

/* 填空＋詞庫（一頁一句） */
function bankSlides(items, bank, label, o = {}) {
  const lk = {}; bank.forEach(b => lk[b] = b);
  return items.map((t, i) => {
    const ctx = {}; const line = fillLine(bparts(t), [], ctx, `${label}${i + 1}`); const stem = el("div", { class: "big-line" }); stem.append(line);
    const chips = bankBox(bank.map(b => ({ t: b, h: b })), ctx);
    const s = slide("", o.kick ? kick(o.kick[i]) : null, sayRow(stem), stem, el("div", { style: "height:.8em" }), chips);
    s.onshow = () => { ctx.slideBlanks = line.blanks; const b = line.blanks.find(x => !x.classList.contains("ok")); if (b) b.click(); };
    s.reveal = () => revealBlanks(line.blanks, lk); return s;
  });
}
/* 開放題：句框＋自我檢核（自閉症學生：指示語字面明確） */
function frameSlide(q, frame, ref, label, checks) {
  const stem = el("div", { class: "stem" }, mk(q));
  const fr = el("div", { class: "frame" }, `<span class="flab">句框</span>${esc(frame)}`);
  const w = writeBox(label); const ta = w.querySelector("textarea"); ta.placeholder = frame;
  const ck = el("div", { class: "selfck only-stu" }); ck.append(el("div", { class: "hint" }, "寫完檢查："), checklist(checks || ["有用到句框", "句子有寫完", "有標點符號"]));
  const s = slide("", sayRow(stem), stem, fr, w, ck, refBox(esc(ref))); return s;
}
/* 是非／對錯判斷 */
function ynSlide(stemHtml, ans, label, labels = ["用得對", "用得不對"]) {
  const r = pickRow(labels, ans ? 0 : 1, label, "yn"); const stem = el("div", { class: "stem big-line" }, stemHtml);
  const s = slide("", sayRow(stem), stem, el("div", { class: "ynrow" }, ""), r); s.querySelector(".ynrow").append(r); s.reveal = r.reveal; return s;
}

/* ── 寫字格（描寫、看詞寫字共用）：逐步提示＋手寫辨識，寫完讓學生點選自己寫的字 ── */
function inkPad(o) {
  const box = el("div", { class: "ipad" }); const size = Math.max(170, Math.min(260, Math.floor(innerHeight * .32)));
  const cv = el("canvas", { width: String(size * 2), height: String(size * 2), "aria-label": "寫字格，用手指或觸控筆寫" }); cv.style.width = cv.style.height = size + "px"; cv.style.touchAction = "none";
  const g = cv.getContext("2d"); g.scale(2, 2); let ink = [], stroke = null, t0 = 0, hint = 0, fails = 0;
  const FONT = `${size * .8}px "L${cur.lesson}", "IansuiUI", serif`;
  const base = () => {
    g.clearRect(0, 0, size, size); g.fillStyle = "#fff"; g.fillRect(0, 0, size, size);
    g.strokeStyle = "#e3b9b2"; g.lineWidth = 1; g.setLineDash([6, 6]); g.beginPath(); g.moveTo(size / 2, 0); g.lineTo(size / 2, size); g.moveTo(0, size / 2); g.lineTo(size, size / 2); g.moveTo(0, 0); g.lineTo(size, size); g.moveTo(size, 0); g.lineTo(0, size); g.stroke(); g.setLineDash([]);
    g.strokeStyle = "#c97a6d"; g.lineWidth = 2; g.strokeRect(1, 1, size - 2, size - 2);
    if (hint && o.ch) {
      g.save(); g.beginPath();
      if (hint === 1) { if (o.st === "上下" || o.st === "上中下") g.rect(0, 0, size, size * .5); else g.rect(0, 0, size * .5, size); } else g.rect(0, 0, size, size);
      g.clip(); g.fillStyle = "#cfd8d6"; g.font = FONT; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(o.ch, size / 2, size / 2 + size * .03); g.restore();
    }
    ink.forEach(s => { g.strokeStyle = "#1f6560"; g.lineWidth = Math.max(6, size / 30); g.lineCap = g.lineJoin = "round"; g.beginPath(); g.moveTo(s[0][0], s[1][0]); for (let k = 1; k < s[0].length; k++) g.lineTo(s[0][k], s[1][k]); g.stroke(); });
  };
  base();
  const pt = e => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * size / r.width, (e.clientY - r.top) * size / r.height]; };
  cv.onpointerdown = e => { e.stopPropagation(); if (!t0) t0 = Date.now(); const [x, y] = pt(e); stroke = [[x], [y], [Date.now() - t0]]; cv.setPointerCapture(e.pointerId); };
  cv.onpointermove = e => { if (!stroke) return; const [x, y] = pt(e); const n = stroke[0].length - 1; g.strokeStyle = "#1f6560"; g.lineWidth = Math.max(6, size / 30); g.lineCap = g.lineJoin = "round"; g.beginPath(); g.moveTo(stroke[0][n], stroke[1][n]); g.lineTo(x, y); g.stroke(); stroke[0].push(x); stroke[1].push(y); stroke[2].push(Date.now() - t0); };
  cv.onpointerup = cv.onpointercancel = e => { e.stopPropagation(); if (stroke && stroke[0].length > 1) ink.push(stroke); stroke = null; };
  const cands = el("div", { class: "cands", "aria-live": "polite" });
  const res = el("div", { class: "pres", "aria-live": "polite" });
  const clr = el("button", { type: "button", class: "btn" }, "擦掉"); clr.onclick = () => { ink = []; t0 = 0; base(); cands.innerHTML = ""; };
  const done = el("button", { type: "button", class: "btn solid" }, "寫好了");
  const hb = el("button", { type: "button", class: "btn" }, "提示");
  hb.onclick = () => { hint = Math.min(2, hint + 1); hb.textContent = hint === 1 ? "再一個提示" : "提示"; hb.disabled = hint >= 2; base(); box.hints = hint; };
  done.onclick = async () => {
    if (!ink.length) { res.innerHTML = '<span class="nomsg">先在格子裡寫字。</span>'; return; }
    /* 有指定要寫的字：字形要先過關（筆畫數、每一筆的位置），過關才列出候選字讓學生點自己寫的字 */
    if (o.ch) {
      cands.innerHTML = '<span class="hint">檢查中……</span>';
      const lenient = fails >= HW_LENIENT_AFTER;
      const r = await hwJudge(o.ch, ink, size, size, { lenient });
      if (!r.shape) { fails++; cands.innerHTML = fails === HW_LENIENT_AFTER ? '<span class="hint">已經寫了三次，下一次會放寬一點，寫清楚就好。</span>' : ""; o.onPick("（字形不工整）", hint, r.how); ink = []; t0 = 0; base(); return; }
      if (!r.list) { cands.innerHTML = ""; o.onPick(o.ch, hint, ""); return; }
      const list = r.list.slice(0, 5);
      if (!list.length) { cands.innerHTML = '<span class="hint">電腦認不出來，擦掉再寫一次。</span>'; return; }
      cands.innerHTML = ""; cands.append(el("span", { class: "hint" }, "你寫的是哪一個字？按一下："));
      list.forEach(c => { const b = el("button", { type: "button", class: "chip big" }, nz(c)); b.onclick = () => { if (c !== o.ch) fails++; o.onPick(c, hint, c === o.ch ? "" : `你選的是「${c}」`); }; cands.append(b); });
      return;
    }
    cands.innerHTML = '<span class="hint">看看你寫的是哪一個字……</span>';
    let list = [];
    try { list = (await hwRecognize(ink, size, size)).filter(c => [...c].length === 1).slice(0, 5); } catch (e) { list = []; }
    if (o.ch && !list.includes(o.ch) && o.pool) list = list.slice(0, 4);
    if (!list.length) { cands.innerHTML = '<span class="hint">電腦認不出來，擦掉再寫一次，或請老師來看。</span>'; return; }
    cands.innerHTML = ""; cands.append(el("span", { class: "hint" }, "你寫的是哪一個字？按一下："));
    list.forEach(c => { const b = el("button", { type: "button", class: "chip big" }, nz(c)); b.onclick = () => o.onPick(c, hint); cands.append(b); });
  };
  const btns = tools(done, clr); if (o.hints) btns.append(hb);
  box.append(cv, btns, cands, res); box.res = res; box.reset = () => { clr.onclick(); res.innerHTML = ""; }; box.lock = () => { box.classList.add("pdone"); [done, clr, hb].forEach(b => b.disabled = true); cands.innerHTML = ""; };
  return box;
}

/* ── 生字教學卡用：造詞卡、跳到字音字形 ── */
let BACK = null;
const hlc = (w, ch) => String(w).replace(new RegExp(ch + "[\\u{E0100}-\\u{E01EF}]?", "u"), m => `<b class="tc">${m}</b>`);
function zcard(x, ch, open, onOpen) {
  const card = el("button", { type: "button", class: "zcard" + (x.k || open ? " open" : "") + (x.k ? " kw" : "") + (x.mine ? " mine" : "") + (x.n ? " chk" : ""), "aria-label": x.k || open ? plainText(x.w) : "翻開詞語" });
  const hint = el("span", { class: "zh" }); if (x.pic) hint.innerHTML = pic(x.pic, ""); else hint.textContent = x.e || "";
  card.append(hint, el("span", { class: "zx" }, "？"), el("span", { class: "zw" }, hlc(x.w, ch)));
  card.onclick = () => { card.classList.add("open"); if (HAS_TTS) { stopSpeak(); speak(plainText(x.w)); } if (onOpen) onOpen(card); };
  return card;
}
function zxSecName(id) { if (id === "cmp") return "比一比"; if (id === "poly") return "多音字"; return `${id}家族`; }
function backBtn() {
  if (!BACK) return null; const b0 = BACK;
  const b = el("button", { type: "button", class: "btn solid backbtn", "aria-label": `回到生字「${b0.c}」` }, `↩ <span class="nozy">${b0.c}</span>`);
  b.onclick = () => { BACK = null; jumpTo(b0.tab, b0.sec, b0.i); };
  return b;
}

function zyCol(z) {
  /* 直式注音：符號由上往下排，二三四聲標在右側，輕聲點在上方 */
  const lt = z.startsWith("˙"), b = z.replace(/^˙/, ""), t = /[ˊˇˋ]$/.test(b) ? b.slice(-1) : "", sy = t ? b.slice(0, -1) : b;
  return `<span class="zs">${lt ? '<i class="zl">˙</i>' : ""}${[...sy].map(c => `<i>${c}</i>`).join("")}</span>${t ? `<span class="zt">${t}</span>` : ""}`;
}
/* ── 照樣寫（綜合練習）：三種難度，學生可以自己選；作答紀錄註明用哪一種
   ★★★ 自己完成：口說或打字，老師確認
   ★★  詞卡組句：給一組詞卡（有用不到的），按詞卡放進（　），組成通順的句子
   ★   看提示選詞：每個（　）標出要放「什麼東西／怎麼樣……」，各自從三個詞裡選一個 ── */
function copyLevelSlide(x, k, n) {
  const lab = `${k}${n + 1}`; const parts = x.stem.split("（　）"); const N = parts.length - 1;
  const C = ["b1", "b2", "b3", "b4"];
  const body = el("div", { class: "cplv" });
  const tabs = el("div", { class: "cpseg" }); const LV = [["hi", "★★★ 自己完成"], ["mid", "★★ 詞卡組句"], ["lo", "★ 看提示選詞"]];
  let cur = "";
  const show = lv => { cur = lv; tabs.querySelectorAll("button").forEach(b => b.classList.toggle("on", b.dataset.lv === lv)); body.innerHTML = ""; body.append(lv === "hi" ? hi() : lv === "mid" ? mid() : lo()); };
  LV.forEach(([v, t]) => { const b = el("button", { type: "button", "data-lv": v }, t); b.onclick = () => show(v); tabs.append(b); });
  const sentence = arr => parts.map((p, i) => p + (i < N ? (arr[i] ?? "") : "")).join("");
  function hi() {
    const re = new RegExp(x.re || "."); const d = el("div", { class: "cplvb" });
    const p = produce({ modes: ["say", "type"], label: `${lab}（自己完成）`, answer: x.ref.replace(/[（）]/g, ""), check: t => re.test(t) ? { st: "check", msg: "老師會再確認" } : { st: "no", msg: `要照「${x.stem.replace(/（　）/g, "〔　〕")}」的樣子` } });
    d.append(el("div", { class: "inst" }, "看上面的例子，自己說一句或打一句。"), p); return d;
  }
  function mid() {
    const d = el("div", { class: "cplvb" }); const fill = Array(N).fill(null); const q = qid(`${lab}（詞卡組句）`);
    const line = el("div", { class: "stem big-line cpline" }); const res = el("div", { class: "pres", "aria-live": "polite" });
    const pool = el("div", { class: "bank" }); const btns = shuffle(x.cards.slice()).map(w => { const b = el("button", { type: "button", class: "chip" }, w); b.onclick = () => { const i = fill.indexOf(null); if (i < 0) return; fill[i] = w; b.disabled = true; paint(); }; pool.append(b); return b; });
    const paint = () => { line.innerHTML = ""; parts.forEach((p, i) => { line.append(p); if (i < N) { const sp = el("button", { type: "button", class: "cpslot" + (fill[i] ? " full" : "") }, fill[i] || "　　"); sp.onclick = () => { if (!fill[i] || d.classList.contains("answered")) return; btns.find(b => b.textContent === fill[i] && b.disabled).disabled = false; fill[i] = null; paint(); res.innerHTML = ""; }; line.append(sp); } });
      if (!fill.includes(null)) { const ok = x.ok.some(o => o.every((w, i) => w === fill[i])); logAns(q, ok, sentence(fill)); if (ok) { d.classList.add("answered"); res.innerHTML = '<span class="okmsg">√ 通順！唸唸看。</span>'; res.append(sayBtn(sentence(fill), "唸句子")); } else res.innerHTML = '<span class="nomsg">唸唸看，好像不太通順。按（　）裡的詞可以拿出來重放。</span>'; } };
    paint(); d.append(el("div", { class: "inst" }, "按詞卡，依序放進（　）裡。有些詞卡用不到。"), line, pool, res); return d;
  }
  function lo() {
    const d = el("div", { class: "cplvb" }); const pick = Array(N).fill(null); const q = qid(`${lab}（看提示選詞）`);
    const line = el("div", { class: "stem big-line cpline" }); const res = el("div", { class: "pres", "aria-live": "polite" });
    const cols = el("div", { class: "cpcols" });
    const paint = () => { line.innerHTML = ""; parts.forEach((p, i) => { line.append(p); if (i < N) line.append(el("span", { class: `cpslot full ${C[i % 4]}` }, pick[i] || x.blocks[i])); }); };
    x.fill.forEach((opts, i) => { const c = el("div", { class: "cpcol" }); c.append(el("div", { class: `blk ${C[i % 4]}` }, x.blocks[i]));
      shuffle(opts.slice()).forEach(w => { const b = el("button", { type: "button", class: "chip" }, w); b.onclick = () => { if (d.classList.contains("answered")) return; c.querySelectorAll(".chip").forEach(z => z.classList.remove("sel")); b.classList.add("sel"); pick[i] = w; paint(); check(); }; c.append(b); }); cols.append(c); });
    const check = () => { if (pick.includes(null)) return; const ok = pick.every((w, i) => w === x.fill[i][0]); logAns(q, ok, sentence(pick));
      if (ok) { d.classList.add("answered"); res.innerHTML = '<span class="okmsg">√ 通順！唸唸看。</span>'; res.append(sayBtn(sentence(pick), "唸句子")); } else res.innerHTML = '<span class="nomsg">唸唸看，哪一個詞放得不對？換換看。</span>'; };
    paint(); d.append(el("div", { class: "inst" }, "每一格要放的東西不一樣，看顏色，從下面各選一個詞。"), line, cols, res); return d;
  }
  const s = slide("", kick(k), el("div", { class: "stem big-line" }, `${n + 1}. ${x.orig}`), el("div", { class: "stem big-line" }, `• ${x.stem}`), tabs, body);
  s.dataset.nofit = "1"; show("hi");
  s.reveal = () => { body.innerHTML = ""; body.append(refBox(esc(x.ref))); };
  return s;
}
/* ── 改錯字：先在句子裡按出錯字（圈起來），再寫出正確的字 ── */
function fixSlide(x) {
  const id = qid(`改錯字（找錯字）：${plainText(x.s)}`); let found = false;
  const line = el("div", { class: "stem big-line fixline" }); const msg = el("div", { class: "gcres", "aria-live": "polite" });
  const p = produce({ label: `改錯字：${plainText(x.s)}`, answer: x.ans, check: t => t === x.ans ? { st: "ok" } : { st: "no", msg: "不是這個字" } });
  const pw = el("div", { class: "fixw", hidden: "" }); pw.append(el("div", { class: "inst" }, "寫出正確的字："), p);
  const wrong = plainText(x.wrong);
  GR(x.s).forEach(g => { const ch = g[0]; if (/[，。、！？：；「」]/.test(ch)) { line.append(g); return; }
    const b = el("span", { class: "fz" }, g);
    if (ch === wrong && x.wzy) { b.classList.add("fzw"); b.innerHTML = `<span class="fzc">${ch}</span><span class="fzz" aria-hidden="true">${zyCol(x.wzy)}</span>`; }
    b.onclick = () => { if (found) return;
      if (ch === wrong) { found = true; b.classList.add("circ"); msg.innerHTML = '<span class="okmsg">√ 找到了！</span>'; if (!proj()) logAns(id, true, ch); pw.hidden = false; }
      else { msg.innerHTML = `<span class="nomsg">「${ch}」沒有寫錯，再找找看。</span>`; b.classList.add("shake"); setTimeout(() => b.classList.remove("shake"), 400); if (!proj()) logAns(id, false, ch); } };
    line.append(b); });
  /* 報讀：錯字照注音（正確字的音）唸，例如「拂經」唸成「佛經」，學生才聽得出原本要寫的詞 */
  const say = sayBtn(() => plainText(x.s).replace(wrong, plainText(x.ans)), "唸句子");
  const row = el("div", { class: "fixsay" }); row.append(say, line);
  const s = slide("", kick("改錯字"), el("div", { class: "inst" }, "句子裡有一個錯字，先按出錯的字。"), row, msg, pw);
  s.dataset.nofit = "1";
  s.reveal = () => { line.querySelectorAll(".fz").forEach(b => { if (b.textContent[0] === wrong) b.classList.add("circ"); }); pw.hidden = false; p.reveal && p.reveal(); };
  return s;
}

/* 學生：字族文圈一圈（按出同一家的字，按錯會提示） */
function circleSlide(F) {
  const set = new Set(F.fam.map(x => plainText(x[0]))); const q = qid(`字族文圈一圈：${F.id}家族`);
  const box = el("div", { class: "poem" }); const msg = el("div", { class: "segmsg", "aria-live": "polite" }); let need = 0, got = 0;
  F.poem.forEach(line => { const p = el("div", { class: "pline" }); GR(line).forEach(g => { const ch = g[0]; const b = el("span", { class: "pz fm" }, g);
    if (set.has(ch)) need++;
    if (!/[，。？！、]/.test(ch)) b.onclick = () => { if (b.classList.contains("circ")) return;
      if (set.has(ch)) { b.classList.add("circ"); got++; msg.innerHTML = got >= need ? '<span class="okmsg">√ 全部找到了！</span>' : `<span class="okmsg">√ 找到 ${got} 個，還有 ${need - got} 個。</span>`; if (got >= need) { logAns(q, true, `${got}個`); box.classList.add("answered"); } }
      else { b.classList.add("shake"); setTimeout(() => b.classList.remove("shake"), 400); msg.innerHTML = `<span class="nomsg">「${ch}」不是${F.id}家族的字，再找找看。</span>`; logAns(q, false, ch); } };
    p.append(b); }); box.append(p); });
  const sr = el("div", { class: "sayrow" }); sr.append(sayBtn(() => plainText(F.poem.join("")), "唸字族文"));
  const s = slide("", kick(`${F.id}家族：圈一圈`), el("div", { class: "inst" }, `讀一讀，按出有「${F.id}」的字。`), sr, box, msg); s.dataset.nofit = "1";
  s.reveal = () => box.querySelectorAll(".pz").forEach(b => { if (set.has(b.textContent[0])) b.classList.add("circ"); }); return s;
}
/* 基礎層：字族配對（聽一句字族文，選出句子裡的字） */
function famPickSlides(F) {
  const fam = F.fam.map(x => plainText(x[0]));
  return F.poem.map(line => { const t = plainText(line); const ch = fam.find(c => t.includes(c)); if (!ch) return null;
    const others = shuffle(fam.filter(c => c !== ch)).slice(0, 2);
    const stem = el("div", { class: "stem big-line" }, nz(t.split(ch).join("□")));
    return listenSlide(t, [ch, ...others], 0, `字族配對：${ch}`, { cls: "bigc", stem, hint: "聽一聽，□裡是哪一個字？" }); }).filter(Boolean);
}

/* ── 照樣寫：每個空格有詞庫，點詞放進空格，也可以自己打 ── */
function phraseSlide(p, i) {
  const w = writeBox(typeof i === "string" ? `照樣寫${i}` : `照樣寫${i + 1}`); const ta = w.querySelector("textarea");
  const line = el("div", { class: "stem big-line" }); const blanks = [];
  p.stem.forEach(x => { if (x === 0) { const b = el("span", { class: "pblank" }, "〔　〕"); blanks.push(b); line.append(b); } else line.append(x); });
  const banks = el("div", { class: "pbanks" });
  (p.banks || []).forEach((bk, k) => { const r = el("div", { class: "pbrow" }); r.append(el("span", { class: "pbn" }, "〔" + (k + 1) + "〕"));
    bk.forEach(t => { const c = el("button", { type: "button", class: "chip" }, t); c.onclick = () => { const b = blanks[k]; if (!b) return; b.dataset.v = t; b.textContent = t; b.classList.add("on");
      let n = 0; if (blanks.every(x => x.dataset.v)) { ta.value = p.stem.map(x => x === 0 ? blanks[n++].dataset.v : x).join(""); ta.onchange(); } }; r.append(c); });
    banks.append(r); });
  return slide("", kick(p.pat), el("div", { class: "stem big-line" }, `課文：${p.orig}`), p.hint ? el("div", { class: "inst" }, "💡 " + p.hint) : null, line, banks, el("div", { class: "inst" }, "也可以自己寫："), w, refBox(esc(p.ref)));
}

/* ── 字音字形教學：以字帶字、字族文、比一比 ── */
const GR = t => String(t).match(/.[\u{E0100}-\u{E01EF}]?/gu) || [];
function famSlide(F) {
  const box = el("div", { class: "fam" });
  box.append(el("div", { class: "famc nozy" }, F.id));
  const grid = el("div", { class: "famg" });
  F.fam.forEach(([ch, r, m, mid], k) => {
    const pc = plainText(ch); const ws = (F.ws || [])[k] || [];
    const card = el("button", { type: "button", class: "famk" + (pc === plainText(F.from) ? " from open" : "") });
    card.innerHTML = `<span class="ff nozy"><b class="fr">${r}</b>＋${mid ? mid + "＋" : ""}${F.id}</span><span class="fe nozy">＝</span><span class="fch">${ch}</span><span class="fq">？</span><span class="fm">和${m}有關</span>${ws.length ? `<span class="fws">${ws.join("、")}</span>` : ""}`;
    card.onclick = () => { card.classList.add("open"); if (HAS_TTS) { stopSpeak(); speak(pc + "，" + ws.map(plainText).join("，")); } };
    grid.append(card);
  });
  const all = el("button", { type: "button", class: "btn stepbtn", "aria-label": "全部翻開", title: "全部翻開" }, "👀"); all.onclick = () => { const ks = [...grid.querySelectorAll(".famk:not(.from)")]; const on = ks.every(x => x.classList.contains("open")); ks.forEach(x => x.classList.toggle("open", !on)); };
  box.append(grid);
  const s = slide("", kick(`${F.id}家族`), box, tools(all)); s.dataset.nofit = "1"; return s;
}
function poemSlide(F) {
  const set = new Set(F.fam.map(x => plainText(x[0])));
  const box = el("div", { class: "poem" });
  F.poem.forEach(line => { const p = el("div", { class: "pline" }); GR(line).forEach(g => { const ch = g[0]; const b = el("span", { class: "pz" + (set.has(ch) ? " fm" : "") }, g); if (set.has(ch)) b.onclick = () => b.classList.add("circ"); p.append(b); }); box.append(p); });
  const all = el("button", { type: "button", class: "btn stepbtn", "aria-label": "圈出全部", title: "圈出全部" }, "👀"); all.onclick = () => { const ks = [...box.querySelectorAll(".pz.fm")]; const on = ks.every(x => x.classList.contains("circ")); ks.forEach(x => x.classList.toggle("circ", !on)); };
  const sr = el("div", { class: "sayrow" }); sr.append(sayBtn(() => plainText(F.poem.join("")), "唸字族文"));
  const s = slide("", kick(`${F.id}家族 字族文`), sr, box, tools(all)); s.dataset.nofit = "1"; return s;
}
function cmpSlide(C) {
  const box = el("div", { class: "cmp" });
  C.pair.forEach(([ch, l, r], k) => {
    const d = el("div", { class: "cmpk" });
    d.innerHTML = `<div class="cch nozy">${ch}</div><div class="cf nozy">${l}＋<b class="${k ? "diff" : ""}">${r}</b></div><div class="cws">${(C.ws[k] || []).join("、")}</div>`;
    box.append(d);
  });
  return slide("", kick("形近字比一比"), box, peekBox(C.note, "def"));
}

/* ── 必學字五步驟 ── */
function mustSlides(c) {
  const W = L.mustkw[c.c] || [c.word, c.pwh]; const others = L.cards.filter(x => x.c !== c.c);
  const head = t => el("div", { class: "mhead" }, `<span class="mstep">${t}</span>`);
  /* ① 聽字選字 */
  const pool = shuffle(others.map(x => x.c)).slice(0, 2);
  const s1 = listenSlide(`${c.c}，${W[0]}的${c.c}`, [c.c, ...pool], 0, `聽字選字：${c.c}`, { cls: "bigc", stem: head("① 聽一聽，選出這個字") });
  /* ② 看圖選詞 */
  const s2 = picSlide(`看圖，選出對的詞語。`, c.pick.map((w, k) => [w, null]), 0, `看圖選詞：${c.c}`, { keep: false, lead: [head("② 看圖選詞")], after: [el("div", { class: "bigpic" }, pic(c.pic, c.pick[0]))] });
  /* ③ 拼組部件 */
  const s3 = slide("", head("③ 拼出這個字"), assemble(c));
  /* ④ 描寫 */
  const s4 = traceSlide(c, head("④ 照著寫寫看"));
  /* ⑤ 看詞寫字 */
  const s5 = wordWriteSlide(c, W[0], W[1], `看詞寫字：${c.c}`, head("⑤ 看詞寫字"));
  return [s1, s2, s3, s4, s5];
}
function traceSlide(c, head) {
  const q4 = qid(`描寫：${c.c}`); const r4 = el("div");
  /* 旁邊已經有範字可以看，寫字格就不再給提示；範字用部件分色的彩色生字（課文解鎖後才有，沒有時用一般國字） */
  const p4 = inkPad({ ch: c.c, st: c.st, hints: false, onPick: (ch, h, how) => { const ok = ch === c.c; logAns(q4, ok, ch + (h ? `（用了${h}個提示）` : "")); if (ok) { p4.lock(); p4.res.innerHTML = '<span class="okmsg">√ 寫對了！</span>'; r4.classList.add("answered"); } else p4.res.innerHTML = `<span class="nomsg">還不太對${how ? "：" + how : ""}。</span>看看左邊的字，再寫一次。`; } });
  const model = el("div", { class: "model" + (c.img ? " mcolor" : "") }, c.img ? `<img class="mimg" src="${c.img}" alt="${c.c}">` : `<span class="mch nozy">${c.c}</span>`);
  const w4 = el("div", { class: "wrow" }); w4.append(model, p4); r4.append(w4);
  const s4 = slide("", head, el("div", { class: "inst" }, "看左邊的字，在格子裡寫一次。"), r4); s4.dataset.nofit = "1";
  return s4;
}
function wordWriteSlide(c, word, wh, label, head) {
  const q = qid(label); const r = el("div"); let got = false;
  const sw = el("div", { class: "wword" }, nz(wh.replace("□", '<span class="cpb">□</span>')));
  const sb = sayBtn(() => `${word}的${c.c}`, "唸給我聽"); sb.classList.add("bigsay");
  const p = inkPad({ ch: c.c, st: c.st, hints: false, onPick: (ch, h, how) => {
    const ok = ch === c.c; logAns(q, ok, ch);
    if (ok) { p.lock(); r.classList.add("answered"); if (!got) { got = true; const o = knownHit(c.c, word, wh); const n = o ? Math.min(o.n, KNOWN_N) : 0; p.res.innerHTML = `<span class="okmsg">√ 寫對了！</span>` + (o ? (o.n >= KNOWN_N ? `<div class="known">🌟「${nz(c.c)}」收進「我會的字」了！</div>` : `<div class="hint">再答對 ${KNOWN_N - n} 次，就能收進「我會的字」。</div>`) : ""); } }
    else p.res.innerHTML = `<span class="nomsg">還不太對${how ? "：" + how : ""}。</span>再寫一次。`;
  } });
  const top = el("div", { class: "wwtop" }); top.append(sb, sw); r.append(top, p);
  const s = slide("", head || null, el("div", { class: "inst" }, "聽一聽，寫出□裡的字。"), r); s.dataset.nofit = "1"; return s;
}
/* 拼組部件：依序按出部件 */
function assemble(c) {
  const q = qid(`拼組部件：${c.c}`); const box = el("div", { class: "asm" }); let pos = 0, wrong = 0, done = false;
  const lay = c.parts.length === 3 ? "l3" : (c.st === "上下" ? "tb" : "lr");
  const slots = el("div", { class: "aslots " + lay }); const ss = c.parts.map(() => { const d = el("span", { class: "aslot" }, ""); slots.append(d); return d; });
  const res = el("div", { class: "pres", "aria-live": "polite" });
  const tiles = el("div", { class: "atiles" });
  shuffle([...c.parts, ...c.pd]).forEach(p => {
    const b = el("button", { type: "button", class: "atile nozy" }, p);
    b.onclick = () => { if (done || proj() && false) return; const ok = p === c.parts[pos];
      if (ok) { ss[pos].textContent = p; ss[pos].classList.add("on"); b.disabled = true; pos++; res.innerHTML = "";
        if (pos >= c.parts.length) { done = true; if (!wrong) logAns(q, true, c.c); else logAns(q, true, c.c); box.classList.add("answered"); res.innerHTML = `<span class="okmsg">√ 拼好了！是「${nz(c.c)}」。</span>`; slots.classList.add("whole"); slots.setAttribute("data-c", c.c); } }
      else { wrong++; logAns(q, false, p); b.classList.add("no", "shake"); setTimeout(() => b.classList.remove("no", "shake"), 500); res.innerHTML = `<span class="nomsg">「${nz(p)}」不在這個字裡，再找找看。</span>`; }
    };
    tiles.append(b);
  });
  const reset = el("button", { type: "button", class: "btn" }, "重來"); reset.onclick = () => { if (done) return; pos = 0; ss.forEach(s => { s.textContent = ""; s.classList.remove("on"); }); tiles.querySelectorAll("button").forEach(b => b.disabled = false); };
  box.append(el("div", { class: "asmtop" }, `<span class="mch nozy">${c.c}</span>`), slots, tiles, tools(reset), res);
  box.reveal = () => { c.parts.forEach((p, k) => { ss[k].textContent = p; ss[k].classList.add("on"); }); };
  return box;
}
/* 我會的字：收集頁＋重複抽考 */
function knownSlides() {
  const k = knownGet(); const got = Object.entries(k).filter(([, o]) => o.n >= KNOWN_N);
  const grid = el("div", { class: "kgrid" });
  if (!got.length) grid.append(el("div", { class: "hint" }, "還沒有收集到字。看詞寫字答對三次，就會收進這裡。"));
  got.forEach(([ch, o]) => grid.append(el("div", { class: "kcard" }, `<span class="kc nozy">${ch}</span><span class="kw">${esc(o.w)}</span>`)));
  const prog = el("div", { class: "kprog" }); (L.must || []).forEach(ch => { const o = k[ch] || { n: 0 }; prog.append(el("span", { class: "kp" + (o.n >= KNOWN_N ? " ok" : "") }, `${nz(ch)} ${"●".repeat(Math.min(o.n, KNOWN_N))}${"○".repeat(Math.max(0, KNOWN_N - o.n))}`)); });
  const s0 = slide("", el("h2", { class: "ktitle" }, "🌟 我會的字"), grid, el("div", { class: "hint" }, "這一課的必學字："), prog);
  /* 抽考：之前收進來的字（不限這一課），最多 3 個 */
  const pickN = shuffle(got).slice(0, 3).map(([ch, o]) => { const c = (L.cards.find(x => x.c === ch)) || { c: ch, st: "左右" }; return wordWriteSlide(c, o.w, o.wh, `複習我會的字：${ch}`, el("div", { class: "mhead" }, '<span class="mstep">複習</span>')); });
  return [s0, ...pickN];
}

/* ── 課文：逐詞亮起朗讀 ── */
function wordReadBtn(container) {
  const b = el("button", { type: "button", class: "btn say-btn wordread" }, `${SPK} 聽課文`);
  b.onclick = () => wordRead(container, b); return b;
}
function wordRead(container, btn) {
  if (btn.classList.contains("on")) { stopSpeak(); btn.classList.remove("on"); return; }
  stopSpeak();
  const map = []; let txt = "";
  const walk = n => { if (n.nodeType === 3) { for (let k = 0; k < n.data.length; k++) { const cp = n.data.codePointAt(k); if (cp > 0xffff) { if (cp >= 0xE0100 && cp <= 0xE01EF) { k++; continue; } txt += n.data.substr(k, 2); map.push([n, k]); map.push([n, k + 1]); k++; continue; } txt += n.data[k]; map.push([n, k]); } } else if (!(n.classList && (n.classList.contains("say") || n.classList.contains("pn") || n.classList.contains("zb")))) n.childNodes.forEach(walk); };
  walk(container);
  let segs = [];
  try { const sg = new Intl.Segmenter("zh-TW", { granularity: "word" }); for (const s of sg.segment(txt)) segs.push([s.index, s.index + s.segment.length, s.isWordLike]); } catch (e) { segs = [...txt].map((c, i) => [i, i + 1, /[一-鿿]/.test(c)]); }
  const sents = []; let st = 0;
  for (let k = 0; k < txt.length; k++) if ("。！？；".includes(txt[k]) || k === txt.length - 1) { let e = k + 1; while (e < txt.length && "」』）".includes(txt[e])) e++; if (txt.slice(st, e).trim()) sents.push([st, e]); st = e; k = e - 1; }
  const hl = (a, b, name) => { if (!(window.CSS && CSS.highlights && window.Highlight)) return; try { const r = new Range(); r.setStart(map[a][0], map[a][1]); const z = map[b - 1]; r.setEnd(z[0], z[1] + 1); CSS.highlights.set(name, new Highlight(r)); } catch (e) {} };
  let i = 0; btn.classList.add("on");
  const nextS = () => {
    if (!btn.classList.contains("on") || i >= sents.length) { stopSpeak(); btn.classList.remove("on"); if (CSS.highlights) CSS.highlights.delete("word"); return; }
    const [a, b] = sents[i++]; hl(a, b, "reading");
    const words = segs.filter(s => s[0] >= a && s[1] <= b && s[2]);
    const han = [...txt.slice(a, b)].filter(c => /[\p{L}\p{N}]/u.test(c)).length || 1;
    let last = -1;
    speak(txt.slice(a, b), { onprog: f => { /* 依時間比例推算唸到第幾個字 */
        let cnt = Math.floor(f * han), k = a; for (; k < b && cnt > 0; k++) if (/[\p{L}\p{N}]/u.test(txt[k])) cnt--;
        const w = words.find(s => k >= s[0] && k < s[1]) || words.find(s => s[0] >= k); if (w && w[0] !== last) { last = w[0]; hl(w[0], w[1], "word"); } },
      onend: () => { if (btn.classList.contains("on")) nextS(); } });
  };
  nextS();
}

/* ── 課文段落（課文未解鎖時顯示提示）── */
function paraHTML(i) { return (L.text && L.text[i]) || ""; }
function lockedText() { return !L.text || !L.text.length || L.text.some(t => t.includes("lockp")); }
function paraSlide(i, o = {}) {
  const para = el("p", { class: "para" }, paraHTML(i));
  const left = el("div"); const rowh = el("div", { class: "rowh" }); rowh.append(lessonHead(), kick(`第 ${i + 1} 段`));
  if (o.word) rowh.append(wordReadBtn(para)); else { const rd = el("button", { type: "button", class: "btn say-btn" }, `${SPK} 逐句朗讀`); rd.onclick = () => readAloud(para, rd); rowh.append(rd); }
  left.append(rowh, para);
  if (o.side === false) return slide("", left);
  const ws = [...new Set([...para.querySelectorAll(".w")].map(b => b.dataset.w))];
  const side = el("aside", { class: "side" }); side.append(el("h3", {}, ws.length ? "詞語：按一下看意思" : "這一段沒有新詞語"));
  const wl = el("div", { class: "wordlist" }); ws.forEach(w => wl.append(el("button", { type: "button", class: "w", "data-w": w, "aria-pressed": "false" }, w))); side.append(wl, el("div", { class: "panel" }, '<span class="hint">按詞語，意思會出現在這裡。</span>'));
  const g = el("div", { class: "sl2 narrow-r" }); g.append(left, side); return slide("", g);
}
function lessonHead() { return el("div", { class: "lhead" }, `<span class="ltitle">${L.title}</span>`); }

/* ── 投影：背景知識卡、提問卡 ── */
function bgSlide(b) {
  /* 提問收成按鈕，按了用浮動視窗一題一題大字顯示，讓卡片文字可以放大 */
  const qs = el("div", { class: "bgq" }); qs.append(el("span", { class: "bgqi" }, "💬"));
  (b.q || []).forEach((t, i) => { const bt = el("button", { type: "button", class: "btn bgqb", "aria-label": `第${i + 1}題提問` }, "①②③④⑤⑥"[i]); bt.onclick = () => qPop(b.q, i); qs.append(bt); });
  const top = el("div", { class: "bgtop" }); const tx = el("div", { class: "bgtx" });
  tx.append(el("div", { class: "bgtext" }, b.text), sayBtn(() => plainText(b.text), "唸卡片"));
  top.append(el("div", { class: "bgimg" }, pic(b.img, b.title)), tx);
  const s = slide("", el("h2", { class: "bgt" }, b.title), top, qs); s.dataset.fg = "bg" + b.title; return s;
}
function projQSlide(x) {
  const box = el("div", { class: "pq big" });
  x.b.forEach(t => box.append(el("div", { class: "pqi" }, ICON_B + `<span>${t}</span>`)));
  x.s.forEach(t => box.append(el("div", { class: "pqi" }, ICON_S + `<span>${t}</span>`)));
  const para = el("details", { class: "pqpara" }); para.innerHTML = `<summary>看第 ${x.p} 段課文</summary><p class="para">${paraHTML(x.p - 1)}</p>`;
  return slide("", kick(`第 ${x.p} 段提問`), box, para);
}
function iconLegend() { return el("span", { class: "legend ui" }, `${ICON_B}聽得懂、指得出、選得出　${ICON_S}說出原因、用自己的話說`); }

/* ── 結構：總說／分說／總結 ── */
function structSlides() {
  const segs = L.structSegs || ["總說", "分說", "總結"];
  const intro = L.structIntro || "這一課是說明文，用「總說、分說、總結」的方式寫。";
  const qt = p => (L.structQ || "第 {p} 段是「總說」、「分說」，還是「總結」？").replace("{p}", p);
  if (proj()) {
    const g = el("div", { class: "tree" });
    segs.forEach(sg => { const ps = L.struct.filter(x => x.seg === sg).map(x => x.p); const c = el("div", { class: "tnode" }); c.append(peekBox(`<b>${sg}</b>`, "tseg"), el("div", { class: "tps" }, `第 ${ps.join("、")} 段`), el("div", { class: "hint" }, L.structNote[sg])); g.append(c); });
    return [slide("", kick("課文結構"), el("div", { class: "hint" }, intro), g)];
  }
  return L.struct.map(x => { const r = pickRow(segs, segs.indexOf(x.seg), `課文結構：第${x.p}段`, "ab"); const stem = el("div", { class: "stem" }, qt(x.p)); const s = slide("", sayRow(stem), stem, el("details", { class: "pqpara" }, `<summary>看第 ${x.p} 段課文</summary><p class="para">${paraHTML(x.p - 1)}</p>`), el("div", { class: "ynrow" }, "")); s.querySelector(".ynrow").append(r); s.reveal = r.reveal; return s; });
}
function peekBox(html, cls) { const b = el("button", { type: "button", class: "fpk " + (cls || "") }, `<span class="fpk-c">${html}</span><span class="fpk-h">按一下顯示</span>`); b.onclick = () => b.classList.toggle("open"); return b; }
/* 三座塔表格 */
/* 提問浮動視窗：一題一題看 */
function qPop(list, i) {
  const d = el("div", { class: "qpop" });
  d.append(el("div", { class: "qpopn" }, "①②③④⑤⑥"[i]), el("div", { class: "qpopt" }, list[i]));
  const nav = el("div", { class: "fptnav" });
  const pv = el("button", { type: "button", class: "btn" }, "‹ 上一題"), nx = el("button", { type: "button", class: "btn solid" }, "下一題 ›");
  pv.disabled = i === 0; nx.disabled = i === list.length - 1;
  nav.append(pv, sayBtn(() => plainText(list[i]), "唸題目"), nx); d.append(nav);
  let close; const go = (dir, c) => { const n = i + dir; if (n < 0 || n >= list.length) return; (c || close)(); qPop(list, n); };
  pv.onclick = () => go(-1); nx.onclick = () => go(1);
  close = popup(d, go);
}
/* ── 浮動視窗：一次只看一格，字放大 ── */
function popup(node, onNav) {
  const ov = el("div", { class: "fpop", role: "dialog", "aria-modal": "true" });
  const box = el("div", { class: "fpopbox" });
  const x = el("button", { type: "button", class: "btn fpx", "aria-label": "關閉" }, "✕");
  const close = () => { ov.remove(); document.removeEventListener("keydown", key); };
  const key = e => { if (e.key === "Escape") close(); else if (onNav && (e.key === "ArrowRight" || e.key === "ArrowLeft")) { e.stopPropagation(); e.preventDefault(); onNav(e.key === "ArrowRight" ? 1 : -1, close); } };
  x.onclick = close; ov.onclick = e => { if (e.target === ov) close(); };
  box.append(x, node); ov.append(box); document.body.append(ov); document.addEventListener("keydown", key, true);
  return close;
}
/* 三座建築比一比（投影）：表格只放圖和按鈕，按格子開浮動視窗看內容 */
function towerProj(T) {
  const cells = []; T.rows.forEach((r, ri) => T.cols.forEach((c, k) => cells.push({ ri, k })));
  const show = idx => {
    const { ri, k } = cells[idx]; const r = T.rows[ri];
    const d = el("div", { class: "fpt" });
    d.append(el("div", { class: "fpthead" }, `${pic(T.imgs[k], T.cols[k])}<div><div class="fptcol">${T.cols[k]}</div><div class="fptrow">${r.h}</div></div>`));
    const body = el("div", { class: "fptbody" });
    String(r.cells[k]).split(/(\{[^}]*\})/).forEach(p => { const m = p.match(/^\{(.*)\}$/); if (m) body.append(peekBox(m[1], "inl")); else if (p) body.insertAdjacentHTML("beforeend", p); });
    const nav = el("div", { class: "fptnav" });
    const pv = el("button", { type: "button", class: "btn" }, "‹ 上一格"), nx = el("button", { type: "button", class: "btn solid" }, "下一格 ›");
    nav.append(pv, sayBtn(() => plainText(String(r.cells[k]).replace(/[{}]/g, "")), "唸這一格"), nx);
    d.append(body, nav);
    let close;
    const go = (dir, c) => { (c || close)(); const n = idx + dir; if (n >= 0 && n < cells.length) show(n); };
    pv.onclick = () => go(-1); nx.onclick = () => go(1); pv.disabled = idx === 0; nx.disabled = idx === cells.length - 1;
    close = popup(d, go);
  };
  const g = el("div", { class: "tgrid" }); g.style.gridTemplateColumns = `auto repeat(${T.cols.length}, 1fr)`;
  g.append(el("div", { class: "tg0" }, ""));
  T.cols.forEach((c, k) => g.append(el("div", { class: "tgcol" }, `${pic(T.imgs[k], c)}<div>${c}</div>`)));
  T.rows.forEach((r, ri) => { g.append(el("div", { class: "tgrow" }, r.h));
    T.cols.forEach((c, k) => { const b = el("button", { type: "button", class: "tgcell", "aria-label": `${c}的${plainText(r.h)}` }, "🔍"); b.onclick = () => show(ri * T.cols.length + k); g.append(b); }); });
  const s = slide("", kick((L.towers.title || "三座建築比一比")), g); s.dataset.nofit = "1"; return s;
}

function towerSlide() {
  const T = L.towers; const ctx = {}; const blanks = [];
  if (proj()) return towerProj(T);
  const tb = el("table", { class: "tower" }); const th = el("tr"); th.append(el("th", {}, ""));
  T.cols.forEach((c, k) => th.append(el("th", {}, `${pic(T.imgs[k], c)}<div>${c}</div>`))); tb.append(th);
  T.rows.forEach(r => { const tr = el("tr"); tr.append(el("th", {}, r.h));
    r.cells.forEach((c, k) => { const td = el("td"); if (proj()) { const parts = String(c).split(/(\{[^}]*\})/); parts.forEach(p => { const m = p.match(/^\{(.*)\}$/); if (m) td.append(peekBox(m[1], "inl")); else if (p) td.insertAdjacentHTML("beforeend", p); }); }
      else { const line = fillLine(bparts(c), [], ctx, `三座塔表格：${T.cols[k]}${r.h}`); blanks.push(...line.blanks); td.append(line); } tr.append(td); }); tb.append(tr); });
  const sc = el("div", { class: "tscroll" }); sc.append(tb);
  const s = slide("", kick((L.towers.title || "三座建築比一比")), sc, proj() ? null : bankBox(T.bank.map(b => ({ t: b, h: b })), ctx));
  if (!proj()) { s.onshow = () => { ctx.slideBlanks = blanks; const b = blanks.find(x => !x.classList.contains("ok")); if (b) b.click(); }; s.reveal = () => revealBlanks(blanks); }
  s.dataset.nofit = "1"; return s;
}

/* ══════════ 各分頁 ══════════ */
const VIEWS = {
  text() {
    if (L.kind === "map") return mapView();
    const T = tier(); const n = (L.text || []).length || 5;
    if (T === "proj") {
      const secs = [
        { name: "背景知識", hint: "先用圖片和生活經驗想一想，再讀課文。", slides: L.bg.map(bgSlide) },
        { name: "分段讀", hint: "畫底線的是詞語，按一下看意思；黃色底的字是本課生字。", slides: [...Array(n).keys()].map(i => paraSlide(i)) },
        { name: "課文結構", slides: structSlides() },
        L.towers ? { name: L.towers.title || "三座建築比一比", hint: "按 🔍 打開那一格，看完按「下一格」。", slides: [towerSlide()] } : null,
        { name: "段落大意", hint: "先按空格，再按詞語。", slides: bankSlides(L.summary.map(x => x.t), L.sumBank, "段落大意", { kick: L.summary.map(x => x.label) }) },
        { name: "提問", slides: L.projq.map(projQSlide), extra: iconLegend() },
      ].filter(Boolean);
      return deck(secs);
    }
    if (T === "base") {
      const secs = [
        { name: "聽課文", hint: "按「聽課文」，跟著亮起來的字一起看。", slides: [...Array(n).keys()].map(i => paraSlide(i, { word: true, side: false })) },
        { name: "聽題選答", hint: "聽題目，選出答案。", slides: L.readb.map((x, i) => picSlide(x.q, x.opts, 0, `聽題選答${i + 1}`, { auto: true })) },
        { name: "自讀挑戰", hint: "橘色的字先自己讀一次，再按喇叭對答案。", slides: shuffle(L.readb.map((x, i) => picSlide(x.q, x.opts, 0, `自讀挑戰${i + 1}`, { self: true }))) },
        { name: "完成", slides: [finishSlide()] },
      ];
      return deck(secs, { submit: true });
    }
    const R = L.readq.map((x, i) => x.type === "choice" ? (() => { const c = choiceQ(mk(x.q), x.opts, x.ans, `理解與推論${i + 1}`); const s = slide("", sayRow(c), c); s.reveal = c.reveal; return s; })() : frameSlide(x.q, x.frame, x.ref, `理解與推論${i + 1}：${x.q}`));
    const secs = [
      { name: "分段讀", hint: "按詞語可以看意思。", slides: [...Array(n).keys()].map(i => paraSlide(i)) },
      { name: "課文結構", hint: "想一想每一段在做什麼。", slides: structSlides() },
      { name: "段落大意", hint: "先按空格，再按詞語。詞庫裡有用不到的詞。", slides: bankSlides(L.summary.map(x => x.t), L.sumBank, "段落大意", { kick: L.summary.map(x => x.label) }) },
      L.towers ? { name: L.towers.title || "三座建築比一比", hint: "先按空格，再按詞語。", slides: [towerSlide()] } : null,
      { name: "理解與推論", hint: "用句框回答，寫完檢查一次。", slides: R },
      { name: "完成", slides: [finishSlide()] },
    ].filter(Boolean);
    return deck(secs, { submit: true });
  },

  chars() {
    const T = tier(); const must = MUST();
    if (T === "proj") {
      const slides = L.cards.map((c, ci) => {
        const N = (L.net || {})[c.c] || { bj: [], f: [], b: [] };
        /* 左：彩色生字、注音框、部首框、拆一拆、字音字形連結 */
        const left = el("div", { class: "cimg" });
        const r1 = el("div", { class: "row" }); r1.append(c.img ? el("img", { src: c.img, alt: c.c + "（彩色部件）" }) : el("span", { class: "cglyph nozy" }, c.c), zyBox(c.cz)); left.append(r1);
        const rb = el("div", { class: "radb" }); const rbtn = el("button", { type: "button", "aria-label": "部首框，按一下顯示部首" }); rbtn.onclick = () => rbtn.textContent = rbtn.textContent ? "" : c.radb; rb.append(rbtn, "部");
        left.append(rb);
        const bjBtn = el("button", { type: "button", class: "btn stepbtn", "aria-label": "拆一拆", title: "拆一拆" }, "✂️");
        const bjs = el("div", { class: "bjs", hidden: "" });
        N.bj.forEach((t, k) => { if (k) bjs.append(el("span", { class: "plus" }, "＋")); bjs.append(el("span", { class: "bj nozy" + (t.includes("*") ? " rad" : "") }, t.replace("*", ""))); });
        bjBtn.onclick = () => { bjs.hidden = !bjs.hidden; };
        /* 拆一拆、唸字、字音字形連結縮小放同一排；拆開的部件在下面 */
        const acts = el("div", { class: "row2 cicons" }); acts.append(bjBtn, sayBtn(() => c.c, "唸這個字"));
        const zl = (L.zxlink || {})[c.c];
        if (zl) { const j = el("button", { type: "button", class: "btn zxjump", title: "到字音字形教學", "aria-label": "到字音字形教學" }, "🔗");
          j.onclick = () => { BACK = { tab: "chars", sec: 0, i: ci, c: c.c }; jumpTo("zx", zxSecName(zl)); }; acts.append(j); }
        left.append(acts, bjs);
        if (must.has(c.c)) acts.append(el("span", { class: "mustnote" }, "★"));
        /* 右：造詞網（字在前一列、字在後一列），最下面加自己想的詞 */
        /* 右：左半是造詞（一欄最多三個，字放大），按一下詞語，右半跳出浮動視窗：示意圖＋例句（例句不配圖） */
        const right = el("div", { class: "cteach cteach2" });
        const net = el("div", { class: "znet" });
        const cards = el("div", { class: "zcards zcol3" });
        const pop = el("div", { class: "zpop", hidden: "" });
        const showPop = (x, card) => {
          net.querySelectorAll(".zcard.cur").forEach(k => k.classList.remove("cur")); card.classList.add("cur");
          const close = el("button", { type: "button", class: "btn zpx", "aria-label": "關閉" }, "✕"); close.onclick = () => { pop.hidden = true; card.classList.remove("cur"); };
          const img = x.pic ? el("div", { class: "zpimg" }, pic(x.pic, "")) : el("div", { class: "zpimg zpemo" }, x.e || "💡");
          const wre = new RegExp([...plainText(x.w)].map(k => k.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "[\\u{E0100}-\\u{E01EF}]?").join(""), "u");
          const ex = x.ex ? el("p", { class: "zpex" }, String(x.ex).replace(wre, m => `<b class="kw">${m}</b>`)) : null;
          const sp = x.ex ? sayBtn(() => x.ex, "唸例句") : null;
          pop.innerHTML = ""; pop.append(close, img, el("div", { class: "zpw" }, hlc(x.w, c.c)));
          if (ex) { const row = el("div", { class: "zpexrow" }); row.append(sp, ex); pop.append(row); }
          pop.hidden = false; };
        [...N.f, ...N.b].forEach(x => cards.append(zcard(x, c.c, false, card => showPop(x, card))));
        net.append(cards);
        const flipAll = el("button", { type: "button", class: "btn stepbtn", "aria-label": "全部翻開", title: "全部翻開" }, "👀");
        flipAll.onclick = () => { const ks = [...net.querySelectorAll(".zcard:not(.kw):not(.mine)")]; const on = ks.every(x => x.classList.contains("open")); ks.forEach(x => x.classList.toggle("open", !on)); };
        const mine = el("div", { class: "zmine" });
        const inp = el("input", { type: "text", class: "zin", "aria-label": "學生說的詞", maxlength: "6" });
        const add = el("button", { type: "button", class: "btn stepbtn", "aria-label": "加到造詞網", title: "加到造詞網" }, "➕");
        const hw = el("button", { type: "button", class: "btn stepbtn", "aria-label": "用手寫", title: "用手寫" }, "✍️");
        const hwBox = el("div", { class: "zhw", hidden: "" });
        let pad = null;
        hw.onclick = () => { hwBox.hidden = !hwBox.hidden; if (!hwBox.hidden && !pad) { pad = inkPad({ hints: false, onPick: ch => { inp.value += ch; pad.reset(); } }); hwBox.append(pad); } };
        const doAdd = () => { const w = inp.value.trim(); if (!w) return; if (!w.includes(c.c)) { inp.classList.add("bad"); setTimeout(() => inp.classList.remove("bad"), 900); return; }
          const mx = { w, e: "💡", mine: 1 }; cards.append(zcard(mx, c.c, true, card => showPop(mx, card))); inp.value = ""; };
        add.onclick = doAdd; inp.addEventListener("keydown", e => { if (e.key === "Enter") doAdd(); });
        const clr = el("button", { type: "button", class: "btn stepbtn", "aria-label": "清除", title: "清除" }, "⌫"); clr.onclick = () => { inp.value = inp.value.slice(0, -1); };
        mine.append(el("span", { class: "zq" }, "💬"), inp, clr, hw, add, el("span", { class: "sp" }, ""), flipAll);
        const zl2 = el("div", { class: "zleft" }); zl2.append(net, mine, hwBox);
        right.append(zl2, pop);
        const g = el("div", { class: "cslide teach" }); g.append(left, right); const sl = slide("", g); sl.dataset.fg = "cteach"; return sl;
      });
      return deck([{ name: "生字", hint: "✂️ 拆一拆 → 翻開詞卡 → 💬 還能造什麼詞？（🔗 到字音字形）", slides, dotChars: L.cards.map(c => c.c) }]);
    }
    if (T === "base") {
      const ms = L.cards.filter(c => must.has(c.c)); const rest = L.cards.filter(c => !must.has(c.c));
      const secs = ms.map(c => ({ group: "必學字", name: c.c, hint: "聽字選字 → 看圖選詞 → 拼出這個字 → 照著寫 → 看詞寫字", slides: mustSlides(c), seq: true }));
      secs.push({ name: "寫寫看", hint: "看左邊的彩色生字，在格子裡寫一次。", slides: rest.map(c => traceSlide(c, el("div", { class: "mhead" }, '<span class="mstep">寫寫看</span>'))), dotChars: rest.map(c => c.c) });
      secs.push({ name: "聽字選字", hint: "聽一聽，選出聽到的字。", slides: rest.map(c => listenSlide(`${c.c}，${c.word}的${c.c}`, [c.c, ...shuffle(L.cards.filter(x => x.c !== c.c).map(x => x.c)).slice(0, 2)], 0, `聽字選字：${c.c}`, { cls: "bigc" })) });
      secs.push({ name: "我會的字", hint: "看詞寫字答對三次的字，會收進這裡。", slides: knownSlides() }, { name: "完成", slides: [finishSlide()] });
      return deck(secs, { submit: true });
    }
    const ps = L.cards.map(c => { const s = charPractice(Object.assign({}, c, { pw: c.word, pwh: c.pwh }), 0); return s; });
    const zc = L.cards.map(c => { const p = produce({ label: `自己造詞：${c.c}`, answer: c.zc.join("、"), hint: `想想生活中哪些詞有「${c.c}」`,
      check: t => !t.includes(c.c) ? { st: "no", msg: `要用到「${c.c}」這個字` } : (t === c.word ? { st: "no", msg: "這是課本的詞，換一個自己想的詞" } : (c.zc.includes(t) ? { st: "ok" } : { st: "check", msg: "老師會再確認這個詞" })) });
      /* 左右兩欄：左邊生字與提示固定大小，右邊作答區；不跟著作答區縮放 */
      const lf = el("div", { class: "zcl" }, `<div class="zct nozy">${c.c}</div><div class="zch">課本的詞：${c.word}</div><div class="zch">用「${c.c}」造一個課本以外的詞。</div>`);
      const g = el("div", { class: "zcgrid" }); const rt = el("div", { class: "zcr" }); rt.append(p); g.append(lf, rt);
      const sl = slide("zcs", g); sl.dataset.nofit = "1"; return sl; });
    return deck([{ group: "生字", name: "生字練習", hint: "每個生字要完成三件事：寫國字、拼注音、選部首。", slides: ps, dotChars: L.cards.map(c => c.c) }, { name: "自己造詞", slides: zc, dotChars: L.cards.map(c => c.c) }, { name: "完成", slides: [finishSlide()] }], { submit: true });
  },

  words() {
    const T = tier(); const WD = L.words; const lk = {}; WD.forEach(w => lk[w.w] = w);
    const judgeS = stuOrder(L.judge).map(([x, i]) => ynSlide(x.s.replace(x.w, `<b class="kw">${x.w}</b>`), x.ok, `情境判斷${i + 1}：${x.w}`));
    const multiS = stuOrder(L.multi.items).map(([x, i]) => { const stem = el("div", { class: "stem big-line" }, x.s.replace(L.multi.w, `<b class="kw">${L.multi.w}</b>`)); const r = pickRow(L.multi.senses.map((t, k) => `${"①②"[k]} ${t}`), x.ans, `「${L.multi.w}」的意思${i + 1}`, "ab wide"); const s = slide("", sayRow(stem), stem, el("div", { class: "ynrow col" }, "")); s.querySelector(".ynrow").append(r); s.reveal = r.reveal; return s; });
    const fillS = bankSlides(L.fillw.items, L.fillw.bank, "選詞填入");
    if (T === "proj") {
      const cards = WD.map(w => {
        const t = (L.wt || {})[w.w] || {};
        const g = el("div", { class: "wteach" });
        const pics = el("div", { class: "wpics" + ((t.pic || []).length > 1 ? " two" : "") }); (t.pic || []).forEach(p => pics.insertAdjacentHTML("beforeend", pic(p, "")));
        const right = el("div", { class: "wbody" });
        const hd = el("div", { class: "whead" }); hd.append(el("span", { class: "wword" }, w.w), sayBtn(() => plainText(w.w), "唸詞語"));
        right.append(hd);
        const dr = el("div", { class: "wrow" }); dr.append(el("span", { class: "wi", title: "意思" }, "📖"), peekBox(w.def, "def"), sayBtn(() => plainText(w.def), "唸意思")); right.append(dr);
        const split = (t.pic || []).length > 1 && (t.ex || []).length === t.pic.length;
        (t.ex || []).forEach((x, xi) => { const r = el("div", { class: "wrow ex" + (split ? " expic" : "") }); r.append(split ? el("span", { class: "wi wpi" }, pic(t.pic[xi], "")) : el("span", { class: "wi", title: "例句" }, "✏️"), el("span", { class: "wex" }, x.split(w.w).join(`<b class="kw">${w.w}</b>`)), sayBtn(() => plainText(x), "唸例句")); right.append(r); });
        /* 回答提問：收在左邊圖片下面的問號按鈕裡，按了才彈出問題框（字級比例句小） */
        let qwrap = null;
        if (t.qb || t.qs) { const q = el("div", { class: "wqs pq wqpop", hidden: "" }); [t.qb, t.qs].filter(Boolean).forEach((x, i) => q.append(el("div", { class: "pqi" }, `<span class="qn">${"①②"[i]}</span><span>${x}</span>`)));
          const qb = el("button", { type: "button", class: "btn wqbtn", "aria-label": "回答提問", title: "回答提問" }, "❓"); qb.onclick = () => { q.hidden = !q.hidden; qb.classList.toggle("on", !q.hidden); };
          qwrap = el("div", { class: "wqwrap" }); qwrap.append(qb, q); }
        if (split) { g.classList.add("one"); if (qwrap) right.append(qwrap); } else { const lc = el("div", { class: "wleft" }); lc.append(pics); if (qwrap) lc.append(qwrap); g.append(lc); } g.append(right); const ws = slide("", g); ws.dataset.fg = "w" + plainText(w.w); return ws;
      });
      const demo = L.judge.filter(x => x.w === (L.wdemo || "居高臨下")).map((x, i) => ynSlide(x.s.replace(x.w, `<b class="kw">${x.w}</b>`), x.ok, `一起想想看${i + 1}`));
      return deck([{ name: "語詞", hint: "看圖說說看 → 📖 猜意思再打開 → ✏️ 讀例句 → 回答提問", slides: cards }, { name: "一起想想看", hint: "詞語用得對不對？說說你的理由。", slides: demo }]);
    }
    if (T === "base") {
      const ws = L.wsel || [];
      const hear = ws.map(o => listenSlide(o[0], o, 0, `聽詞選詞：${o[0]}`, { cls: "lword", hint: "聽一聽，按出對的詞語。" }));
      const look = L.kw.map(x => { const o = shuffle(L.kw.filter(y => y !== x)).slice(0, 2).map(y => y[0]);
        const st = el("div", { class: "bigpic" }); st.innerHTML = pic(x[1], "");
        return listenSlide("看圖，選出對的詞語。", [x[0], ...o], 0, `看圖選詞：${x[0]}`, { stem: st, cls: "lword", hint: "看圖，按出對的詞語。" }); });
      const sent = L.listen.map((x, i) => picSlide(x.t.replace(/\{[^}]*\}/, "（　）"), x.opts.map(w => [w, (L.kw.find(k => k[0] === w) || [])[1]]), 0, `聽句子選詞${i + 1}`, { auto: true, say: blankless(x.t) }));
      return deck([{ name: "聽詞選詞", hint: "聽詞語，選出對的詞語。", slides: hear }, { name: "看圖選詞", hint: "看圖，選出對的詞語。", slides: look }, { name: "聽句子選詞", hint: "聽句子，選出空格裡的詞。", slides: sent }, { name: "完成", slides: [finishSlide()] }], { submit: true });
    }
    const defS = defBankSlides(WD.filter(w => !/^\s*$/.test(w.def)).map(w => ({ t: w.w, h: w.w, def: w.def.replace(/^①/, "").replace(/②.*$/, "") })), { label: "詞義", per: 5 });
    const AT = (L.anto && L.anto.title) || "反義詞"; const antoS = L.anto ? L.anto.items.map((x, i) => { const c = choiceShuf(x.q, x.opts, `${AT}${i + 1}`); const s = slide("", kick(AT), sayRow(c), c); s.reveal = c.reveal; return s; }) : [];
    return deck([{ name: "詞義", hint: "看解釋，選出詞語。", slides: defS }, { name: "情境判斷", hint: "看句子，判斷詞語用得對不對。", slides: judgeS }, { name: `「${L.multi.w}」的意思`, hint: "判斷句子裡的意思是 ① 還是 ②。", slides: multiS }, antoS.length ? { name: AT, hint: L.anto.hint || `意思相反的詞：${L.anto.pairs.map(p => p.join("／")).join("、")}`, slides: antoS } : null, { name: "選詞填入", hint: "先按空格，再按詞語。", slides: fillS }, { name: "完成", slides: [finishSlide()] }].filter(Boolean), { submit: true });
  },

  zx() {
    const T = tier();
    const zxS = L.zx.flatMap((g, gi) => g.items.map((t, i) => {
      const ans = (t.match(/\{([^}]*)\}/) || [])[1]; const parts = t.split(/\{[^}]*\}/);
      const r = pickRow(g.set.map(nz), g.set.indexOf(ans), `形近字（${g.set.join("、")}）${i + 1}`, "ab zxc");
      const stem = el("div", { class: "stem big-line" }); stem.append(document.createTextNode("")); stem.insertAdjacentHTML("beforeend", parts[0]); const bl = el("span", { class: "zxbl" }, "＿"); stem.append(bl); stem.insertAdjacentHTML("beforeend", parts[1] || "");
      r.addEventListener("click", () => { const sel = r.querySelector(".ok"); if (sel) bl.innerHTML = nz(ans); });
      const s = slide("", kick(g.set.join("／")), sayRow(stem), stem, el("div", { class: "ynrow" }, "")); s.querySelector(".ynrow").append(r); s.reveal = () => { r.reveal(); bl.innerHTML = nz(ans); }; return s;
    }));
    const P = L.poly;
    const polyTeach = slide("", kick(`多音字「${P.c}」`), el("div", { class: "polybig nozy" }, P.c), el("div", { class: "prs" }, P.rs.map(r => `<div class="pr"><span class="ui bp">${r.z}</span><span>${r.use}</span><span class="pws">${r.ws.join("、")}</span></div>`).join("")), el("div", { class: "src" }, P.src));
    /* 報讀時把要判斷的字換成「嗶」，避免直接聽到讀音 */
    const polyS = P.items.map((x, i) => { const stem = el("div", { class: "stem big-line" }, x.s.replace(/\{([^}]*)\}/, `<span class="pl nozy">$1</span>`)); const r = pickRow(P.rs.map(r => `<span class="ui">${r.z}</span>`), x.ans, `多音字「${P.c}」${i + 1}`, "ab"); const sr = el("div", { class: "sayrow" }); sr.append(sayBtn(() => x.s.replace(/\{[^}]*\}/, "嗶"), "唸題目")); const s = slide("", sr, stem, el("div", { class: "ynrow" }, "")); s.querySelector(".ynrow").append(r); s.reveal = r.reveal; return s; });
    const radS = L.radsort.map(R => radSortSlide(R));
    if (T === "proj") {
      const fam = (L.zz || []).map(F => ({ name: zxSecName(F.id), hint: "看部首猜意思 → 讀字族文，圈出同一家的字", slides: [famSlide(F), poemSlide(F)] }));
      const secs = [...fam];
      if (L.cmp) secs.push({ name: "比一比", hint: "看看兩個字哪裡不一樣。", slides: [cmpSlide(L.cmp)] });
      secs.push({ name: "多音字", slides: [polyTeach] });
      const d = deck(secs); const bb = backBtn(); if (bb) d.append(bb); return d;
    }
    if (T === "base") { const fp = (L.zz || []).filter(F => (L.zzBase || ["青", "合"]).includes(F.id)).flatMap(famPickSlides);
      return deck([{ name: "部首歸類", hint: "找出有這個部首的字。", slides: radS }, { name: "字族配對", hint: "聽一句字族文，選出□裡的字。", slides: fp }, { name: "完成", slides: [finishSlide()] }], { submit: true }); }
    const cs = (L.zz || []).map(circleSlide);
    return deck([{ name: "字族文圈一圈", hint: "讀字族文，按出同一家的字。", slides: cs }, { name: "形近字", hint: "選出句子裡要用的字。", slides: zxS }, { name: "多音字", hint: `判斷「${P.c}」在句子裡怎麼讀。`, slides: [polyTeach, ...polyS] }, { name: "完成", slides: [finishSlide()] }], { submit: true });
  },

  jx() {
    if (L.sents) return sentsView();
    const T = tier(); const J = L.jx; const COL = ["b1", "b2", "b3"]; const B = L.bd;
    const blocks = arr => { const d = el("div", { class: "blocks" }); arr.forEach((t, k) => d.append(el("span", { class: "blk " + COL[k] + (t ? "" : " empty") }, t || J.blocks[k]))); return d; };
    const legend = () => { const d = el("div", { class: "blegend" }); J.blocks.forEach((t, k) => d.append(el("span", { class: "blk " + COL[k] }, t))); return d; };
    const sent = a => `${a[0]}，${a[1]}${a[2]}。`;
    /* 點選詞卡放進寫作框，也可以自己打 */
    const ideaBox = (label, pre, post, ideas) => {
      const w = writeBox(label); const ta = w.querySelector("textarea"); ta.value = pre + (post || "");
      const bank = el("div", { class: "bank ideas2" }); bank.append(el("span", { class: "ideai" }, "💡"));
      ideas.forEach(t => { const c = el("button", { type: "button", class: "chip" }, t); c.onclick = () => { ta.value = pre + t + (post || "。"); ta.dispatchEvent(new Event("input")); if (ta.onchange) ta.onchange(); }; bank.append(c); });
      const d = el("div"); d.append(bank, el("div", { class: "inst" }, "點一張想法卡，或在下面自己打、自己改："), w); return d;
    };
    /* 按出句子裡的「情況」 */
    const findSlide = (parts, i, title, tgt = 1, what = "情況", tip = "情況是「假如」後面說的事。", lg = legend) => {
      const q = qid(`認識結構${i + 1}`); const line = el("div", { class: "stem big-line findline" }); const msg = el("div", { class: "segmsg", "aria-live": "polite" }); let done = false;
      parts.forEach((t, k) => { if (/^[，。]$/.test(t) || k === 0 && t === "假如") { line.append(t); return; }
        const b = el("button", { type: "button", class: "seg" }, t); b.onclick = () => { if (done) return; const ok = k === tgt; if (!proj()) logAns(q, ok, t);
          if (ok) { done = true; b.classList.add("blk", "b1"); msg.innerHTML = `<span class="okmsg">√ 對！這是「${what}」。</span>`; root.classList.add("answered"); }
          else { b.classList.add("shake"); setTimeout(() => b.classList.remove("shake"), 400); msg.innerHTML = `<span class="nomsg">這不是${what}。${tip}</span>`; } }; line.append(b); });
      const root = el("div"); root.append(line, msg);
      const s = slide("", kick(title), el("div", { class: "inst" }, `按出句子裡的「${what}」。`), lg(), root, sayBtn(parts.join(""), "唸句子"));
      s.reveal = () => { const bs = [...line.querySelectorAll(".seg")]; const b = bs.find(x => x.textContent === parts[tgt]); if (b) b.classList.add("blk", "b1"); }; return s;
    };
    /* 只換情況（點選＋自己打） */
    const swapSit = (opts, title) => {
      const q = qid(title); const tail = "，我們就去台北一○一大樓看風景。";
      const line = el("div", { class: "stem big-line" }); const paint = t => { line.innerHTML = `假如<span class="slot2 b1">${t || "情況"}</span>${tail}`; }; paint();
      const bank = el("div", { class: "bank" }); opts.forEach(t => { const c = el("button", { type: "button", class: "chip" }, t); c.onclick = () => { paint(t); if (!proj()) logText(q, `假如${t}${tail}`); root.classList.add("answered"); }; bank.append(c); });
      const own = el("input", { type: "text", class: "ownin", placeholder: "自己打", "aria-label": "自己打一個情況", maxlength: "14" });
      own.addEventListener("input", () => paint(own.value.trim()));
      own.addEventListener("change", () => { const t = own.value.trim(); if (t && !proj()) { logText(q, `假如${t}${tail}`); root.classList.add("answered"); } });
      const orow = el("div", { class: "ownrow" }, "✏️ "); orow.append(own);
      const root = el("div"); root.append(line, bank, orow);
      return slide("", kick(title), el("div", { class: "inst" }, "選一個情況放進句子，也可以自己打。唸唸看。"), blocks(["", J.demo[1], J.demo[2]]), root);
    };
    const ck = ["有用到「假如」和「就」", "前後在說同一件事", "有標點符號"];
    const slides = [];
    if (T !== "base") {
      /* ① 看示範：三個例句 */
      const ex = el("div", { class: "demos" }); J.demos.forEach(d => { const r = el("div", { class: "demo1" }); r.append(blocks(d), sayBtn(sent(d), "唸句子")); ex.append(r); });
      slides.push(slide("", kick("① 看示範"), legend(), ex));
      /* ② 認識結構 */
      J.find.forEach((f, i) => slides.push(findSlide(f, i, "② 認識結構")));
      /* ③ 仿寫：換情況 */
      slides.push(swapSit(J.s2.opts, "③ 仿寫：只換「情況」"));
      /* ④ 替換：換情況和做什麼（可自己打後半句） */
      { const s4 = swapSlide(J, T); const w = writeBox("④ 替換：自己組一句"); const d = el("div", { class: "ownbox" }); d.append(el("div", { class: "inst" }, "也可以自己打一句："), w); s4.querySelector(".combo").append(d); const kk = s4.querySelector(".kicker"); if (kk) kk.textContent = "④ 替換：換「情況」和「做什麼」"; slides.push(s4); }
      /* ⑤ 補完句子 */
      J.s4.forEach((x, i) => slides.push(slide("", kick("⑤ 補完句子"), el("div", { class: "stem big-line" }, `${x.pre}〔　　〕${x.post || "。"}`), ideaBox(`⑤ 補完句子${i + 1}`, x.pre, x.post, x.ideas))));
      /* ⑥ 自己造句 */
      { const w = writeBox("⑥ 自己造句（假如……就……）"); const cards = el("div", { class: "sitcards" });
        J.s5cards.forEach(([h, eg]) => { const c = el("button", { type: "button", class: "sitc" }, `<b>${h}</b><span>${eg}</span>`); c.onclick = () => { cards.querySelectorAll(".sitc").forEach(x => x.classList.remove("on")); c.classList.add("on"); }; cards.append(c); });
        const c = el("div", { class: "selfck only-stu" }); c.append(el("div", { class: "hint" }, "寫完檢查："), checklist(ck));
        slides.push(slide("", kick("⑥ 自己造句"), el("div", { class: "inst" }, "先選一張情況卡想一想，再寫出完整的句子（可以打字、手寫或用說的）。"), cards, w, c, refBox(esc(J.s5ref)))); }
    } else {
      /* 基礎層 */
      const ex = el("div", { class: "demos" }); J.demos.slice(0, 2).forEach(d => { const r = el("div", { class: "demo1" }); r.append(blocks(d), sayBtn(sent(d), "唸句子")); ex.append(r); });
      slides.push(slide("", kick("① 看示範"), legend(), ex));
      slides.push(findSlide(J.find[0], 0, "② 找出「情況」"));
      slides.push(swapSit(J.s2.base, "③ 換「情況」"));
      slides.push(swapSlide(Object.assign({}, J, { s3: { pairs: J.s3.pairs.filter(p => ["下雨了", "天氣很熱", "肚子餓了"].includes(p[0])) } }), T));
      slides.push(cardOrderSlide(J.cards, "詞卡排句1"), cardOrderSlide(J.cards2, "詞卡排句2"));
      { const p = produce({ modes: ["say", "type"], label: "換一個詞說說看", answer: J.baseRef, check: t => /假如.+就/.test(t) ? { st: "check", msg: "老師會再看看" } : { st: "no", msg: "要用到「假如」和「就」" } });
        slides.push(slide("", kick("⑥ 換一個詞說說看"), el("div", { class: "stem big-line" }, J.baseSay.stem), el("div", { class: "inst" }, J.baseSay.ask), p)); }
      slides.push(slide("", kick("⑦ 參考例句"), el("div", { class: "refcard big-line" }, esc(J.baseRef)), sayBtn(J.baseRef, "唸例句")));
    }
    const secs = [{ name: "假如……就……", hint: T === "base" ? "看示範 → 找情況 → 換情況 → 換情況和做什麼 → 排排看 → 說說看" : "看示範 → 找情況 → 仿寫 → 替換 → 補完 → 自己造句", slides, seq: true }];
    if (T !== "base") {
      /* 不但……更……：和「假如……就……」一樣分步搭鷹架 */
      const BC = ["b2", "b1", "b3"]; const bLeg = () => blk3(B.blocks, BC);
      const bsent = a => `${a[0]}${a[1]}，${a[2]}。`;
      const bex = el("div", { class: "demos" }); B.demos.forEach(d => { const r = el("div", { class: "demo1" }); r.append(blk3(d, BC), sayBtn(bsent(d), "唸句子")); bex.append(r); });
      const bs = [slide("", kick("① 看示範"), bLeg(), bex, el("div", { class: "hint" }, "「更」後面說的，要比前面更進一步、更厲害。"))];
      B.find.forEach((f, i) => bs.push(findSlide(f, i, "② 找一找", 3, "更厲害的事", "「更」後面說的才是更厲害的事。", bLeg)));
      B.judge.forEach((x, i) => { const c = choiceShuf(`${x.pre}〔　〕。哪一個接在「更」後面最合適？`, x.opts, `不但更：哪一句更進一步${i + 1}`); const s = slide("", kick("③ 哪一句更進一步？"), sayRow(c), c); s.reveal = c.reveal; bs.push(s); });
      { const x = B.swap1; const q = qid("④ 不但更：換「更」的部分"); const line = el("div", { class: "stem big-line" }); const paint = t => { line.innerHTML = `${x.pre}<span class="slot2 b3">${t || "更厲害的事"}</span>。`; }; paint();
        const bank = el("div", { class: "bank" }); x.opts.forEach(t => { const c = el("button", { type: "button", class: "chip" }, t); c.onclick = () => { paint(t); if (!proj()) logText(q, x.pre + t + "。"); }; bank.append(c); });
        const own = el("input", { type: "text", class: "ownin", placeholder: "自己打", "aria-label": "自己打", maxlength: "16" }); own.addEventListener("input", () => paint(own.value.trim())); own.addEventListener("change", () => { if (own.value.trim() && !proj()) logText(q, x.pre + own.value.trim() + "。"); });
        const orow = el("div", { class: "ownrow" }, "✏️ "); orow.append(own);
        bs.push(slide("", kick("④ 換「更」後面的事"), el("div", { class: "inst" }, "選一件更厲害的事放進句子，也可以自己打。"), bLeg(), line, bank, orow)); }
      { const sw = swapSlide({ s3: { pairs: B.pairs } }, T, { pre: "他不但", mid: "，更", a: "第一件", b: "更厲害的事", title: "⑤ 配一配：「不但」和「更」" }); const w = writeBox("⑤ 不但更：自己組一句"); const d = el("div", { class: "ownbox" }); d.append(el("div", { class: "inst" }, "也可以自己打一句："), w); sw.querySelector(".combo").append(d); bs.push(sw); }
      B.fill.forEach((x, i) => bs.push(slide("", kick("⑥ 補完句子"), el("div", { class: "stem big-line" }, `${x.pre}〔　　〕。`), ideaBox(`不但更：補完句子${i + 1}`, x.pre, "", x.ideas))));
      { const w4 = writeBox("不但……更……：自己造句"); const cards = el("div", { class: "sitcards" });
        B.cards.forEach(([h, eg]) => { const c = el("button", { type: "button", class: "sitc" }, `<b>${h}</b><span>${eg}</span>`); c.onclick = () => { cards.querySelectorAll(".sitc").forEach(z => z.classList.remove("on")); c.classList.add("on"); }; cards.append(c); });
        const c4 = el("div", { class: "selfck only-stu" }); c4.append(el("div", { class: "hint" }, "寫完檢查："), checklist(["有用到「不但」和「更」", "「更」後面比前面更進一步", "有標點符號"]));
        bs.push(slide("", kick("⑦ 自己造句"), el("div", { class: "inst" }, "💡 選一張卡，想它的兩個優點，第二個要更厲害。"), cards, w4, c4, refBox(esc(B.ownRef)))); }
      secs.push({ name: "不但……更……", hint: "看示範 → 找一找 → 判斷 → 換一換 → 配一配 → 補完 → 自己造句", slides: bs, seq: true });
      /* 照樣寫：看例子 → 選詞組合 → 判斷 → 自己寫 */
      secs.push(phraseSec());
    }
    if (T !== "proj") secs.push({ name: "完成", slides: [finishSlide()] });
    return deck(secs, { submit: T !== "proj" });
  },
  zyrz() {
    const zq = L.zyq.map((x, i) => listenSlide(x.c, [x.z, ...x.d], 0, `聽音選注音：${x.c}`, { cls: "zyopt", html: z => `<span class="ui zyo">${z}</span>`, stem: el("div", { class: "bigchar nozy" }, x.c), hint: "聽一聽，選出對的注音。" }));
    const zw = L.zyw.map((x, i) => listenSlide(x.w, [x.z, ...x.d], 0, `拼讀詞語：${x.w}`, { cls: "zyopt", html: z => `<span class="ui zyo">${z}</span>`, stem: el("div", { class: "bigword nozy" }, x.w), hint: "聽詞語，選出對的注音。" }));
    const rd = [...L.must.map(ch => { const c = L.cards.find(x => x.c === ch); const done = selfRead(`認讀：${ch}`); const sb = sayBtn(() => `${ch}，${c.word}的${ch}`, "對答案"); sb.hidden = !proj(); sb.classList.add("bigsay");
        const b = el("button", { type: "button", class: "btn solid only-stu" }, "我讀完了"); b.onclick = () => { done(); b.remove(); sb.hidden = false; sb.click(); };
        return slide("", el("div", { class: "flashc" }, `<span class="bigchar nozy must">${ch}</span>`), el("div", { class: "hint", style: "text-align:center" }, "先自己讀一次，再按喇叭對答案。"), tools(b, sb)); }),
      ...L.radsort.map(R => slide("", el("div", { class: "radcard" }, `${pic(R.img, R.r)}<span class="bigchar nozy">${R.r}</span>`), el("div", { class: "hint", style: "text-align:center" }, R.note.replace("這些字", "有這個部首的字")), sayBtn(`${R.r}部`, "唸部首")))];
    const secs = [{ name: "聽音選注音", hint: "每次做一小段就好。", slides: zq }, { name: "拼讀詞語", slides: zw }, { name: "認讀", hint: "必學字與部首卡。", slides: rd }];
    if (!proj()) secs.push({ name: "完成", slides: [finishSlide()] });
    return deck(secs, { submit: !proj() });
  },

  review() {
    const T = tier();
    if (L.kind === "map" && T !== "base") return mapReview(T);
    /* 題庫抽題：每一大題有 pick 時，學生每次抽 pick 題；同一台平板先出還沒做過的題目，全部做過再重新輪（投影時全部顯示） */
    const drawItems = E => {
      const all = E.items.map((x, i) => Object.assign({ _no: i + 1 }, x));
      if (proj() || !E.pick || all.length <= E.pick) return all;
      const key = `exseen:${L.id}:${E.type}:${String(load("who") || "").trim() || "_"}`; let seen = [];
      try { seen = JSON.parse(localStorage.getItem(key) || "[]"); } catch (e) { seen = []; }
      let fresh = all.filter(x => !seen.includes(x._no)); if (fresh.length < E.pick) { seen = []; fresh = all.slice(); }
      const pick = shuffle(fresh).slice(0, E.pick).sort((a, b) => a._no - b._no);
      try { localStorage.setItem(key, JSON.stringify(seen.concat(pick.map(x => x._no)))); } catch (e) {}
      return pick;
    };
    if (T === "base") {
      const s = drawItems({ type: "rvb", pick: L.rvbPick, items: L.rvb }).map((x, i) => x.pics ? picSlide(x.q, x.pics, 0, `綜合練習#${x._no}`, { auto: true }) : listenSlide(x.say, x.opts, 0, `綜合練習#${x._no}`, { cls: "bigc", stem: el("div", { class: "stem" }, mk(x.q)) }));
      return deck([{ name: "聽題點選", hint: "聽題目，按出答案。", slides: s }, { name: "完成", slides: [finishSlide()] }], { submit: true });
    }
    /* 照試卷原題出題，依大題分節 */
    const ZY = t => `<span class="ui zyk">${t}</span>`;
    const secs = L.exam.map(E0 => {
      const E = Object.assign({}, E0, { items: drawItems(E0) });
      const k = E.sec; let sl = [];
      if (E.type === "wz") sl = E.items.map((it, n) => {
        const tgt = it.ask === "zy" ? `「${nz(it.t)}」` : `「${ZY(it.t)}」`;
        const stem = el("div", { class: "stem big-line" }, `${n + 1}. ${it.pre}${tgt}${it.post}`);
        const lab = `${k}#${(typeof it !== "undefined" ? it : x)._no}：${it.pre}${it.t}${it.post}`;
        /* 寫注音、寫國字都可以按「提示」逐步看提示（第一次一部分、第二次全部） */
        if (it.ask === "zy") { const t = zhuyinTask({ c: it.t, cz: it.ans }, () => {}, { q: lab, hints: true, head: "" }); const s = slide("exzy", kick(k), el("div", { class: "inst" }, "寫出「」裡的注音。"), stem, t); s.dataset.nofit = "1"; s.reveal = t.reveal; return s; }
        const card = L.cards.find(c => c.c === it.ans) || { c: it.ans, st: "" };
        const w = writeTask(card, () => {}, { q: lab, head: "" });
        const s = slide("exzy", kick(k), el("div", { class: "inst" }, "寫出「」裡注音的國字。"), stem, w); s.dataset.nofit = "1"; s.reveal = w.reveal; return s; });
      else if (E.type === "fix") sl = E.items.map(x => { const s = fixSlide(x); const kk = s.querySelector(".kicker"); if (kk) kk.textContent = k; return s; });
      else if (E.type === "mean") { const box = `<div class="exbox">${E.box.join("<br>")}</div>`;
        sl = stuOrder(E.items).map(([x], n) => { const c = choiceQ(`${box}${n + 1}. ${x.s.replace(E.w || "代表", `<b class="kw">${E.w || "代表"}</b>`)}`, ["①", "②"], x.ans, `${k}#${(typeof it !== "undefined" ? it : x)._no}`); const s = slide("", kick(k), sayRow(c), c); s.reveal = c.reveal; return s; }); }
      else if (E.type === "zyword") sl = E.items.map((it, n) => {
        /* 只考造詞：字和注音都給，用這個字造一個詞（老師意見：寫注音已經和「寫國字或注音」重複） */
        const lab = `${k}#${(typeof it !== "undefined" ? it : x)._no}：${it.c}（造詞）`;
        const p = produce({ modes: ["write", "type", "say"], label: lab, answer: it.ref, check: v => !v.includes(it.c) ? { st: "no", msg: `要用到「${it.c}」` } : (v === it.ref ? { st: "ok" } : { st: "check", msg: "老師會再確認這個詞" }) });
        const s = slide("", kick(k), el("div", { class: "stem big-line" }, `${n + 1}. <span class="bigc1">${it.c}</span>`), el("div", { class: "inst" }, `用「${nz(it.c)}」造一個詞。`), p); s.reveal = p.reveal; return s; });
      else if (E.type === "circle") sl = E.items.map((x, n) => { const c = (x.gen ? choiceShuf : choiceQ)(`${n + 1}. ${x.s.replace("{}", "（　　）")}`, x.opts, ...(x.gen ? [] : [x.ans]), `${k}#${(typeof it !== "undefined" ? it : x)._no}`); const s = slide("", kick(k), el("div", { class: "inst" }, "選出句子裡適當的詞語。"), sayRow(c), c); s.reveal = c.reveal; return s; });
      else if (E.type === "fillpick") sl = E.items.map((x, n) => fillPickSlide(x, `${k}#${(typeof it !== "undefined" ? it : x)._no}`, k));
      else if (E.type === "mc") sl = E.items.map((x, n) => { const c = (x.gen ? choiceShuf : choiceQ)(`${n + 1}. ${x.q.replace(/[「」]　[「」]/, "「　」")}`, x.opts.map(o => x.zyopts ? o.replace(/「(.+?)」/, (m, z) => `「${ZY(z)}」`) : x.nzopts ? o.replace(/「(.+?)」/, (m, z) => `「${nz(z)}」`) : o), ...(x.gen ? [] : [x.ans]), `${k}#${(typeof it !== "undefined" ? it : x)._no}`); const s = slide("", kick(k), sayRow(c), c); s.reveal = c.reveal; return s; });
      else if (E.type === "copy") sl = E.items.map((x, n) => x.cards ? copyLevelSlide(x, k, n) : (() => { const w = writeBox(`${k}#${(typeof it !== "undefined" ? it : x)._no}`); w.querySelector("textarea").placeholder = x.stem;
        return slide("", kick(k), el("div", { class: "stem big-line" }, `${n + 1}. ${x.orig}`), el("div", { class: "stem big-line" }, `• ${x.stem}`), w, refBox(esc(x.ref))); })());
      else if (E.type === "own") sl = E.items.map((x, n) => { const w = writeBox(`${k}：${x.pat}`);
        return slide("", kick(k), el("div", { class: "stem big-line" }, `${n + 1}. ${x.pat}`), w, refBox(esc(x.ref))); });
      return { name: k.replace(/^.、/, ""), slides: sl };
    });
    if (T === "proj") return deck(secs);
    return deck([...secs, { name: "完成", slides: [finishSlide()] }], { submit: true });
  },
};

/* ── 句子共用 ── */
const blk3 = (arr, cols) => { const d = el("div", { class: "blocks" }); arr.forEach((t, k) => d.append(el("span", { class: "blk " + cols[k % cols.length] }, t))); return d; };
/* 照樣寫：看例子 → 選詞組合 → 判斷 → 自己寫 */
function phraseSec() {
  const ps = [];
  L.phrase2.forEach((P, pi) => {
    const cols = ["b2", "b1", "b3", "b4"].slice(0, P.blocks.length);
    const ex = el("div", { class: "demos" }); [P.split, ...P.more].forEach(a => ex.append(blk3(a, cols)));
    ps.push(slide("", kick(`${P.pat}：看例子`), blk3(P.blocks, cols), el("div", { class: "inst" }, `課文：${P.orig}`), ex));
    P.items.forEach((it, i) => ps.push(phraseSlide(Object.assign({ pat: P.pat, orig: P.orig }, it), `${pi}-${i}`)));
    P.judge.forEach((x, i) => { const c = choiceShuf(`哪一個詞放進去最合適？<br>${x.q}`, x.opts, `照樣寫判斷：${x.q}`); const s = slide("", kick(`${P.pat}：選一選`), sayRow(c), c); s.reveal = c.reveal; ps.push(s); });
    { const w = writeBox(`照樣寫：${P.pat} 自己寫`); ps.push(slide("", kick(`${P.pat}：自己寫`), el("div", { class: "inst" }, P.own), w, refBox(esc(P.items[0].ref)))); }
  });
  return { name: "照樣寫", hint: "看例子 → 選詞組合 → 選一選 → 自己寫", slides: ps, seq: true };
}
/* 點選詞卡放進寫作框，也可以自己打 */
function ideaBox(label, pre, post, ideas) {
  const w = writeBox(label); const ta = w.querySelector("textarea"); ta.value = pre + (post || "");
  const bank = el("div", { class: "bank ideas2" }); bank.append(el("span", { class: "ideai" }, "💡"));
  ideas.forEach(t => { const c = el("button", { type: "button", class: "chip" }, t); c.onclick = () => { ta.value = pre + t + (post || "。"); ta.dispatchEvent(new Event("input")); if (ta.onchange) ta.onchange(); }; bank.append(c); });
  const d = el("div"); d.append(bank, el("div", { class: "inst" }, "點一張想法卡，或在下面自己打、自己改："), w); return d;
}
/* 句型鷹架（資料驅動）：看示範 → 找一找 → 判斷 → 換一換 → 配一配 → 補完 → 自己造句；基礎層做到配一配，再排詞卡、說說看 */
function patternSlides(P, T) {
  const C = P.cols; const leg = () => blk3(P.blocks, C); const sent = a => a.join(P.join) + "。";
  const out = []; const base = T === "base"; const n = base ? ["①", "②", "③", "④", "⑤", "⑥", "⑦"] : ["①", "②", "③", "④", "⑤", "⑥", "⑦"];
  let k = 0; const st = t => `${n[k++]} ${t}`;
  /* ① 看示範 */
  { const ex = el("div", { class: "demos" }); (base ? P.demos.slice(0, 2) : P.demos).forEach(d => { const r = el("div", { class: "demo1" }); r.append(blk3(d, C), sayBtn(sent(d), "唸句子")); ex.append(r); });
    out.push(slide("", kick(st("看示範")), leg(), ex, el("div", { class: "hint" }, P.demoHint))); }
  /* ② 找一找 */
  { const t = st("找一找"); (base ? P.find.slice(0, 1) : P.find).forEach((f, i) => {
      const fixed = new Set([...(f.fixed || []), P.key]); const q = qid(`${P.pat}認識結構${i + 1}`); const tip = (P.findTip || {})[f.what] || "";
      const line = el("div", { class: "stem big-line findline" }); const msg = el("div", { class: "segmsg", "aria-live": "polite" }); let done = false;
      f.parts.forEach((x, j) => { if (/^[，。]$/.test(x) || fixed.has(x)) { line.append(x); return; }
        const b = el("button", { type: "button", class: "seg" }, x); b.onclick = () => { if (done) return; const ok = j === f.tgt; if (!proj()) logAns(q, ok, x);
          if (ok) { done = true; b.classList.add("blk", "b1"); msg.innerHTML = `<span class="okmsg">√ 對！這是「${f.what}」。</span>`; root.classList.add("answered"); }
          else { b.classList.add("shake"); setTimeout(() => b.classList.remove("shake"), 400); msg.innerHTML = `<span class="nomsg">這不是${f.what}。${tip}</span>`; } }; line.append(b); });
      const root = el("div"); root.append(line, msg);
      const s = slide("", kick(t), el("div", { class: "inst" }, `按出句子裡的「${f.what}」。`), leg(), root, sayBtn(f.parts.join(""), "唸句子"));
      s.reveal = () => { const b = [...line.querySelectorAll(".seg")].find(x => x.textContent === f.parts[f.tgt]); if (b) b.classList.add("blk", "b1"); }; out.push(s); }); }
  /* ③ 判斷（標準層） */
  if (!base) { const t = st("選一選"); P.judge.forEach((x, i) => { const c = choiceShuf(`${x.q}<br>哪一個放進〔　〕最合適？`, x.opts, `${P.pat}：選一選${i + 1}`); const s = slide("", kick(t), sayRow(c), c); s.reveal = c.reveal; out.push(s); }); }
  /* ④ 換一換：只換一個色塊 */
  { const x = P.swap1; const t = st("換一換"); const q = qid(`${P.pat}：${t}`); const line = el("div", { class: "stem big-line" }); const lab = P.blocks[x.slot].replace(/^.*＋/, "");
    const paint = v => { line.innerHTML = `${x.pre}<span class="slot2 ${C[x.slot]}">${v || lab}</span>${x.post}`; }; paint();
    const bank = el("div", { class: "bank" }); (base ? x.base : x.opts).forEach(v => { const c = el("button", { type: "button", class: "chip" }, v); c.onclick = () => { paint(v); if (!proj()) logText(q, x.pre + v + x.post); root.classList.add("answered"); }; bank.append(c); });
    const own = el("input", { type: "text", class: "ownin", placeholder: "自己打", "aria-label": "自己打", maxlength: "16" }); own.addEventListener("input", () => paint(own.value.trim())); own.addEventListener("change", () => { if (own.value.trim() && !proj()) { logText(q, x.pre + own.value.trim() + x.post); root.classList.add("answered"); } });
    const orow = el("div", { class: "ownrow" }, "✏️ "); orow.append(own); const root = el("div"); root.append(line, bank, orow);
    out.push(slide("", kick(t), el("div", { class: "inst" }, `選一個「${lab}」放進句子，也可以自己打。唸唸看。`), leg(), root)); }
  /* ⑤ 配一配：兩排詞卡各自打亂 */
  { const W = P.swap2; const pairs = base && W.base ? W.pairs.filter(p => W.base.includes(p[0])) : W.pairs;
    const sw = swapSlide({ s3: { pairs } }, T, { pre: W.pre, mid: W.mid, a: W.a, b: W.b, title: st(`配一配：「${W.a}」和「${W.b}」`) });
    if (!base) { const w = writeBox(`${P.pat}：自己組一句`); const d = el("div", { class: "ownbox" }); d.append(el("div", { class: "inst" }, "也可以自己打一句："), w); sw.querySelector(".combo").append(d); }
    out.push(sw); }
  if (base) {
    const B = P.base;
    out.push(cardOrderSlide(B.cards, `${P.pat}詞卡排句1`), cardOrderSlide(B.cards2, `${P.pat}詞卡排句2`));
    const re = new RegExp(B.re); const p = produce({ modes: ["say", "type"], label: `${P.pat}：說說看`, answer: B.ref, check: t => re.test(t) ? { st: "check", msg: "老師會再看看" } : { st: "no", msg: `要用到「${P.key}」` } });
    out.push(slide("", kick("⑥ 換一個詞說說看"), el("div", { class: "stem big-line" }, B.say), el("div", { class: "inst" }, B.ask), p));
    out.push(slide("", kick("參考例句"), el("div", { class: "refcard big-line" }, esc(B.ref)), sayBtn(B.ref, "唸例句")));
    return out;
  }
  /* ⑥ 補完句子 */
  { const t = st("補完句子"); P.fill.forEach((x, i) => out.push(slide("", kick(t), el("div", { class: "stem big-line" }, `${x.pre}〔　　〕${x.post || "。"}`), ideaBox(`${P.pat}：補完句子${i + 1}`, x.pre, x.post, x.ideas)))); }
  /* ⑦ 自己造句 */
  { const w = writeBox(`${P.pat}：自己造句`); const cards = el("div", { class: "sitcards" });
    P.cards.forEach(([h, eg]) => { const c = el("button", { type: "button", class: "sitc" }, `<b>${h}</b><span>${eg}</span>`); c.onclick = () => { cards.querySelectorAll(".sitc").forEach(z => z.classList.remove("on")); c.classList.add("on"); }; cards.append(c); });
    const c4 = el("div", { class: "selfck only-stu" }); c4.append(el("div", { class: "hint" }, "寫完檢查："), checklist(P.ck));
    out.push(slide("", kick(st("自己造句")), el("div", { class: "inst" }, P.ownTip), cards, w, c4, refBox(esc(P.ownRef)))); }
  return out;
}
function sentsView() {
  const T = tier(); const secs = [];
  L.sents.forEach(P => { if (T === "base" && !P.base) return;
    secs.push({ name: P.pat, hint: T === "base" ? "看示範 → 找一找 → 換一換 → 配一配 → 排排看 → 說說看" : "看示範 → 找一找 → 選一選 → 換一換 → 配一配 → 補完 → 自己造句", slides: patternSlides(P, T), seq: true }); });
  if (T !== "base" && L.phrase2) secs.push(phraseSec());
  if (T !== "proj") secs.push({ name: "完成", slides: [finishSlide()] });
  return deck(secs, { submit: T !== "proj" });
}

/* 試卷「填入正確的答案」：先按空格，再按上面的字（或注音）填入 */
function fillPickSlide(x, label, k) {
  const q = qid(label); const parts = x.s.split("{}"); const line = el("div", { class: "stem big-line fpline" }); const blanks = []; let cur = 0;
  const show = t => x.zy ? `<span class="ui zyk">${t}</span>` : nz(t);
  const nzJi = t => x.zy ? t.replace(new RegExp(`[${x.nzc || "濟"}][\\u{E0100}-\\u{E01EF}]?`, "gu"), m => nz(m)) : t;
  parts.forEach((t, i) => { line.insertAdjacentHTML("beforeend", nzJi(t)); if (i < parts.length - 1) { const b = el("button", { type: "button", class: "fpb" }, "（　）"); b.onclick = () => sel(blanks.indexOf(b)); blanks.push(b); line.append(b); } });
  const sel = i => { cur = i; blanks.forEach((b, j) => b.classList.toggle("on", j === i)); };
  const box = el("div", { class: "exbox fpopts" }); (proj() ? x.opts : shuffle(x.opts)).forEach(o => { const c = el("button", { type: "button", class: "chip" }, show(o)); c.onclick = () => { const b = blanks[cur]; if (!b) return; b.dataset.v = o; b.innerHTML = `（${show(o)}）`; b.classList.remove("no"); const nx = blanks.findIndex(z => !z.dataset.v); sel(nx < 0 ? cur : nx); }; box.append(c); });
  const res = el("div", { class: "pres", "aria-live": "polite" });
  const ck = el("button", { type: "button", class: "btn solid" }, "檢查"); ck.onclick = () => { if (blanks.some(b => !b.dataset.v)) { res.innerHTML = '<span class="nomsg">還有空格沒有填。</span>'; return; }
    let bad = 0; blanks.forEach((b, i) => { const ok = b.dataset.v === x.ans[i]; b.classList.toggle("no", !ok); b.classList.toggle("ok", ok); if (!ok) bad++; });
    logAns(q, !bad, blanks.map(b => b.dataset.v).join("、")); res.innerHTML = bad ? `<span class="nomsg">有 ${bad} 個不對，改改看。</span>` : '<span class="okmsg">√ 全部正確！</span>'; if (!bad) wrap.classList.add("answered"); };
  sel(0); const wrap = el("div"); wrap.append(box, line, tools(ck), res);
  const s = slide("", kick(k), el("div", { class: "inst" }, "先按空格，再按方框裡的答案。"), wrap); s.dataset.nofit = "1";
  s.reveal = () => blanks.forEach((b, i) => { b.dataset.v = x.ans[i]; b.innerHTML = `（${show(x.ans[i])}）`; }); return s;
}

/* 部首歸類：按出有這個部首的字 */
function radSortSlide(R) {
  const all = L.radsort; const others = all.filter(x => x !== R).flatMap(x => [...x.must, ...x.known]);
  const right = [...R.must, ...R.known]; const opts = shuffle([...right, ...shuffle(others).slice(0, 3)]);
  const qs = {}; const box = el("div", { class: "rsort" }); let left = right.length;
  const res = el("div", { class: "pres", "aria-live": "polite" });
  opts.forEach(ch => { const b = el("button", { type: "button", class: "rchip nozy" + (R.must.includes(ch) ? " must" : "") }, ch); const ok = right.includes(ch);
    b.onclick = () => { if (b.classList.contains("ok")) return; if (proj()) { b.classList.toggle("sel"); return; } const q = qs[ch] || (qs[ch] = qid(`部首歸類「${R.r}」：${ch}`)); logAns(q, ok, ch);
      if (ok) { b.classList.add("ok"); if (--left === 0) { box.classList.add("answered"); res.innerHTML = `<span class="okmsg">√ 全部找到了！</span>${R.note}`; } } else { b.classList.add("no", "shake"); setTimeout(() => b.classList.remove("no", "shake"), 500); res.innerHTML = `<span class="nomsg">「${nz(ch)}」沒有「${R.r}」。</span>`; } };
    box.append(b); });
  const s = slide("", el("div", { class: "radcard sm" }, `${pic(R.img, R.r)}<span class="bigchar nozy">${R.r}</span>`), el("div", { class: "hint", style: "text-align:center" }, `按出有「${R.r}」的字（共 ${right.length} 個）。`), box, res);
  s.reveal = () => { box.querySelectorAll(".rchip").forEach(b => { if (right.includes(b.textContent)) b.classList.add("ok"); }); res.innerHTML = R.note; };
  return s;
}
/* 替換：情況、做什麼兩排詞卡各自打亂，配成合理的一組 */
function swapSlide(J, T, o = {}) {
  const O = Object.assign({ pre: "假如", mid: "，我們就", a: "情況", b: "做什麼", title: "③ 替換：換「情況」和「做什麼」" }, o);
  const P = J.s3.pairs; const q = qid(O.title); let selA = null, selB = null, n = 0;
  const line = el("div", { class: "stem big-line" }); const paint = () => { line.innerHTML = `${O.pre}<span class="slot2 b1">${selA === null ? O.a : P[selA][0]}</span>${O.mid}<span class="slot2 b3">${selB === null ? O.b : P[selB][1]}</span>。`; };
  const msg = el("div", { class: "segmsg", "aria-live": "polite" }); const got = el("ol", { class: "cgot" });
  const colA = el("div", { class: "ccol" }), colB = el("div", { class: "ccol" });
  colA.append(el("div", { class: "chead" }, `<span class="blk b1">${O.a}</span>`)); colB.append(el("div", { class: "chead" }, `<span class="blk b3">${O.b}</span>`));
  const bA = shuffle(P.map((x, k) => k)).map(k => { const b = el("button", { type: "button", class: "ccard" }, P[k][0]); b.onclick = () => { bA.forEach(x => x.classList.remove("sel")); b.classList.add("sel"); selA = k; paint(); check(); }; colA.append(b); return b; });
  const bB = shuffle(P.map((x, k) => k)).map(k => { const b = el("button", { type: "button", class: "ccard" }, P[k][1]); b.onclick = () => { bB.forEach(x => x.classList.remove("sel")); b.classList.add("sel"); selB = k; paint(); check(); }; colB.append(b); return b; });
  const used = new Set();
  function check() {
    if (selA === null || selB === null) return; const s = `${O.pre}${P[selA][0]}${O.mid}${P[selB][1]}。`; const key = selA + "-" + selB;
    if (used.has(key)) { msg.innerHTML = '<span class="hint">這一句已經組過了。</span>'; return; }
    if (selA === selB) { used.add(key); n++; if (!proj()) logAns(q, true, s); msg.innerHTML = '<span class="okmsg">√ 通順！</span>'; got.append(el("li", {}, s)); }
    else { msg.innerHTML = '<span class="pendmsg">唸唸看：前後合理嗎？</span>'; const a = el("button", { type: "button", class: "btn only-stu" }, "我覺得合理，請老師看"); a.onclick = () => { used.add(key); n++; logText(q, `${s}（學生覺得合理，待老師確認）`); got.append(el("li", { class: "pend" }, s + ' <small>老師會確認</small>')); msg.innerHTML = ""; root.classList.add("pending"); if (n >= 2) root.classList.add("answered"); else if (n === 1) msg.innerHTML = '<div class="tipch">組好一句了！還要再組一句：左右各換一張卡。</div>'; }; msg.append(a); }
    if (n >= 2) root.classList.add("answered");
    else if (n === 1 && !proj()) msg.insertAdjacentHTML("beforeend", '<div class="tipch">組好一句了！還要再組一句：左右各換一張卡。</div>');
  }
  paint(); const cols = el("div", { class: "ccols" }); cols.append(colA, colB);
  const root = el("div", { class: "combo" }); root.append(line, msg, cols, got);
  const s = slide("", kick(O.title), el("div", { class: "hint" }, `左邊選一個「${O.a}」，右邊選一個「${O.b}」，組成合理的句子。至少組兩句。`), root);
  s.reveal = () => { got.innerHTML = ""; P.forEach(p => got.append(el("li", {}, `${O.pre}${p[0]}${O.mid}${p[1]}。`))); };
  return s;
}
/* 詞卡排句：依序按詞卡排成句子，也可以用說的 */
function cardOrderSlide(cards, label) {
  const q = qid(label); const box = el("div", { class: "ord" }); const line = el("div", { class: "ordline big-line" }); const pool = el("div", { class: "bank" });
  let seq = []; const res = el("div", { class: "pres", "aria-live": "polite" });
  const paint = () => { line.innerHTML = seq.length ? seq.map(k => `<span class="wchip">${cards[k]}</span>`).join("") : '<span class="hint">按下面的詞卡排成句子</span>'; };
  const btns = shuffle(cards.map((c, k) => k)).map(k => { const b = el("button", { type: "button", class: "chip" }, cards[k]); b.onclick = () => { if (box.classList.contains("answered")) return; seq.push(k); b.disabled = true; paint();
      if (seq.length === cards.length) { const ok = seq.every((x, i) => x === i); const s = seq.map(x => cards[x]).join(""); logAns(q, ok, s); if (ok) { box.classList.add("answered"); res.innerHTML = '<span class="okmsg">√ 排對了！唸唸看。</span>'; res.append(sayBtn(cards.join("").replace("放晴", "放晴，"), "唸句子")); } else { res.innerHTML = '<span class="nomsg">唸唸看，順不順？</span>再排一次。'; setTimeout(() => { seq = []; btns.forEach(x => x.disabled = false); paint(); }, 900); } } }; pool.append(b); return b; });
  const back = el("button", { type: "button", class: "btn" }, "退一張"); back.onclick = () => { if (box.classList.contains("answered") || !seq.length) return; const k = seq.pop(); btns.find(b => b.textContent === cards[k]).disabled = false; paint(); };
  paint(); box.append(line, pool, tools(back), res);
  const s = slide("", kick("詞卡排句"), el("div", { class: "inst" }, "照順序按詞卡，排成一句話。排好後大聲唸一次。"), box);
  s.reveal = () => { seq = cards.map((c, k) => k); paint(); }; return s;
}

/* ══════════ 學習地圖（參考三年級網站：逐步揭示、重點標色；學生版加檢核題，寫作用六年級網站的分步驟鷹架）══════════ */
const MCAT = { "人物": "who", "時間": "when", "地點": "where", "事件": "what", "形容": "adj", "動作": "act", "句型": "pat", "心情": "feel", "想法": "think" };
/* 在句子裡把加上的詞語依類別標色；比對時略過多音字的選字符號 */
function mapMark(s, add) {
  const VS = /[\u{E0100}-\u{E01EF}]/u, g = [];
  [...s].forEach(ch => { if (VS.test(ch) && g.length) g[g.length - 1] += ch; else g.push(ch); });
  const P = g.map(x => x[0]).join(""), marks = [];
  [...add].sort((a, b) => plainText(b[0]).length - plainText(a[0]).length).forEach(([k, c]) => {
    const pk = plainText(k); let from = 0, at;
    while ((at = P.indexOf(pk, from)) >= 0) { const a = at, b = at + pk.length; if (!marks.some(m => a < m.b && b > m.a)) marks.push({ a, b, c }); from = b; }
  });
  let out = "";
  g.forEach((x, j) => { const st = marks.find(m => m.a === j); if (st) out += `<b class="mcat c-${MCAT[st.c] || "adj"}">`; out += x; if (marks.some(m => m.b === j + 1)) out += "</b>"; });
  return out;
}
const mtag = c => `<span class="mtag c-${MCAT[c] || "adj"}">${c}</span>`;
function mapView() {
  const M = L.map, T = tier(), B = M.burger;
  const mslide = (...a) => { const x = slide(...a); x.dataset.nofit = "1"; return x; };
  const showBtn = (label, fn) => { const b = el("button", { type: "button", class: "btn solid mapbtn" }, label); b.onclick = () => { fn(); b.disabled = true; }; return b; };
  /* 做漢堡：一層一層亮出來 */
  const burgerSlide = () => {
    const row = el("div", { class: "mburg" }); let k = 0;
    const cells = B.map((b, i) => el("div", { class: "mbcell" }, `${pic(b.pic, b.part)}<span class="mno">${i + 1}</span><span class="mnm">${b.no}：${b.part}</span><span class="mbw">${b.what}</span><span class="mpg">${b.why}</span>`));
    cells.forEach(c => row.append(c));
    const nx = el("button", { type: "button", class: "btn solid mapbtn" }, "🍔 加上下一層");
    nx.onclick = () => { if (k < cells.length) cells[k++].classList.add("on"); if (k >= cells.length) nx.disabled = true; };
    if (!proj()) cells.forEach(c => c.classList.add("on"));   // 學生自己看：一次全部顯示
    const s = mslide("mapslide", kick("寫作有方法──擴寫句子"), el("div", { class: "inst" }, "怎樣把意思簡單的短句，變成豐富、完整的長句？擴寫句子就像做漢堡。"), row, proj() ? tools(nx) : null);
    s.reveal = () => { while (k < cells.length) nx.click(); }; return s;
  };
  /* 擴寫三步驟（課本例句）：先看上一步的句子，按 🔍 看這一步加了什麼 */
  const E = M.expand;
  const stepSlide = (st, i) => {
    const prev = i ? E.steps[i - 1].s : E.base, b = B[i];
    const sent = el("div", { class: "msent big-line" }, prev), exp = el("div", { class: "mexp", hidden: "" });
    exp.innerHTML = (st.four ? `<div class="mparts">${st.four.map(([a, v]) => `<div class="mpart">${mtag(a)}<span>${v}</span></div>`).join("")}</div>` : "")
      + `<div class="mparts">${st.add.map(([w, c]) => `<div class="mpart">${mtag(c)}<span>${w}</span></div>`).join("")}</div>`;
    const btn = showBtn(`🔍 看${b.no}加了什麼`, () => { sent.innerHTML = mapMark(st.s, st.add); exp.hidden = false; });
    const s = mslide("mapslide", kick(`${b.no}：加上「${b.what}」`), el("div", { class: "mrule" }, `${pic(b.pic, b.part)}${b.part}＝${b.what}（${b.why}）`), el("div", { class: "inst" }, i ? "這是上一步的句子：" : "原來的句子："), sayRow(sent), sent, tools(btn), exp);
    s.reveal = () => btn.click(); return s;
  };
  const noteSlide = () => mslide("mapslide", kick("比一比：擴寫前、擴寫後"),
    el("div", { class: "inst" }, "原來的句子："), el("div", { class: "msent" }, E.base),
    el("div", { class: "inst" }, "擴寫以後："), el("div", { class: "msent mlong" }, mapMark(E.steps[2].s, E.steps.flatMap(x => x.add))),
    el("div", { class: "mrule" }, `💡 ${E.note}`));
  /* 我會運用：按「下一步」一步一步擴寫 */
  const applySlide = (A, n) => {
    const sent = el("div", { class: "msent big-line" }, A.base), lab = el("div", { class: "mrule" }, "原來的句子"); let k = 0; const all = [];
    const nx = el("button", { type: "button", class: "btn solid mapbtn" }, "➕ 下一步");
    nx.onclick = () => { if (k >= A.steps.length) return; const st = A.steps[k]; all.push(...st.add); sent.innerHTML = mapMark(st.s, all); lab.innerHTML = `${pic(B[k].pic, B[k].part)}${B[k].no}：加上「${B[k].what}」　${st.add.map(([, c]) => c).filter((c, i, a) => a.indexOf(c) === i).map(mtag).join("")}`; k++; if (k >= A.steps.length) nx.disabled = true; };
    const s = mslide("mapslide", kick(`我會運用 ${n + 1}：「${A.base}」`), el("div", { class: "mapply2" }, pic(A.pic, "")), el("div", { class: "inst" }, proj() ? "想一想：可以加上什麼？說說看，再按「下一步」。" : "先想想看可以加上什麼，再按「下一步」看例子。"), lab, sayRow(sent), sent, tools(nx));
    s.reveal = () => { while (k < A.steps.length) nx.click(); }; return s;
  };
  /* 動手擴寫（學生）：一步一步寫，上一步寫好的句子會帶到下一步；想法卡放進游標的位置 */
  const pracSlides = (P, n) => { const tas = [];
    return P.steps.map((st, i) => {
      const b = B[i], w = writeBox(`動手擴寫${n + 1}：${P.base}（${b.no}）`), ta = w.querySelector("textarea"); ta.rows = 3; tas.push(ta);
      const bank = el("div", { class: "bank ideas2" }); bank.append(el("span", { class: "ideai" }, "💡"));
      st.ideas.forEach(t => { const c = el("button", { type: "button", class: "chip" }, t); c.onclick = () => { const a = ta.selectionStart ?? ta.value.length, z = ta.selectionEnd ?? a; ta.value = ta.value.slice(0, a) + t + ta.value.slice(z); ta.focus(); const p = a + t.length; ta.setSelectionRange(p, p); ta.onchange(); }; bank.append(c); });
      const s = slide("", kick(`動手擴寫 ${n + 1}：${b.no}`), el("div", { class: "mrule" }, `${pic(b.pic, b.part)}加上「${b.what}」`),
        el("div", { class: "inst" }, i ? "上一步寫好的句子已經放在下面。先按一下要加的位置，再按想法卡；也可以自己打、自己改。" : `原來的句子是「${P.base}」。先按一下要加的位置，再按想法卡；也可以自己打。`),
        bank, w, el("div", { class: "selfck" }, ""), refBox(esc(st.ref)));
      s.querySelector(".selfck").append(el("div", { class: "hint" }, "寫完檢查："), checklist(["句子的意思沒有改變", `有加上${b.what}`, "有標點符號"]));
      s.onshow = () => { if (!ta.value.trim()) { ta.value = i ? (tas[i - 1].value.trim() || P.steps[i - 1].ref) : P.base; ta.onchange(); } };
      return s; }); };
  /* 認識書法家 */
  const W = M.wang;
  const wangSlide = () => { const t = el("div", { class: "stem big-line" }, W.intro); const who = el("div", { class: "mwho" }, W.who.map(([n, p]) => `<span class="mwc">${pic(p, n)}<b>${n}</b></span>`).join(""));
    return mslide("mapslide", kick("認識書法家──王羲之"), splitBox([el("div", { class: "mwpic" }, pic("wang", "王羲之"))], [sayRow(t), t, el("div", { class: "inst" }, "故事裡的人物："), who])); };
  const comicSlide = (ps, from) => { const g = el("div", { class: "mcomic" }); let k = 0;
    const cells = ps.map((p, i) => { const c = el("div", { class: "mpanel" }, `<span class="mno">${from + i + 1}</span>${pic(p.pic, "")}<div class="mbub"><b>${p.who}：</b>${p.say}</div>`); c.querySelector(".mbub").append(sayBtn(`${plainText(p.who)}說：${plainText(p.say)}`, "唸")); g.append(c); return c; });
    const nx = el("button", { type: "button", class: "btn solid mapbtn" }, "👉 下一格");
    nx.onclick = () => { if (k < cells.length) cells[k++].classList.add("on"); if (k >= cells.length) nx.disabled = true; };
    if (!proj()) cells.forEach(c => c.classList.add("on"));
    const s = mslide("mapslide", kick(`王羲之的故事（${from + 1}～${from + ps.length}）`), g, proj() ? tools(nx) : null); s.reveal = () => { while (k < cells.length) nx.click(); }; return s; };
  const comics = [comicSlide(W.panels.slice(0, 4), 0), comicSlide(W.panels.slice(4), 4)];
  const qSlides = () => W.qs.map((x, i) => slide("", kick(`提問 ${i + 1}`), el("div", { class: "pq big" }, `<div class="pqi">${ICON_S}<span>${x.q}</span></div>`)));
  const storySlide = () => proj() ? mslide("mapslide", kick("說說看：王羲之的故事"), el("div", { class: "frame" }, `<span class="flab">句框</span>${esc(W.story.frame)}`))
    : frameSlide("說說看或寫寫看：王羲之的故事。", W.story.frame, W.story.ref, "說說王羲之的故事", W.story.ck);
  const R = L.rvs || [], by = k => R.filter(x => x.sec === k && x.type === "choice");
  const ck = x => { const c = choiceShuf(x.q, x.opts, `${x.k}：${x.q}`); const s = slide("", kick(x.k), sayRow(c), c); s.reveal = c.reveal; return s; };
  if (T === "proj") return deck([
    { name: "做漢堡", hint: "擴寫句子像做漢堡：麵包、肉片、青菜一層一層加上去。", slides: [burgerSlide()] },
    { name: "擴寫三步驟", hint: "按 🔍 看每一步加了什麼，顏色代表加上的種類。", slides: [...E.steps.map(stepSlide), noteSlide()] },
    { name: "我會運用", hint: "先請學生說說看可以加上什麼，再按「下一步」。", slides: M.apply.map(applySlide) },
    { name: "認識書法家", hint: "按「下一格」一格一格看漫畫。", slides: [wangSlide(), ...comics] },
    { name: "提問", slides: qSlides() },
    { name: "說故事", hint: "用句框說說王羲之的故事。", slides: [storySlide()] },
  ]);
  if (T === "base") {
    const bq = (L.rvb || []).map((x, i) => x.pics ? picSlide(x.q, x.pics, 0, `學習地圖#${i + 1}`, { auto: true }) : listenSlide(x.say, x.opts, 0, `學習地圖#${i + 1}`, { cls: "bigc", stem: el("div", { class: "stem" }, mk(x.q)) }));
    return deck([
      { name: "擴寫句子", hint: "看做漢堡的三個步驟，再聽題點選。", slides: [burgerSlide(), ...E.steps.map(stepSlide), M.apply[0] && applySlide(M.apply[0], 0), ...bq.slice(0, 6)].filter(Boolean) },
      { name: "認識書法家", hint: "看漫畫，再聽題點選。", slides: [wangSlide(), ...comics, ...bq.slice(6)] },
      { name: "完成", slides: [finishSlide()] },
    ], { submit: true });
  }
  return deck([
    { name: "擴寫三步驟", hint: "先看方法，再做題目。", slides: [burgerSlide(), ...E.steps.map(stepSlide), noteSlide(), ...by("擴寫方法").map(ck)] },
    { name: "找出加了什麼", hint: "看例子，找出每一步加了什麼。", slides: [...M.apply.map(applySlide), ...by("找出加了什麼").map(ck)] },
    { name: "動手擴寫", hint: "一步一步把短句寫長，上一步寫的會帶到下一步。", slides: M.practice.flatMap(pracSlides), seq: true },
    { name: "認識書法家", hint: "看漫畫，回答問題，再說說王羲之的故事。", slides: [wangSlide(), ...comics, ...by("認識王羲之").map(ck), storySlide()] },
    { name: "完成", slides: [finishSlide()] },
  ], { submit: true });
}
/* 學習地圖的「練習」分頁（標準層）：依 sec 分小節，一頁一題 */
function mapReview(T) {
  const secs = [], bySec = {};
  const put = (x, s) => { const n = x.sec || "練習"; if (!bySec[n]) { bySec[n] = []; secs.push({ name: n, slides: bySec[n] }); } bySec[n].push(s); };
  L.rvs.forEach((x, i) => {
    if (x.type === "choice") { const c = choiceShuf(x.q, x.opts, `${x.k}#${i + 1}：${x.q}`); const s = slide("", kick(x.k), sayRow(c), c); s.reveal = c.reveal; put(x, s); }
    else if (x.type === "ord") { const s = cardOrderSlide(x.cards, `${x.k}：${x.cards.join("→")}`); const k = s.querySelector(".kicker"); if (k) k.textContent = x.k; const ins = s.querySelector(".inst"); if (ins) ins.textContent = "照擴寫的順序按卡片。"; put(x, s); }
    else if (x.type === "own") { const w = writeBox(`${x.k}：${x.pat}`); w.querySelector("textarea").rows = 4; const s = slide("", kick(x.k), el("div", { class: "stem big-line" }, `${x.pat}。照「人時地事 → 形容、動作或句型 → 心情或想法」的順序寫。`), w, refBox(esc(x.ref))); put(x, s); }
  });
  if (T === "proj") return deck(secs);
  return deck([...secs, { name: "完成", slides: [finishSlide()] }], { submit: true });
}
