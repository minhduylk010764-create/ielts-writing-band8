/* Shared Leitner logic: collects every question answered wrongly (or with a hint) in past lessons
   from this browser's localStorage, and schedules it for review: wrong → tomorrow, right → 2, 4, 7, 14 days. */
(function (g) {
  const LKEY = "v8:leitner";
  const INTERVALS = [1, 2, 4, 7, 14];
  function vnToday() {
    const s = new Date().toLocaleString("sv-SE", { timeZone: "Asia/Ho_Chi_Minh" });
    return s.slice(0, 10);
  }
  function addDays(iso, n) { const d = new Date(iso + "T00:00:00"); d.setDate(d.getDate() + n); return d.toISOString().slice(0, 10); }
  function load() { try { return JSON.parse(localStorage.getItem(LKEY) || "{}"); } catch (e) { return {}; } }
  function save(L) { try { localStorage.setItem(LKEY, JSON.stringify(L)); } catch (e) {} }
  const cache = {};
  async function getJSON(path) { if (!cache[path]) cache[path] = fetch(path + "?v=" + Date.now()).then(r => r.json()); return cache[path]; }

  async function collect(schedule) {
    const cards = [];
    for (const e of schedule) {
      if (!e.json) continue;
      let st = null; try { st = JSON.parse(localStorage.getItem(e.key) || "null"); } catch (x) {}
      if (!st || !st.rec) continue;
      const wrong = Object.keys(st.rec).filter(k => { const r = st.rec[k]; return r && r.obj && r.done && (!r.ok || r.hint); });
      if (!wrong.length) continue;
      let data; try { data = await getJSON(e.json); } catch (x) { continue; }
      for (const id of wrong) {
        const [sid, idxs] = id.split(":"); const idx = +idxs;
        const sec = data.sections.find(s => s.id === sid); if (!sec) continue;
        let card = null;
        if (sec.type === "mcq" || sec.type === "model_text") { const q = (sec.questions || [])[idx]; if (q) card = { type: "mcq", q }; }
        else if (sec.type === "gap") { const q = sec.questions[idx]; if (q) card = { type: "gap", q }; }
        else if (sec.type === "judge") { const q = sec.questions[idx]; if (q) card = { type: "judge", q }; }
        else if (sec.type === "match") {
          const p = sec.pairs[idx];
          if (p) { const opts = sec.pairs.map(x => x.right); card = { type: "mcq", q: { item: p.item, q: "**" + p.left + "** → ?", options: opts, answer: opts.indexOf(p.right), explain_vi: "Đáp án: " + p.right } }; }
        }
        if (card) { card.id = e.key + "|" + id; card.set = e.set; card.topic = e.topic; card.session = e.session; card.item = card.q.item; cards.push(card); }
      }
    }
    return cards;
  }
  function due(cards) { const L = load(), t = vnToday(); return cards.filter(c => { const s = L[c.id]; return !s || s.due <= t; }); }
  function grade(card, ok) {
    const L = load(), s = L[card.id] || { box: 0 };
    s.box = ok ? Math.min((s.box || 0) + 1, INTERVALS.length - 1) : 0;
    s.due = addDays(vnToday(), ok ? INTERVALS[s.box] : 1);
    s.seen = (s.seen || 0) + 1; s.item = card.item; L[card.id] = s; save(L); return s;
  }
  function mastered(cards) { const L = load(); return cards.filter(c => L[c.id] && L[c.id].box >= 3).length; }
  g.Leitner = { collect, due, grade, mastered, vnToday, load };
})(window);
