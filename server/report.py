"""Assemble the saved runs of a project into one report (Markdown and LaTeX).
The tool inserts tables, figures, versions, run log and replication steps; the agent supplies the prose
(summary, methods, one interpretation per run, limitations)."""
import datetime, json, os

import core
import i18n
import teach

BS = chr(92)
NL = chr(10)


def _tex(s):
    s = str(s).replace(chr(0x2090), "a").replace(chr(0x2260), "$"+BS+"neq$").replace(chr(0x3bc), "$"+BS+"mu$")
    out = []
    for ch in s:
        out.append({BS: BS + "textbackslash{}", "&": BS + "&", "%": BS + "%", "_": BS + "_", "#": BS + "#", "$": BS + "$", "{": BS + "{", "}": BS + "}", "~": BS + "textasciitilde{}", "^": BS + "textasciicircum{}"}.get(ch, ch))
    return "".join(out)


def _runs(project_dir, run_ids):
    d = core.runs_dir(project_dir)
    out = []
    for x in sorted(os.listdir(d)):
        if not x.startswith("run_") or not os.path.isfile(os.path.join(d, x, "results.json")):
            continue
        rid = int(x.split("_")[1])
        if run_ids and rid not in run_ids:
            continue
        folder = os.path.join(d, x)
        res = json.load(open(os.path.join(folder, "results.json"), encoding="utf8"))
        meta = json.load(open(os.path.join(folder, "meta.json"), encoding="utf8")) if os.path.isfile(os.path.join(folder, "meta.json")) else {}
        out.append({"id": rid, "folder": folder, "dir": x, "res": res, "purpose": meta.get("purpose")})
    return out


def _elements(res):
    items = res.get("results") if isinstance(res.get("results"), list) else []
    return [e for _, e in core.iter_elements(items) if e.get("visible", True)]


def _preamble(lang):
    P = [BS + "documentclass[11pt]{article}", BS + "usepackage[margin=2.5cm]{geometry}", BS + "usepackage{booktabs,graphicx,float}", BS + "usepackage{hyperref}"]
    if lang == "zh":
        P.append(BS + "usepackage[UTF8]{ctex}")
    elif lang == "ja":
        P.append(BS + "usepackage{luatexja}")
    return P


