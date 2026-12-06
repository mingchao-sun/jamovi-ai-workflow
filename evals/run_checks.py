"""Deterministic check: do the diagnostics of each method flag the broken assumption on the bad data, and stay quiet on the clean data?
This tests the tools and thresholds, not the agent. Run: python run_checks.py   (writes RESULTS.md)"""
import datetime, json, os, shutil, sys, tempfile

os.environ["JAMOVI_AI_LANG"] = "en"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "server"))
import core  # noqa: E402


def table(res, name):
    for _, e in core.iter_elements(res["results"]):
        if e.get("name") == name and e.get("type") == "Table":
            return core.reshape_wide(e)
    raise KeyError(name)


def cell(res, name, col, row_contains=None, row_col=None):
    t = table(res, name)
    for r in t["rows"]:
        if row_contains is None or row_contains.lower() in str(r.get(row_col or t["columns"][0], "")).lower():
            return float(r[col])
    raise KeyError(f"{name}/{row_contains}")


CASES = [
    # design, diagnostic, good file, bad file, module, analysis, options, extractor, good test, bad test, what it means
    dict(design="RD", diag="Density (manipulation) test p", module="rdfamily", analysis="rddens", opts={"running": "x", "cutoff": 0, "plot": False},
         get=lambda r: cell(r, "test", "p"), good=lambda v: v > 0.05, bad=lambda v: v < 0.01, files=("rd_good.csv", "rd_bad.csv"), rule="p < 0.05 means STOP"),
    dict(design="RD", diag="Covariate jump at cutoff, robust p", module="rdfamily", analysis="rdcov", opts={"covs": ["age"], "running": "x", "cutoff": 0, "plot": False},
         get=lambda r: cell(r, "balance", "Robust p"), good=lambda v: v > 0.05, bad=lambda v: v < 0.01, files=("rd_good.csv", "rd_bad.csv"), rule="p < 0.05 on a pre-treatment covariate means STOP"),
    dict(design="IV", diag="Montiel Olea-Pflueger effective F", module="ivfamily", analysis="ivfirst",
         opts={"outcome": "y", "endog": ["d"], "instruments": ["z"], "controls": ["w"], "vce": "robust"},
         get=lambda r: cell(r, "joint", "Value", "effective F", "Statistic"), good=lambda v: v > 23.1, bad=lambda v: v < 10, files=("iv_good.csv", "iv_bad.csv"), rule="F < 10 means STOP; F below the 10% bias critical value (23.1) is weak"),
    dict(design="DiD", diag="Joint pre-trend test, TWFE p", module="didfamily", analysis="didiag",
         opts={"dep": "y", "id": "id", "time": "year", "treat": "treat", "bacon": True, "pretest": True},
         get=lambda r: cell(r, "pretest", "p", "TWFE", "Estimator"), good=lambda v: v > 0.05, bad=lambda v: v < 0.01, files=("did_good.csv", "did_bad.csv"), rule="p < 0.05 means STOP"),
]


def main():
    proj = tempfile.mkdtemp(prefix="evproj_")
    for f in os.listdir(os.path.join(HERE, "data")):
        shutil.copy(os.path.join(HERE, "data", f), proj)
    rows, ok_all = [], True
    for c in CASES:
        vals = []
        for f in c["files"]:
            x = core.run_analysis(proj, c["module"], c["analysis"], c["opts"], f, "eval")
            if x["status"] != "ok":
                vals.append(("ERROR", x.get("error"))); continue
            res = json.load(open(os.path.join(x["folder"], "results.json"), encoding="utf8"))
            vals.append(("ok", c["get"](res)))
        (s1, g), (s2, b) = vals
        good_ok = s1 == "ok" and c["good"](g); bad_ok = s2 == "ok" and c["bad"](b)
        ok_all &= good_ok and bad_ok
        fmt = lambda v: f"{v:.4g}" if isinstance(v, float) else str(v)[:40]
        rows.append(f"| {c['design']} | {c['diag']} | {fmt(g)} {'ok' if good_ok else 'FAIL'} | {fmt(b)} {'ok' if bad_ok else 'FAIL'} | {c['rule']} |")
    md = ["# Evaluation: do the diagnostics detect broken assumptions?", "", f"Run {datetime.date.today().isoformat()}. Data: `evals/make_data.py` (seeded). This checks the tools and thresholds, not the agent's behaviour (see `tasks.md`).", "",
          "| Design | Diagnostic | Clean data | Bad data | Rule used in the skill |", "|---|---|---|---|---|"] + rows + ["", "Overall: " + ("all checks pass" if ok_all else "SOME CHECKS FAIL"), ""]
    open(os.path.join(HERE, "RESULTS.md"), "w", encoding="utf8", newline="\n").write("\n".join(md))
    print("\n".join(md))
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
