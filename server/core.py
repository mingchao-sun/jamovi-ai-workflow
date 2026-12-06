"""Core logic of the jamovi MCP server (no MCP dependency, so it can be tested directly)."""
import csv, datetime, json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
sys.path.insert(0, SCRIPTS)
import jmvenv, gen_catalog  # noqa: E402

CACHE = os.path.join(os.environ.get("APPDATA", tempfile.gettempdir()), "jamovi-ai-workflow")
CATALOG_DIR = os.path.join(CACHE, "catalog")
RUN_TIMEOUT_DEFAULT = 600


class ToolError(Exception):
    """Message is returned to the agent as is; keep it clear and actionable."""


# ---------- catalog ----------
def catalog_index(refresh=False):
    f = os.path.join(CATALOG_DIR, "index.json")
    if refresh or not os.path.isfile(f):
        gen_catalog.build(CATALOG_DIR)
    return json.load(open(f, encoding="utf8"))


def load_module(module):
    index = catalog_index()
    if module not in {m["module"] for m in index}:
        raise ToolError(f"Unknown module '{module}'. Installed modules: {', '.join(m['module'] for m in index)}. Call list_modules.")
    return json.load(open(os.path.join(CATALOG_DIR, module + ".json"), encoding="utf8"))


def find_analysis(module, analysis):
    mod = load_module(module)
    for a in mod["analyses"]:
        if a["name"] == analysis:
            return mod, a
    names = [a["name"] for a in mod["analyses"]]
    close = [n for n in names if analysis.lower() in n.lower() or n.lower() in analysis.lower()]
    raise ToolError(f"Module '{module}' has no analysis '{analysis}'. " + (f"Similar: {', '.join(close)}. " if close else "") + f"All: {', '.join(names)}.")


def list_modules():
    return catalog_index()


def list_analyses(module=None, query=None):
    out = []
    mods = [load_module(module)] if module else [load_module(m["module"]) for m in catalog_index()]
    q = (query or "").lower()
    for mod in mods:
        for a in mod["analyses"]:
            text = " ".join(str(x) for x in (mod["module"], mod.get("title"), a["name"], a.get("title"), a.get("menuGroup"), a.get("menuSubgroup"), a.get("menuTitle")) if x).lower()
            if all(w in text for w in q.split()):
                out.append({"module": mod["module"], "analysis": a["name"], "title": a.get("title"), "menu": " > ".join(x for x in (a.get("menuGroup"), a.get("menuSubgroup"), a.get("menuTitle")) if x)})
    return out


def describe_analysis(module, analysis):
    mod, a = find_analysis(module, analysis)
    opts = []
    for o in a["options"]:
        d = {k: o[k] for k in ("name", "type", "title", "default", "min", "max", "choices", "permitted", "description") if k in o}
        if o["type"] in ("Variable", "Variables"):
            d["role"] = "column name" if o["type"] == "Variable" else "list of column names"
        if o["type"] in ("Terms", "Array", "Pairs", "Output", "Level", "File", "NMXList"):
            d["note"] = "structured option; passed through unvalidated, see the module's documentation"
        opts.append(d)
    return {"module": module, "module_version": mod["version"], "analysis": analysis, "title": a.get("title"), "options": opts,
            "usage": "Pass only the options you need to run_analysis. Options not given take their default. Variable options take column names from read_dataset."}


# ---------- environment ----------
def env_check():
    res = {"python": sys.version.split()[0]}
    try:
        exe, _ = jmvenv.r_env()
        res["jamovi"] = jmvenv.find_jamovi(); res["rscript"] = exe
        p = jmvenv.run_rscript(["-e", "cat(as.character(getRversion()), as.character(packageVersion('jmv')))"])
        res["r_version"], res["jmv_version"] = (p.stdout.split() + ["?", "?"])[:2]
        res["jmvReadWrite"] = jmvenv.run_rscript(["-e", "cat(requireNamespace('jmvReadWrite', quietly=TRUE))"]).stdout.strip() == "TRUE"
    except Exception as e:  # noqa: BLE001
        res["error"] = str(e)
    res["modules"] = len(catalog_index()); res["analyses"] = sum(m["analyses"] for m in catalog_index())
    return res