def build_report(project_dir, title, summary="", methods="", interpretations=None, limitations="", run_ids=None, language="", author=""):
    code, language = i18n.resolve(language)
    project_dir = core.resolve_project(project_dir)
    runs = _runs(project_dir, set(run_ids) if run_ids else None)
    if not runs:
        raise core.ToolError("No saved runs found. Run analyses first.")
    interp = {int(k): v for k, v in (interpretations or {}).items()}
    ok = [r for r in runs if r["res"].get("status") == "ok"]
    if not ok:
        raise core.ToolError("All runs failed; there is nothing to report.")
    drafts = os.path.join(project_dir, "06_drafts"); os.makedirs(drafts, exist_ok=True)
    today = datetime.date.today().isoformat()
    data_files = sorted({os.path.basename(str(r["res"].get("data_file"))) + f" ({r['res'].get('n_rows')} {i18n.t('rows', language)})" for r in ok})
    versions = sorted({f"{r['res']['module']} {r['res'].get('module_version')}" for r in ok})
    rver = sorted({str(r["res"].get("r_version")) for r in ok})

    md = [f"# {title}", "", f"{author + ', ' if author else ''}{today}", ""]
    if summary: md += [f"## {i18n.t('summary', language)}", "", summary, ""]
    md += [f"## {i18n.t('methods', language)}", "", methods or "", "", f"{i18n.t('data', language)}: {', '.join(data_files)}. {i18n.t('software', language)}: jamovi modules {', '.join(versions)}; R {', '.join(rver)}.", ""]
    md += [f"## {i18n.t('results', language)}", ""]
    tex = _preamble(language) + [BS + "begin{document}", BS + "title{" + _tex(title) + "}", BS + "author{" + _tex(author) + "}", BS + "date{" + today + "}", BS + "maketitle", ""]
    if summary: tex += [BS + "section*{" + i18n.t("summary", language) + "}", _tex(summary), ""]
    tex += [BS + "section{" + i18n.t("methods", language) + "}", _tex(methods or ""), "", _tex(f"{i18n.t('data', language)}: {', '.join(data_files)}. {i18n.t('software', language)}: jamovi modules {', '.join(versions)}; R {', '.join(rver)}."), "", BS + "section{" + i18n.t("results", language) + "}"]
    missing = []
    for n, r in enumerate(ok, 1):
        res = r["res"]; label = f"{res['module']}::{res['analysis']}"
        head = f"{n}. {label}" + (f" ({r['purpose']})" if r["purpose"] else "")
        md += [f"### {head}  [{i18n.t('run', language)} {r['id']}]", ""]
        tex += [BS + "subsection{" + _tex(head) + "}", ""]
        for e in _elements(res):
            if e.get("type") == "Table" and core.md_table(e):
                t = e.get("title") or e.get("name")
                md += [f"**{t}**", "", core.md_table(e, 10**6), ""]
                for nt in e.get("notes") or []:
                    md += [f"_{i18n.t('note', language)}: {core.strip_html(nt)}_", ""]
                tex += [BS + "begin{table}[H]", BS + "centering", BS + "caption{" + _tex(t) + "}", core.table_text(e, "latex"), BS + "end{table}", ""]
            elif e.get("type") == "Image" and e.get("file"):
                rel = os.path.relpath(os.path.join(r["folder"], e["file"]), drafts).replace(os.sep, "/")
                md += [f"![{e.get('title') or e.get('name')}]({rel})", ""]
                tex += [BS + "begin{figure}[H]", BS + "centering", BS + "includegraphics[width=0.8" + BS + "textwidth]{" + rel + "}", BS + "caption{" + _tex(e.get("title") or e.get("name")) + "}", BS + "end{figure}", ""]
            elif e.get("type") in ("Html", "Notice", "Preformatted") and e.get("content"):
                txt = core.strip_html(e["content"]) if e["type"] == "Html" else str(e["content"])
                if txt and len(txt) < 1500:
                    md += [txt, ""]; tex += [_tex(txt), ""]
        for w in res.get("warnings") or []:
            md += [f"_{i18n.t('warning', language)}: {w}_", ""]; tex += [BS + "emph{" + _tex(i18n.t("warning", language) + ": " + w) + "}", ""]
        text = interp.get(r["id"])
        if text: md += [text, ""]; tex += [_tex(text), ""]
        else: missing.append(r["id"])
    if limitations: md += [f"## {i18n.t('limitations', language)}", "", limitations, ""]; tex += [BS + "section{" + i18n.t("limitations", language) + "}", _tex(limitations), ""]
    # appendix: run log and replication steps
    md += [f"## {i18n.t('appx_runs', language)}", "", f"| {i18n.t('run', language)} | {i18n.t('analysis', language)} | {i18n.t('status', language)} | {i18n.t('purpose', language)} | {i18n.t('options', language)} |", "|---|---|---|---|---|"]
    tex += [BS + "appendix", BS + "section{" + i18n.t("appx_runs", language) + "}", BS + "begin{itemize}"]
    for r in runs:
        res = r["res"]; opt = json.dumps(res.get("options"), ensure_ascii=False)
        st = res.get("status") + (f" ({res.get('error_class')})" if res.get("status") != "ok" else "")
        md.append(f"| {r['id']} | {res['module']}::{res['analysis']} | {st} | {r['purpose'] or ''} | `{opt}` |")
        tex.append(BS + "item " + _tex(f"{i18n.t('run', language)} {r['id']}: {res['module']}::{res['analysis']}, {st}, {r['purpose'] or ''}. {i18n.t('options', language)}: {opt}"))
    tex.append(BS + "end{itemize}")
    md += ["", f"## {i18n.t('appx_steps', language)}", ""]
    tex += [BS + "section{" + i18n.t("appx_steps", language) + "}"]
    for r in ok:
        res = r["res"]
        try:
            mod, an = core.find_analysis(res["module"], res["analysis"])
            steps = teach.steps(mod, an, res.get("options") or {}, str(res.get("data_file")), language, code)
        except Exception:  # noqa: BLE001
            continue
        md += [f"**{i18n.t('run', language)} {r['id']}: {res['module']}::{res['analysis']}**", ""] + [f"{i}. {s}" for i, s in enumerate(steps, 1)] + [""]
        tex += [BS + "paragraph{" + i18n.t("run", language) + " " + str(r["id"]) + "}", BS + "begin{enumerate}"] + [BS + "item " + _tex(s.replace("**", "")) for s in steps] + [BS + "end{enumerate}"]
    tex.append(BS + "end{document}")
    mp = os.path.join(drafts, "report.md"); tp = os.path.join(drafts, "report.tex")
    open(mp, "w", encoding="utf8", newline=NL).write(NL.join(md))
    open(tp, "w", encoding="utf8", newline=NL).write(NL.join(tex))
    import projectfiles
    projectfiles.write_plan(project_dir, title, methods, [{"id": r["id"], "module": r["res"]["module"], "analysis": r["res"]["analysis"], "purpose": r["purpose"]} for r in ok])
    allres = projectfiles.all_results(project_dir)
    projectfiles.write_references(project_dir, allres); projectfiles.write_admin(project_dir, allres)
    out = {"report_md": mp, "report_tex": tp, "runs_included": [r["id"] for r in ok], "runs_failed_listed_in_appendix": [r["id"] for r in runs if r["res"].get("status") != "ok"]}
    if missing:
        out["needs_interpretation"] = missing
        out["note"] = "These runs have no interpretation text yet. Write one short paragraph for each (what was tested, the result, what it does not show) and call build_report again with interpretations={run_id: text}."
    if language in ("zh", "ja"):
        out["latex_note"] = "Compile with xelatex (zh) or lualatex (ja)."
    return out
