"""Keep every folder of the project filled with the matching material after each run:
figures, replication scripts, data copies and profile, references, versions."""
import datetime, json, os, re, shutil

import yaml

import core
import teach

NL = chr(10)


def _w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf8", newline=NL) as f:
        f.write(text)
    return path


def _rel(project_dir, p):
    return os.path.relpath(p, project_dir).replace(os.sep, "/")


def _slug(s):
    return re.sub(r"[^A-Za-z0-9]+", "_", str(s)).strip("_")[:40] or "plot"


# ---------- figures ----------
def copy_figures(project_dir, rid, folder, res):
    fdir = os.path.join(project_dir, "05_analysis_output", "figures"); os.makedirs(fdir, exist_ok=True)
    out = []
    for prefix, e in core.iter_elements(res.get("results") if isinstance(res.get("results"), list) else []):
        if e.get("type") == "Image" and e.get("file"):
            src = os.path.join(folder, e["file"])
            if os.path.isfile(src):
                dst = os.path.join(fdir, f"run_{rid:03d}_{res['analysis']}_{_slug(prefix + (e.get('name') or ''))}.png")
                shutil.copyfile(src, dst); out.append(dst)
    return out


# ---------- scripts ----------
def write_script(project_dir, rid, res, options, data_path):
    rel_data = _rel(project_dir, data_path)
    code = teach.r_code(res["module"], res.get("r_function") or res["analysis"], options, data_path)
    code = code.replace(os.path.basename(data_path), rel_data)   # paths relative to the project folder
    head = f"# Run {rid}: {res['module']}::{res['analysis']}{NL}# Run this with the working directory set to the project folder.{NL}# {res['module']} {res.get('module_version')}, R {res.get('r_version')}{NL}"
    p = _w(os.path.join(project_dir, "04_r_scripts", f"run_{rid:03d}_{res['module']}_{res['analysis']}.R"), head + code + NL)
    # one script that repeats everything
    d = os.path.join(project_dir, "04_r_scripts")
    parts = []
    for f in sorted(x for x in os.listdir(d) if re.match(r"run_\d+_.*[.]R$", x)):
        parts.append(f"# ---- {f} ----{NL}" + open(os.path.join(d, f), encoding="utf8").read())
    _w(os.path.join(d, "run_all.R"), f"# Repeats every analysis of this project, in order. Set the working directory to the project folder first.{NL}{NL}" + (NL + NL).join(parts))
    return p


# ---------- data ----------
def sync_data(project_dir, data_path):
    """Originals go to 02_data_raw, the analysed copy to 03_data_clean. No cleaning is applied by the tool; the notes say so."""
    raw = os.path.join(project_dir, "02_data_raw"); clean = os.path.join(project_dir, "03_data_clean")
    name = os.path.basename(data_path); made = []
    if not core.inside(data_path, [raw]):
        dst = os.path.join(raw, name)
        if not os.path.exists(dst):
            shutil.copyfile(data_path, dst); made.append(dst)
    if not core.inside(data_path, [clean]):
        dst = os.path.join(clean, name)
        if not os.path.exists(dst):
            shutil.copyfile(data_path, dst); made.append(dst)
    return made


def write_profile(project_dir, data_path, summary):
    """summary is the dict read_dataset returns."""
    L = [f"# Data profile: {os.path.basename(data_path)}", "", f"Written {datetime.date.today().isoformat()}. Rows: {summary.get('rows')}, columns: {summary.get('cols')}.",
         "No cleaning was applied by the tool: the analysed data are the original file. Record any recoding you do yourself here.", "",
         "| Column | Type | Missing | Unique | Min | Max | Mean | SD / levels |", "|---|---|---|---|---|---|---|---|"]
    for c in summary.get("columns", []):
        lv = ", ".join(map(str, c.get("levels", [])[:6])) if c.get("levels") else core.fmt(c.get("sd"))
        L.append(f"| {c['name']} | {c['type']} | {c['missing']} | {c['unique']} | {core.fmt(c.get('min'))} | {core.fmt(c.get('max'))} | {core.fmt(c.get('mean'))} | {lv} |")
    miss = [c["name"] for c in summary.get("columns", []) if c.get("missing")]
    L += ["", "Columns with missing values: " + (", ".join(miss) if miss else "none") + "."]
    base = os.path.splitext(os.path.basename(data_path))[0]
    _w(os.path.join(project_dir, "03_data_clean", f"{base}_profile.md"), NL.join(L) + NL)
    _w(os.path.join(project_dir, "03_data_clean", f"{base}_profile.json"), json.dumps(summary, ensure_ascii=False, indent=1))


# ---------- references ----------
def _module_refs(module):
    import gen_catalog
    for d in gen_catalog.module_dirs():
        f = os.path.join(d, "jamovi-full.yaml")
        if os.path.isfile(f):
            try:
                y = yaml.safe_load(open(f, encoding="utf8"))
            except Exception:  # noqa: BLE001
                continue
            if y.get("name") == module:
                rf = os.path.join(d, "refs.yaml")
                return (yaml.safe_load(open(rf, encoding="utf8")) or {}).get("refs", {}) if os.path.isfile(rf) else {}
    return {}


