#!/usr/bin/env python3
"""Build one vocab set (its session JSONs) into lessons/ and register it in data/schedule.json.

Usage (from repo root):
  python3 tools/publish.py --set C --start 2026-12-14 --topic "Education" data/sets/C/c1.json data/sets/C/c2.json ...
Prints the rows to append to the Google Sheet tab "Lịch luyện" as JSON.
"""
import argparse, datetime as dt, json, os, subprocess, sys, re, shutil, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "tools", "tu-vung-writing-band-8", "scripts", "build.py")
BASE_URL = "https://minhduylk010764-create.github.io/ielts-writing-band8/"
KIND = {1: "Nạp có chủ đích", 2: "Củng cố cách dùng", 3: "Sản xuất + cấu trúc", 4: "Tự động hóa + viết bấm giờ"}
MINUTES = {1: 10, 2: 10, 3: 12, 4: 18}
OFFSETS = {4: [0, 1, 3, 7], 3: [0, 2, 6]}
WEEKDAY = ["Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7", "CN"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", required=True)
    ap.add_argument("--start", required=True, help="YYYY-MM-DD of session 1")
    ap.add_argument("--topic", required=True)
    ap.add_argument("--dates", help="comma-separated YYYY-MM-DD per session (overrides offsets)")
    ap.add_argument("--kind", help="label for single-session files")
    ap.add_argument("--minutes", type=int)
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    files = sorted(a.files)
    n = len(files)
    dates = [dt.date.fromisoformat(x) for x in a.dates.split(",")] if a.dates else None
    if not dates and n not in OFFSETS: sys.exit("a set needs 3 or 4 session files (or --dates)")
    tmp = tempfile.mkdtemp()
    r = subprocess.run([sys.executable, BUILD, *files, "--outdir", tmp], capture_output=True, text=True)
    print(r.stdout)
    if r.returncode: print(r.stderr); sys.exit("build failed — fix the JSON first")
    built = sorted(os.listdir(tmp), key=lambda f: int(re.search(r"Buổi (\d+)", f).group(1)))
    start = dt.date.fromisoformat(a.start)
    sched_path = os.path.join(ROOT, "data", "schedule.json")
    sched = json.load(open(sched_path, encoding="utf-8")) if os.path.exists(sched_path) else []
    sched = [e for e in sched if e["set"] != a.set]
    import glob
    for old in glob.glob(os.path.join(ROOT, "lessons", f"*-{a.set}-buoi*.html")): os.remove(old)
    rows = []
    os.makedirs(os.path.join(ROOT, "lessons"), exist_ok=True)
    for i, f in enumerate(built, start=1):
        day = dates[i - 1] if dates else start + dt.timedelta(days=OFFSETS[n][i - 1])
        slug = f"{day.isoformat()}-{a.set}-buoi{i}.html"
        shutil.copy(os.path.join(tmp, f), os.path.join(ROOT, "lessons", slug))
        meta = json.load(open(files[i - 1], encoding="utf-8"))["meta"]
        key = "v8:" + meta["topic_en"] + ":" + meta.get("cycle", "A") + ":" + str(meta["session"])
        kind = a.kind or (KIND[i] if n == 4 else KIND[[1, 3, 4][i - 1]] if n == 3 else "Buổi")
        mins = a.minutes or (MINUTES[i] if n == 4 else MINUTES[[1, 3, 4][i - 1]] if n == 3 else 15)
        e = dict(date=day.isoformat(), set=a.set, topic=a.topic, session=i, total=n, kind=kind, minutes=mins,
                 url="lessons/" + slug, key=key, json=os.path.relpath(os.path.abspath(files[i - 1]), ROOT),
                 items=[it["item"] for it in meta["items"]])
        sched.append(e)
        rows.append([day.strftime("%d/%m/%Y"), WEEKDAY[day.weekday()], day.strftime("%d/%m/%Y") + " 23:30", a.set, a.topic,
                     f"Buổi {i}/{n}", e["kind"], BASE_URL + e["url"], e["minutes"], False, "", "", ""])
    sched.sort(key=lambda e: (e["date"], e["set"], e["session"]))
    json.dump(sched, open(sched_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("SHEET_ROWS=" + json.dumps(rows, ensure_ascii=False))

if __name__ == "__main__":
    main()
