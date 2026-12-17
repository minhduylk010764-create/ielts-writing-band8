#!/usr/bin/env python3
"""Validate session JSON files and build one self-contained HTML per session.

Usage:
  python3 build.py b1.json b2.json b3.json b4.json --outdir out
Pass all sessions of a cycle together so cumulative coverage is checked.
Exit code 1 if any ERROR.
"""
import argparse, json, os, re, sys, html
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "assets", "template.html")
THEMES = {"forest", "ocean", "indigo", "teal", "amber", "terracotta", "slate", "plum"}
TYPES = {"pretest", "model_text", "profiles", "structures", "match", "mcq", "gap", "judge", "rewrite", "write", "reflect"}
RETRIEVAL = {"match", "mcq", "gap", "judge", "rewrite", "model_text"}
PRODUCTIVE = {"gap", "rewrite"}

errors, warns = [], []
def E(f, m): errors.append(f"ERROR [{f}] {m}")
def W(f, m): warns.append(f"WARN  [{f}] {m}")

def js_regex_ok(p):
    try:
        re.compile(p)
        return True
    except re.error:
        return False

def qlist(sec):
    t = sec["type"]
    if t == "match": return sec.get("pairs", [])
    if t == "pretest": return sec.get("prompts", [])
    if t in ("profiles", "structures"): return sec.get("cards", [])
    return sec.get("questions", [])

def check(fname, d):
    m = d.get("meta")
    if not isinstance(m, dict): E(fname, "missing meta"); return None
    for k in ("topic_en", "topic_vi", "session", "total_sessions", "day", "title_en", "title_vi", "items", "intro_vi"):
        if k not in m: E(fname, f"meta.{k} missing")
    if m.get("theme") not in THEMES: W(fname, f"theme '{m.get('theme')}' not in {sorted(THEMES)}; default forest used")
    items = {}
    for it in m.get("items", []) + m.get("review_items", []):
        if not it.get("item") or not it.get("pattern"): E(fname, f"item entry incomplete: {it}"); continue
        if not js_regex_ok(it["pattern"]): E(fname, f"bad regex for {it['item']}: {it['pattern']}")
        items[it["item"]] = it
    core = [it["item"] for it in m.get("items", []) if it.get("item")]
    if not (1 <= len(core) <= 12): W(fname, f"{len(core)} items in this cycle (recommended 8–12)")
    # pattern must match the item itself
    for it in m.get("items", []):
        if "…" not in it["item"] and it.get("pattern") and js_regex_ok(it["pattern"]) and not re.search(it["pattern"], it["item"], re.I):
            W(fname, f"pattern for '{it['item']}' does not match the item text itself")

    secs = d.get("sections", [])
    if not secs: E(fname, "no sections")
    ids = set(); total = 0
    retr = defaultdict(int); prod = defaultdict(int); expo = defaultdict(int)
    for si, s in enumerate(secs):
        sid = s.get("id") or f"#{si}"
        t = s.get("type")
        if t not in TYPES: E(fname, f"{sid}: unknown type {t}"); continue
        if sid in ids: E(fname, f"duplicate section id {sid}")
        ids.add(sid)
        for k in ("title_vi", "minutes"):
            if k not in s: E(fname, f"{sid}: {k} missing")
        if t not in ("reflect",) and not s.get("purpose_vi"): W(fname, f"{sid}: purpose_vi missing")
        total += float(s.get("minutes", 0) or 0)
        qs = qlist(s)
        if t not in ("reflect", "write") and not qs and not (t == "model_text" and s.get("paragraphs")):
            E(fname, f"{sid}: no questions/cards")
        for qi, q in enumerate(qs):
            tag = f"{sid}.{qi+1}"
            it = q.get("item")
            if t != "structures":
                if not it: E(fname, f"{tag}: 'item' missing"); continue
                if it not in items: E(fname, f"{tag}: item '{it}' not in meta.items/review_items")
            if t == "mcq" or (t == "model_text"):
                opts = q.get("options", [])
                if len(opts) < 2: E(fname, f"{tag}: needs ≥2 options")
                a = q.get("answer")
                if not isinstance(a, int) or not (0 <= a < len(opts)): E(fname, f"{tag}: answer index invalid")
                if len(set(o.strip().lower() for o in opts)) != len(opts): E(fname, f"{tag}: duplicate options")
                if not q.get("explain_vi"): W(fname, f"{tag}: explain_vi missing")
            if t == "gap":
                if q.get("text", "").count("___") != 1: E(fname, f"{tag}: text must contain exactly one ___")
                if not q.get("answers"): E(fname, f"{tag}: answers missing")
                if not q.get("explain_vi"): W(fname, f"{tag}: explain_vi missing")
            if t == "judge":
                if not isinstance(q.get("natural"), bool): E(fname, f"{tag}: natural must be true/false")
                if q.get("natural") is False and not q.get("fix"): E(fname, f"{tag}: unnatural sentence needs fix")
            if t == "rewrite":
                if not q.get("models"): E(fname, f"{tag}: models missing")
                for mu in q.get("must_use", []):
                    if not js_regex_ok(mu.get("pattern", "")): E(fname, f"{tag}: bad must_use regex {mu}")
                    else:
                        if q.get("models") and not any(re.search(mu["pattern"], mo, re.I) for mo in q["models"]):
                            E(fname, f"{tag}: must_use '{mu.get('label')}' not satisfied by any model answer")
            if t == "match":
                if not q.get("left") or not q.get("right"): E(fname, f"{tag}: left/right missing")
            if t in RETRIEVAL and it:
                retr[it] += 1
                if t in PRODUCTIVE: prod[it] += 1
            elif it:
                expo[it] += 1
        if t == "model_text":
            for qi, q in enumerate(s.get("questions", [])):
                pass
            txt = " ".join(s.get("paragraphs", [])).replace("[[", "").replace("]]", "")
            for name in core:
                if not re.search(items[name]["pattern"], txt, re.I): W(fname, f"{sid}: model text does not contain '{name}'")
        if t == "match":
            rights = [p.get("right") for p in s.get("pairs", [])]
            if len(set(rights)) != len(rights): E(fname, f"{sid}: duplicate right-hand options")
        if t == "write":
            for k in ("task_en", "word_min", "word_max"):
                if k not in s: E(fname, f"{sid}: {k} missing")
            if s.get("model"):
                s = dict(s, model=s["model"].replace("[[", "").replace("]]", ""))
                used = [n for n in core if re.search(items[n]["pattern"], s["model"], re.I)]
                if len(used) < (s.get("target_min") or 0): W(fname, f"{sid}: model uses only {len(used)} items < target_min")
                wc = len(re.findall(r"[A-Za-z0-9'’-]+", s["model"]))
                if not (s.get("word_min", 0) * 0.9 <= wc <= s.get("word_max", 9999) * 1.15):
                    W(fname, f"{sid}: model is {wc} words (range {s.get('word_min')}–{s.get('word_max')})")
                for it in core:
                    if re.search(items[it]["pattern"], s["model"], re.I): expo[it] += 1
    if not (28 <= total <= 32): W(fname, f"total minutes = {total:g} (target 28–32)")
    sess = m.get("session")
    need = 0 if m.get("mock") else (1 if m.get("review_session") else 3)
    for it in core:
        if retr[it] < need: E(fname, f"'{it}' retrieved only {retr[it]}× in this session (need ≥{need})")
        if sess and sess >= 2 and prod[it] < 1 and not m.get("review_session"): W(fname, f"'{it}' has no productive retrieval (gap/rewrite) in session {sess}")
    return {"core": core, "retr": retr, "prod": prod, "expo": expo, "minutes": total, "session": sess, "types": [s.get("type") for s in secs]}