def _fmt_ref(r):
    return f"{r.get('author', '')} ({r.get('year', 'n.d.')}). {r.get('title', '')}. {r.get('publisher', '')}".replace("  ", " ").strip()


def write_references(project_dir, runs):
    """runs: list of results dicts. Collects the citations the modules attach to their results, plus jamovi, R and the modules themselves."""
    used = {}   # module -> set(keys)
    for res in runs:
        used.setdefault(res["module"], set()).update(res.get("refs") or [])
    cache = {m: _module_refs(m) for m in used}
    lines = ["# References", "", "Generated from the citations that the jamovi modules attach to their results. Cite the software and methods you actually used.", ""]
    lines += ["## Software", "", "- The jamovi project. jamovi [Computer software]. https://www.jamovi.org",
              "- " + (_fmt_ref(cache.get("jmv", {}).get("R", {})) if cache.get("jmv", {}).get("R") else "R Core Team. R: A language and environment for statistical computing. https://www.r-project.org/")]
    for m in sorted(used):
        ver = next((r.get("module_version") for r in runs if r["module"] == m), "")
        lines.append(f"- Module {m} {ver}")
    lines += ["", "## Methods and packages used by the analyses", ""]
    seen = set()
    for m in sorted(used):
        for k in sorted(used[m]):
            r = cache[m].get(k)
            if r and (m, k) not in seen and not (m == "jmv" and k == "R"):
                lines.append(f"- {_fmt_ref(r)}" + (f" {r['url']}" if r.get("url") and r["url"] not in _fmt_ref(r) else "")); seen.add((m, k))
    if not seen:
        lines.append("(The analyses used here attach no extra citations. Cite the original papers of the methods you used; see the module help in jamovi.)")
    lines += ["", "Add the literature you cite in the text below this line.", ""]
    p = os.path.join(project_dir, "07_references", "references.md")
    # keep what the user wrote below the marker
    keep = ""
    if os.path.isfile(p):
        old = open(p, encoding="utf8").read()
        if "Add the literature you cite" in old:
            keep = old.split("Add the literature you cite in the text below this line.", 1)[1].lstrip(NL)
    return _w(p, NL.join(lines) + keep)


# ---------- admin ----------
def write_admin(project_dir, runs):
    import jmvenv
    try:
        jam = os.path.basename(jmvenv.find_jamovi())
    except Exception:  # noqa: BLE001
        jam = "unknown"
    mods = {}
    for r in runs:
        mods[r["module"]] = r.get("module_version")
    rv = sorted({str(r.get("r_version")) for r in runs})
    L = ["# Module versions", "", f"Updated {datetime.datetime.now().isoformat(timespec='seconds')}.", "", f"- jamovi install: {jam}", f"- R: {', '.join(rv)}", "- Modules used in this project:"]
    L += [f"  - {m} {v}" for m, v in sorted(mods.items())]
    L += ["", "To reproduce exactly, install the same jamovi build and module versions. Results can differ between versions.", ""]
    _w(os.path.join(project_dir, "08_project_admin", "module_versions.md"), NL.join(L))
    idx = ["# Project file index", "", "| Folder | What is in it |", "|---|---|"]
    for d in sorted(os.listdir(project_dir)):
        full = os.path.join(project_dir, d)
        if os.path.isdir(full) and re.match(r"0\d_", d):
            n = sum(len(fs) for _, _, fs in os.walk(full))
            idx.append(f"| {d} | {n} files |")
    _w(os.path.join(project_dir, "08_project_admin", "file_index.md"), NL.join(idx) + NL)


# ---------- plan ----------
def write_plan(project_dir, title, methods, runs_info):
    L = [f"# Analysis plan and record: {title}", "", f"Written {datetime.date.today().isoformat()} when the report was built. In quick mode there is no pre-registration step; this file records what was done and why.", ""]
    if methods:
        L += ["## Method", "", methods, ""]
    L += ["## Analyses in order", "", "| Run | Analysis | Purpose |", "|---|---|---|"]
    L += [f"| {i['id']} | {i['module']}::{i['analysis']} | {i['purpose'] or ''} |" for i in runs_info]
    L.append("")
    return _w(os.path.join(project_dir, "01_research_design", "analysis_plan.md"), NL.join(L))


# ---------- all runs ----------
def all_results(project_dir):
    d = core.runs_dir(project_dir); out = []
    for x in sorted(os.listdir(d)):
        f = os.path.join(d, x, "results.json")
        if x.startswith("run_") and os.path.isfile(f):
            r = json.load(open(f, encoding="utf8"))
            if r.get("status") == "ok":
                out.append(r)
    return out


def sync_after_run(project_dir, rid, folder, res, options, data_path):
    made = {}
    made["figures"] = copy_figures(project_dir, rid, folder, res)
    made["script"] = write_script(project_dir, rid, res, options, data_path)
    made["data"] = sync_data(project_dir, data_path)
    runs = all_results(project_dir)
    made["references"] = write_references(project_dir, runs)
    write_admin(project_dir, runs)
    return made
