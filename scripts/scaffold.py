"""Create the folder skeleton of an analysis project. Safe to re-run: existing files are never overwritten.

Usage: python scaffold.py <project_dir> [--title "Project title"] [--lang en|ja|zh]
"""
import argparse, datetime, json, os, sys

DIRS = [
    "01_research_design",
    "02_data_raw",
    "03_data_clean",
    "04_r_scripts",
    "05_analysis_output/runs",
    "05_analysis_output/logs",
    "05_analysis_output/tables",
    "05_analysis_output/figures",
    "06_drafts",
    "07_references",
    "08_project_admin",
]

PRESPEC = """# Pre-specification: {title}

Fill this in and get it confirmed BEFORE running the main analysis. Anything you change later goes in the
"Deviations" section with the date and the reason. Every run is logged in `05_analysis_output/logs/run_log.md`
whether or not it is used in the paper.

## 1. Research question
(One sentence. What is the effect of X on Y, for whom, where, when?)

## 2. Identification design
(Randomised experiment / RD / DiD / IV / synthetic control / matching or weighting / selection on observables / descriptive only.
State the source of variation and why it is as good as random.)

## 3. Variables
| Role | Column | Notes |
|---|---|---|
| Outcome | | |
| Treatment / running variable / instrument | | |
| Unit and time identifiers | | |
| Covariates (pre-treatment only) | | |

## 4. Main specification
(Module, analysis, options. This is the one result the paper stands on.)

## 5. Required diagnostics and stop rules
(From the method's file in references/assumptions/. For each: the test, the threshold, and what you do if it fails.)

## 6. Planned robustness checks
(Listed now. Anything not listed here is reported as exploratory.)

## 7. Deviations
(Date, what changed, why.)
"""

ADMIN = """# Module versions

Recorded {today}. Update when you re-run after upgrading jamovi or a module.

{versions}
"""

README = """# {title}

Created {today} with jamovi-ai-workflow.

| Folder | Contents |
|---|---|
| 01_research_design | Pre-specification (`prespecification.md`), design notes |
| 02_data_raw | Original data. Never edit. |
| 03_data_clean | Analysis data (.csv or .omv) used by the runs |
| 04_r_scripts | Optional scripts that clean data before analysis |
| 05_analysis_output | `runs/` (one folder per analysis: options.json, results.json, plots), `logs/run_log.md`, `tables/`, `figures/` |
| 06_drafts | Report and paper drafts |
| 07_references | Literature |
| 08_project_admin | `module_versions.md` and other admin notes |

Rules: data stays on this machine; every run is logged, including failures and specifications you drop; report all of them.
"""


def write_new(path, text):
    if os.path.exists(path):
        return False
    with open(path, "w", encoding="utf8", newline="\n") as f:
        f.write(text)
    return True


def scaffold(project_dir, title="Untitled project", versions=None):
    project_dir = os.path.abspath(project_dir)
    created = []
    for d in DIRS:
        p = os.path.join(project_dir, *d.split("/"))
        if not os.path.isdir(p):
            os.makedirs(p); created.append(d + "/")
    today = datetime.date.today().isoformat()
    vtxt = "\n".join(f"- {m['module']} {m.get('r_version') or m.get('version')}" for m in versions) if versions else "(run jamovi_env_check / list_modules and paste here)"
    files = {
        "README.md": README.format(title=title, today=today),
        "01_research_design/prespecification.md": PRESPEC.format(title=title),
        "08_project_admin/module_versions.md": ADMIN.format(today=today, versions=vtxt),
    }
    for rel, text in files.items():
        if write_new(os.path.join(project_dir, *rel.split("/")), text):
            created.append(rel)
    return {"project_dir": project_dir, "created": created, "already_existed": not created}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project_dir"); ap.add_argument("--title", default="Untitled project")
    a = ap.parse_args()
    print(json.dumps(scaffold(a.project_dir, a.title), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    sys.exit(main())