# ---------- paths ----------
def allowed_roots(project_dir):
    roots = [os.path.realpath(project_dir)]
    for r in os.environ.get("JAMOVI_AI_ALLOW_DIRS", "").split(os.pathsep):
        if r.strip():
            roots.append(os.path.realpath(r))
    return roots


def inside(path, roots):
    p = os.path.realpath(path)
    return any(os.path.commonpath([p, r]) == r for r in roots if os.path.splitdrive(p)[0].lower() == os.path.splitdrive(r)[0].lower())


def resolve_project(project_dir):
    if not project_dir or not os.path.isdir(project_dir):
        raise ToolError(f"project_dir '{project_dir}' is not an existing directory. Give the absolute project folder; all inputs and outputs stay inside it.")
    return os.path.realpath(project_dir)


def resolve_data(project_dir, data_path):
    p = data_path if os.path.isabs(data_path) else os.path.join(project_dir, data_path)
    if not os.path.isfile(p):
        raise ToolError(f"Data file not found: {p}")
    if not inside(p, allowed_roots(project_dir)):
        raise ToolError(f"Data file {p} is outside the project folder {project_dir}. Copy it into the project (for example 03_data_clean/) and use that path.")
    if not re.search(r"[.](csv|omv)$", p, re.I):
        raise ToolError("Only .csv and .omv data files are supported.")
    return os.path.realpath(p)


def init_project(project_dir, title="Untitled project"):
    import scaffold
    parent = os.path.dirname(os.path.abspath(project_dir))
    if not os.path.isdir(parent):
        raise ToolError(f"Parent folder {parent} does not exist. Give a project folder inside an existing folder.")
    mods = [{"module": m["module"], "version": m["version"]} for m in catalog_index()]
    return scaffold.scaffold(project_dir, title, mods)


# ---------- data ----------
def read_dataset(project_dir, data_path, head_rows=5):
    project_dir = resolve_project(project_dir); p = resolve_data(project_dir, data_path)
    out = os.path.join(tempfile.mkdtemp(prefix="jmvds_"), "s.json")
    proc = jmvenv.run_rscript([os.path.join(SCRIPTS, "data_summary.R"), p, out, str(int(head_rows))], timeout=120)
    if proc.returncode != 0 or not os.path.isfile(out):
        raise ToolError("Could not read the data file: " + (proc.stderr or proc.stdout)[-500:])
    d = json.load(open(out, encoding="utf8")); d["file"] = p
    try:
        import projectfiles
        projectfiles.write_profile(project_dir, p, d); projectfiles.sync_data(project_dir, p)
        d["profile_saved_in"] = "03_data_clean"
    except Exception:  # noqa: BLE001
        pass
    d["note"] = "Types are as jamovi would see them: text columns become factors (nominal), numbers stay numeric. Recode in the file if a numeric column is really categorical."
    return d


def csv_header(p):
    if not p.lower().endswith(".csv"):
        return None
    with open(p, newline="", encoding="utf-8-sig") as f:
        return next(csv.reader(f), [])


