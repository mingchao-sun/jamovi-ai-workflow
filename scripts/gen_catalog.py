"""Build a catalog of every analysis of every installed jamovi module (built-in jmv plus user-installed).
Reads each module's jamovi-full.yaml, drops the compiled UI code, keeps the option definitions.
Usage: python gen_catalog.py [--out catalog]   (default module dirs: %APPDATA%/jamovi/modules and the jamovi install)"""
import argparse, glob, json, os, sys, yaml

def module_dirs():
    dirs = []
    appdata = os.environ.get("APPDATA")
    if appdata: dirs += sorted(glob.glob(os.path.join(appdata, "jamovi", "modules", "*")))
    for inst in sorted(glob.glob(r"C:\Program Files\jamovi*"), reverse=True)[:1]:
        dirs += sorted(glob.glob(os.path.join(inst, "Resources", "modules", "*")))
    return dirs

KEEP = ("name", "title", "type", "default", "min", "max", "permitted", "suggested", "description", "template", "rejectInf", "rejectUnused")

def clean_option(o):
    r = {k: o[k] for k in KEEP if k in o}
    if isinstance(o.get("options"), list):
        r["choices"] = [c["name"] if isinstance(c, dict) else c for c in o["options"]]
    elif isinstance(o.get("options"), (str, dict)):
        r["options_raw"] = o["options"]
    return r

def build(out):
    os.makedirs(out, exist_ok=True); index = []
    for d in module_dirs():
        f = os.path.join(d, "jamovi-full.yaml")
        if not os.path.isfile(f): continue
        y = yaml.safe_load(open(f, encoding="utf8"))
        mod = {"module": y["name"], "title": y.get("title"), "version": str(y.get("version")), "source": "bundled" if "Program Files" in d else "user",
               "description": (y.get("description") or "").strip(), "analyses": []}
        for an in y.get("analyses", []):
            if an.get("category", "analyses") != "analyses" and an.get("category") is not None: pass
            mod["analyses"].append({"name": an["name"], "title": an.get("title"), "menuGroup": an.get("menuGroup"), "menuSubgroup": an.get("menuSubgroup"),
                                    "menuTitle": an.get("menuTitle"), "ns": an.get("ns"),
                                    "options": [clean_option(o) for o in an.get("options", []) if o.get("name") != "data"]})
        json.dump(mod, open(os.path.join(out, mod["module"] + ".json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
        index.append({"module": mod["module"], "version": mod["version"], "source": mod["source"], "analyses": len(mod["analyses"])})
    json.dump(index, open(os.path.join(out, "index.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
    return index

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default="catalog"); a = ap.parse_args()
    index = build(a.out)
    for r in index: print(f'{r["module"]:14s} {r["version"]:10s} {r["source"]:8s} {r["analyses"]:3d}')
    print("total analyses:", sum(r["analyses"] for r in index))

if __name__ == "__main__":
    main()
