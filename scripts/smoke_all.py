"""Smoke-test every analysis of every module in the catalog with auto-filled variables on a synthetic dataset.
Result classes: ok / analysis_error / missing_dependency / timeout / extraction_error / bad_options / not_run.
Usage: python smoke_all.py --catalog catalog --out smoke_out [--modules a,b] [--timeout 60]"""
import argparse, csv, json, os, random, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import jmvenv

def make_data(path, n=200, seed=1):
    random.seed(seed); rows = []
    for i in range(n):
        x1 = random.gauss(0, 1); x2 = random.gauss(0, 1); g2 = random.choice("ab"); g3 = random.choice("xyz")
        y1 = 1 + 0.5 * x1 + 0.3 * x2 + (0.4 if g2 == "a" else 0) + random.gauss(0, 1)
        y2 = 0.6 * y1 + random.gauss(0, 1); y3 = 0.4 * y1 + 0.3 * y2 + random.gauss(0, 1)
        rows.append(dict(id=i + 1, y1=round(y1, 4), y2=round(y2, 4), y3=round(y3, 4), x1=round(x1, 4), x2=round(x2, 4), g2=g2, g3=g3, cnt=random.randint(0, 9)))
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

NUM = ["y1", "y2", "y3", "x1", "x2"]; FAC = ["g2", "g3"]

def fill(options):
    """Assign columns to the first two single-variable options and the first multi-variable option, never reusing a column."""
    o = {}; used = set(); nv = 0; seen_vars = False
    def pick(pool, k):
        c = [x for x in pool if x not in used][:k]; used.update(c); return c
    for opt in options:
        t = opt["type"]; perm = opt.get("permitted") or []
        if t == "Variable" and nv < 2 and "default" not in opt:
            if "numeric" in perm: c = pick(NUM, 1)
            elif "factor" in perm: c = pick(FAC, 1)
            elif "id" in perm: c = ["id"]
            else: c = []
            if c: o[opt["name"]] = c[0]
            nv += 1
        elif t == "Variables" and not seen_vars:
            seen_vars = True
            c = pick(NUM, 3) if ("numeric" in perm or not perm) else pick(FAC, 2) if "factor" in perm else []
            if c: o[opt["name"]] = c
    return o

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--catalog", default="catalog"); ap.add_argument("--out", default="smoke_out"); ap.add_argument("--modules", default="")
    ap.add_argument("--timeout", type=int, default=60); a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True); data = os.path.abspath(os.path.join(a.out, "sample.csv")); make_data(data)
    only = set(filter(None, a.modules.split(",")))
    here = os.path.dirname(os.path.abspath(__file__)); allrows = []
    for m in json.load(open(os.path.join(a.catalog, "index.json"), encoding="utf8")):
        if only and m["module"] not in only: continue
        cat = json.load(open(os.path.join(a.catalog, m["module"] + ".json"), encoding="utf8"))
        plan = [{"module": cat["module"], "analysis": an["name"], "options": fill(an["options"])} for an in cat["analyses"]]
        if not plan: continue
        pf = os.path.join(a.out, f"_plan_{cat['module']}.json"); json.dump(plan, open(pf, "w"))
        try:
            p = jmvenv.run_rscript([os.path.join(here, "smoke_module.R"), pf, data, os.path.abspath(a.out), str(a.timeout)], timeout=a.timeout * len(plan) + 120, module=cat['module'])
            sf = os.path.join(a.out, f"_summary_{cat['module']}.json")
            rows = json.load(open(sf, encoding="utf8")) if os.path.exists(sf) else [dict(module=cat["module"], analysis=x["analysis"], status="not_run", error=(p.stderr or "")[-300:]) for x in plan]
        except subprocess.TimeoutExpired:
            rows = [dict(module=cat["module"], analysis=x["analysis"], status="not_run", error="module run timed out") for x in plan]
        ok = sum(1 for r in rows if r["status"] == "ok"); print(f'{cat["module"]:14s} {ok:3d}/{len(rows):3d} ok', flush=True); allrows += rows
    json.dump(allrows, open(os.path.join(a.out, "support_matrix.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("TOTAL ok:", sum(1 for r in allrows if r["status"] == "ok"), "of", len(allrows))
main()