def build(d, out):
    tpl = open(TEMPLATE, encoding="utf-8").read()
    payload = json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
    m = d["meta"]
    title = f"{m['topic_en']} · Buổi {m['session']} · {m['title_en']}"
    htmlout = tpl.replace("/*__DATA__*/null", payload, 1).replace("__TITLE__", html.escape(title), 1)
    with open(out, "w", encoding="utf-8") as f: f.write(htmlout)

def safe_name(s):
    s = re.sub(r"[^\w .\-]", "", s, flags=re.UNICODE)
    return re.sub(r"\s+", " ", s).strip()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--outdir", default="out")
    ap.add_argument("--check-only", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    reports, datas = [], []
    for fp in a.files:
        try:
            d = json.load(open(fp, encoding="utf-8"))
        except Exception as ex:
            E(fp, f"JSON parse error: {ex}"); continue
        r = check(os.path.basename(fp), d)
        if r: reports.append((fp, r)); datas.append((fp, d))
    # cumulative coverage
    if reports:
        core = reports[0][1]["core"]
        print("\nCOVERAGE (retrieval / productive / exposure) per session:")
        hdr = "item".ljust(26) + "".join(f"S{r['session']}".rjust(12) for _, r in reports) + "   TOTAL"
        print(hdr)
        for it in core:
            row = it[:25].ljust(26); tot = 0
            for _, r in reports:
                row += f"{r['retr'][it]}/{r['prod'][it]}/{r['expo'][it]}".rjust(12)
                tot += r["retr"][it] + r["expo"][it]
            print(row + f"   {tot}")
            if len(reports) >= 3 and tot < 12 and not reports[0][1].get("review"): W("cycle", f"'{it}' total encounters {tot} < 12")
        print("minutes:".ljust(26) + "".join(f"{r['minutes']:g}".rjust(12) for _, r in reports))
    print()
    for w in warns: print(w)
    for e in errors: print(e)
    if errors:
        print(f"\n✗ {len(errors)} error(s). Nothing built." ); sys.exit(1)
    if a.check_only: print("✓ checks passed"); return
    for fp, d in datas:
        m = d["meta"]
        label = m['topic_en'] + (f" {m.get('cycle','A')}" if (m.get("total_cycles") or 1) > 1 else "")
        name = safe_name(f"{label} - Buổi {m['session']} - Ngày {m['day']}") + ".html"
        out = os.path.join(a.outdir, name)
        build(d, out); print("built", out)

if __name__ == "__main__":
    main()