# ---------- validation ----------
def validate_options(an, options, columns):
    spec = {o["name"]: o for o in an["options"]}
    errs = []
    for k, v in options.items():
        if k not in spec:
            close = [n for n in spec if k.lower() in n.lower() or n.lower() in k.lower()][:5]
            errs.append(f"Unknown option '{k}'." + (f" Similar: {', '.join(close)}." if close else ""))
            continue
        o = spec[k]; t = o["type"]
        if t == "Bool" and not isinstance(v, bool):
            errs.append(f"Option '{k}' must be true or false.")
        elif t in ("Integer", "Number"):
            if isinstance(v, bool) or not isinstance(v, (int, float)):
                errs.append(f"Option '{k}' must be a number.")
            else:
                if "min" in o and v < o["min"]: errs.append(f"Option '{k}' = {v} is below the minimum {o['min']}.")
                if "max" in o and v > o["max"]: errs.append(f"Option '{k}' = {v} is above the maximum {o['max']}.")
                if t == "Integer" and float(v) != int(v): errs.append(f"Option '{k}' must be an integer.")
        elif t == "List" and "choices" in o and v not in o["choices"]:
            errs.append(f"Option '{k}' = '{v}' is not allowed. Choices: {', '.join(map(str, o['choices']))}.")
        elif t == "String" and not isinstance(v, str):
            errs.append(f"Option '{k}' must be a string.")
        elif t in ("Variable", "Variables"):
            vals = [v] if t == "Variable" else v
            if t == "Variable" and not isinstance(v, str):
                errs.append(f"Option '{k}' takes one column name."); continue
            if t == "Variables" and not (isinstance(v, list) and all(isinstance(x, str) for x in v)):
                errs.append(f"Option '{k}' takes a list of column names."); continue
            if columns is not None:
                for x in vals:
                    if x not in columns:
                        errs.append(f"Option '{k}': column '{x}' is not in the data. Columns: {', '.join(columns)}.")
    return errs


# ---------- runs ----------
def runs_dir(project_dir):
    d = os.path.join(project_dir, "05_analysis_output", "runs"); os.makedirs(d, exist_ok=True); return d


def next_run_id(project_dir):
    d = runs_dir(project_dir); n = 0
    for x in os.listdir(d):
        m = re.match(r"run_(\d+)_", x)
        if m: n = max(n, int(m.group(1)))
    return n + 1


def log_run(project_dir, entry):
    f = os.path.join(project_dir, "05_analysis_output", "logs", "run_log.md"); os.makedirs(os.path.dirname(f), exist_ok=True)
    new = not os.path.isfile(f)
    with open(f, "a", encoding="utf8") as fh:
        if new:
            fh.write("# Run log\n\nEvery analysis run is recorded here, including failed ones and ones not used in the report.\n\n")
        fh.write(f"## run_{entry['id']:03d}: {entry['module']}.{entry['analysis']} ({entry['status']})\n\n")
        fh.write(f"- time: {entry['time']}\n- module version: {entry.get('module_version')}; R {entry.get('r_version')}\n- data: {entry['data']}\n- elapsed: {entry.get('elapsed')} s\n")
        if entry.get("purpose"): fh.write(f"- purpose: {entry['purpose']}\n")
        fh.write(f"- options: `{json.dumps(entry['options'], ensure_ascii=False)}`\n- folder: {entry['folder']}\n")
        if entry.get("error"): fh.write(f"- error ({entry.get('error_class')}): {entry['error']}\n")
        if entry.get("warnings"): fh.write(f"- warnings: {len(entry['warnings'])}\n")
        fh.write("\n")


def run_analysis(project_dir, module, analysis, options, data_path, purpose=None, timeout=None, language=""):
    import i18n
    code, lang = i18n.resolve(language)
    project_dir = resolve_project(project_dir)
    mod, an = find_analysis(module, analysis)
    data = resolve_data(project_dir, data_path)
    options = options or {}
    errs = validate_options(an, options, csv_header(data))
    if errs:
        raise ToolError("Options not accepted:\n- " + "\n- ".join(errs) + f"\nCall describe_analysis('{module}', '{analysis}') for the valid options.")
    rid = next_run_id(project_dir)
    folder = os.path.join(runs_dir(project_dir), f"run_{rid:03d}_{module}_{analysis}"); os.makedirs(folder)
    optfile = os.path.join(folder, "options.json"); json.dump(options, open(optfile, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    json.dump({"purpose": purpose, "module": module, "analysis": analysis}, open(os.path.join(folder, "meta.json"), "w", encoding="utf8"), ensure_ascii=False)
    tmo = int(timeout or RUN_TIMEOUT_DEFAULT)
    try:
        proc = jmvenv.run_rscript([os.path.join(SCRIPTS, "jmv_run.R"), "--module", module, "--analysis", analysis, "--options", optfile, "--data", data,
                                   "--out", folder, "--timeout", str(tmo)], timeout=tmo + 60, module=module, lang=code)
        stderr = proc.stderr
    except subprocess.TimeoutExpired:
        stderr = "process timed out"
    rf = os.path.join(folder, "results.json")
    if os.path.isfile(rf):
        res = json.load(open(rf, encoding="utf8"))
    else:
        res = {"status": "error", "error_class": "runner_error", "error": (stderr or "runner produced no results")[-600:]}
    entry = {"id": rid, "time": datetime.datetime.now().isoformat(timespec="seconds"), "module": module, "analysis": analysis, "status": res["status"],
             "module_version": res.get("module_version"), "r_version": res.get("r_version"), "data": data, "elapsed": res.get("elapsed_sec"), "purpose": purpose,
             "options": options, "folder": folder, "error": res.get("error"), "error_class": res.get("error_class"), "warnings": res.get("warnings")}
    log_run(project_dir, entry)
    out = {"run_id": rid, "status": res["status"], "folder": folder, "language": code}
    if res["status"] == "ok":
        out["result"] = render_markdown(res, folder)
        out["warnings"] = res.get("warnings", [])
        out["module_version"] = res.get("module_version")
        import teach
        st = teach.steps(mod, an, options, data, lang, code)
        rc = teach.r_code(module, res.get("r_function") or analysis, options, data)
        NLN = chr(10)
        md = (f"# {i18n.t('run', lang)} {rid}: {module}::{analysis}" + NLN * 2 + (f"{i18n.t('purpose', lang)}: {purpose}" + NLN * 2 if purpose else "") + out["result"]
              + NLN * 2 + f"## {i18n.t('how_title', lang)}" + NLN * 2 + NLN.join(f"{k}. {x}" for k, x in enumerate(st, 1))
              + NLN * 2 + f"## {i18n.t('r_title', lang)}" + NLN * 2 + chr(96) * 3 + "r" + NLN + rc + NLN + chr(96) * 3 + NLN
              + NLN + f"{i18n.t('versions', lang)}: {module} {res.get('module_version')}, R {res.get('r_version')}." + NLN)
        files, rp = save_outputs(project_dir, rid, folder, res, md)
        out["steps_in_jamovi"] = st
        out["r_code"] = rc
        out["saved_tables"] = files
        try:
            import projectfiles
            pf = projectfiles.sync_after_run(project_dir, rid, folder, res, options, data)
            out["project_files"] = {"figures": pf["figures"], "script": pf["script"], "references": pf["references"], "data_copies": pf["data"]}
        except Exception as e:  # noqa: BLE001  never fail a finished run because of bookkeeping
            out["project_files_error"] = f"{type(e).__name__}: {e}"
        out["report_file"] = rp
        out["plots"] = [os.path.join(folder, e["file"]) for _, e in iter_elements(res.get("results") if isinstance(res.get("results"), list) else []) if e.get("type") == "Image" and e.get("file")]
        out["tell_the_user"] = i18n.t("tell", "en")
    else:
        out["error_class"] = res.get("error_class"); out["error"] = res.get("error")
    return out


# ---------- results ----------
def fmt(v):
    if v is None: return ""
    if isinstance(v, bool): return str(v)
    if isinstance(v, float):
        if v != v: return ""
        a = abs(v)
        return f"{v:.3e}" if (a != 0 and (a < 1e-4 or a >= 1e7)) else f"{v:.4f}".rstrip("0").rstrip(".") if a < 1000 else f"{v:.2f}"
    return str(v)


_WIDE = re.compile(r"^(.+)\[(.+)\]$")


def _retitle(t, mapping):
    """Rename columns (name -> new label); labels that would collide keep their original name."""
    cols = t.get("columns") or []
    new = [mapping.get(c) or c for c in cols]
    if len(set(new)) != len(new):
        new = [m if new.count(m) == 1 else c for c, m in zip(cols, new)]
    ren = dict(zip(cols, new))
    return dict(t, columns=new, rows=[{ren.get(k, k): v for k, v in r.items()} for r in t.get("rows") or []])


def reshape_wide(t):
    """jmv tables can come as one row with columns like 'vote[mean]' (descriptives) or 'stat[stud]', 'p[welc]' (t-tests).
    Turn them into ordinary tables (one row per variable, or per test/group) and use the column titles the module itself gives,
    which are already in the user's language."""
    import i18n
    ct = {k: v for k, v in (t.get("col_titles") or {}).items() if v}
    cols, rows = t.get("columns") or [], t.get("rows") or []
    parsed = [_WIDE.match(c) for c in cols]
    matched = [m for m in parsed if m]
    if len(matched) < 3 or not rows:
        return _retitle(t, ct)
    tags = list(dict.fromkeys(m.group(2) for m in matched))
    fields = list(dict.fromkeys(m.group(1) for m in matched))
    if len(rows) == 1 and "stat" in fields and all(isinstance(rows[0].get(f"stat[{k}]"), str) for k in tags) and all(parsed):
        row = rows[0]; labels = {k: rows[0][f"stat[{k}]"] for k in tags}
        vname = {"en": "Variable", "zh": "变量", "ja": "変数"}[i18n.resolve()[1]]
        vars_ = [v for v in fields if v != "stat"]
        return dict(t, columns=[vname] + [labels[k] for k in tags],
                    rows=[dict([(vname, v)] + [(labels[k], row.get(f"{v}[{k}]")) for k in tags]) for v in vars_])
    plain = [c for c, m in zip(cols, parsed) if not m]
    new_rows = []
    for row in rows:
        for k in tags:
            vals = {f: row.get(f"{f}[{k}]") for f in fields}
            if all(v is None for v in vals.values()): continue
            new_rows.append(dict([(c, row.get(c)) for c in plain] + list(vals.items())))
    ftitle = {f: next((ct[c] for c, m in zip(cols, parsed) if m and m.group(1) == f and c in ct), None) for f in fields}
    L_ = i18n.resolve()[1]
    ren = {"var": i18n.t("fb_var", L_), "dep": i18n.t("fb_dep", L_), "name": i18n.t("fb_test", L_), "stat": "Statistic", "num": "n", "med": "Median", "sd": "SD", "se": "SE", "esType": "Effect size type", "es": "Effect size"}
    mapping = {c: ct.get(c) for c in plain}
    mapping.update({f: ftitle[f] for f in fields})
    out = _retitle(dict(t, columns=plain + fields, rows=new_rows), mapping)
    # fields with no title from the module: readable English fallback
    return _retitle(out, {c: ren[c] for c in out["columns"] if c in ren and not (mapping.get(c))})


def md_table(t, max_rows=60):
    t = reshape_wide(t)
    cols = t.get("columns") or []
    t = dict(t, rows=[r for r in t.get("rows") or [] if any(fmt(r.get(c)) != "" for c in cols)])   # jmv leaves placeholder rows with no values
    if not t.get("rows"): return None
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in t["rows"][:max_rows]:
        lines.append("| " + " | ".join(fmt(r.get(c)).replace("|", "/") for c in cols) + " |")
    if len(t["rows"]) > max_rows: lines.append(f"... {len(t['rows']) - max_rows} more rows (full table in results.json)")
    return "\n".join(lines)


def strip_html(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


def iter_elements(items, prefix=""):
    for e in items or []:
        yield prefix, e
        if e.get("items"):
            yield from iter_elements(e["items"], prefix + (e.get("name") or "") + ".")


def render_markdown(res, folder, only=None):
    parts = []
    for prefix, e in iter_elements(res.get("results") if isinstance(res.get("results"), list) else []):
        path = prefix + (e.get("name") or "")
        if only and path != only: continue
        if not e.get("visible", True): continue
        t = e.get("type")
        if t == "Table":
            m = md_table(e)
            if m:
                parts.append(f"### {e.get('title') or path}  [{path}]\n{m}")
                for n in e.get("notes", []) or []:
                    parts.append(f"_{__import__('i18n').t('note', __import__('i18n').resolve()[1])}: {strip_html(n)}_")
        elif t in ("Html", "Preformatted", "Notice"):
            txt = strip_html(e.get("content")) if t == "Html" else (e.get("content") or "")
            if txt: parts.append(f"{('**' + e['title'] + '**: ') if e.get('title') else ''}{txt[:2000]}")
        elif t == "Image" and e.get("file"):
            parts.append(f"Plot [{path}]: {os.path.join(folder, e['file'])}")
    return "\n\n".join(parts) if parts else "(no visible results)"


def find_run(project_dir, run_id):
    project_dir = resolve_project(project_dir); d = runs_dir(project_dir)
    for x in sorted(os.listdir(d)):
        if x.startswith(f"run_{int(run_id):03d}_"):
            return os.path.join(d, x)
    raise ToolError(f"No run {run_id} in {d}.")


def get_result(project_dir, run_id, element=None):
    folder = find_run(project_dir, run_id)
    res = json.load(open(os.path.join(folder, "results.json"), encoding="utf8"))
    if res["status"] != "ok":
        return {"run_id": run_id, "status": "error", "error": res.get("error"), "error_class": res.get("error_class")}
    return {"run_id": run_id, "status": "ok", "folder": folder, "result": render_markdown(res, folder, element)}


def tex_escape(s):
    return "".join({"&": r"\&", "%": r"\%", "_": r"\_", "#": r"\#", "$": r"\$"}.get(c, c) for c in str(s))


def table_text(e, fmt_="markdown"):
    e = reshape_wide(e); cols = e["columns"]
    rows = [r for r in e.get("rows") or [] if any(fmt(r.get(c)) != "" for c in cols)]
    if fmt_ == "markdown": return md_table(e, 10**6)
    if fmt_ == "csv":
        import io; b = io.StringIO(); w = csv.writer(b); w.writerow(cols); [w.writerow([fmt(r.get(c)) for c in cols]) for r in rows]; return b.getvalue()
    if fmt_ == "latex":
        BS = chr(92)
        L = [BS + "begin{tabular}{" + "l" + "r" * (len(cols) - 1) + "}", BS + "toprule", " & ".join(tex_escape(c) for c in cols) + " " + BS * 2, BS + "midrule"]
        L += [" & ".join(tex_escape(fmt(r.get(c))) for c in cols) + " " + BS * 2 for r in rows] + [BS + "bottomrule", BS + "end{tabular}"]
        return chr(10).join(L)
    raise ToolError("format must be markdown, latex or csv")


def safe_name(path):
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", path).strip("_")


def save_outputs(project_dir, rid, folder, res, extra_md):
    """Write every table as .tex and .csv under 05_analysis_output/tables, and a report.md in the run folder."""
    tdir = os.path.join(project_dir, "05_analysis_output", "tables"); os.makedirs(tdir, exist_ok=True)
    files = []
    for prefix, e in iter_elements(res.get("results") if isinstance(res.get("results"), list) else []):
        if e.get("type") != "Table" or not e.get("visible", True) or not md_table(e): continue
        base = f"run_{rid:03d}_{safe_name(prefix + (e.get('name') or 'table'))}"
        for ext, f in (("tex", "latex"), ("csv", "csv")):
            fp = os.path.join(tdir, f"{base}.{ext}")
            with open(fp, "w", encoding="utf8", newline=chr(10)) as fh: fh.write(table_text(e, f))
            files.append(fp)
    rp = os.path.join(folder, "report.md")
    with open(rp, "w", encoding="utf8", newline=chr(10)) as fh: fh.write(extra_md)
    return files, rp


def export_table(project_dir, run_id, table, fmt_="markdown"):
    folder = find_run(project_dir, run_id)
    res = json.load(open(os.path.join(folder, "results.json"), encoding="utf8"))
    if res["status"] != "ok": raise ToolError("That run failed; there are no tables.")
    for prefix, e in iter_elements(res["results"]):
        if (prefix + e.get("name", "")) == table and e.get("type") == "Table":
            return table_text(e, fmt_)
    names = [prefix + e.get("name", "") for prefix, e in iter_elements(res["results"]) if e.get("type") == "Table"]
    raise ToolError(f"No table '{table}' in run {run_id}. Tables: {', '.join(names)}")
