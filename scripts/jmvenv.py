"""Locate jamovi's own R and build the library path the installed modules see (same as run_all_tests.ps1 'bundled')."""
import glob, os, subprocess, sys

def find_jamovi():
    cands = [os.environ.get("JAMOVI_HOME")] if os.environ.get("JAMOVI_HOME") else []
    cands += sorted(glob.glob(r"C:\Program Files\jamovi*"), reverse=True)
    for c in cands:
        if c and os.path.isfile(os.path.join(c, "Frameworks", "R", "bin", "Rscript.exe")): return c
    raise RuntimeError("jamovi install not found; set JAMOVI_HOME")

def user_modules_dir():
    return os.path.join(os.environ["APPDATA"], "jamovi", "modules")

def r_env(module=None, extra_libs=(), lang=None):
    """Library path as jamovi gives it to one module: that module's own R folder, then jmv, base and scatr.
    Never mix several user modules: they bundle different versions of the same packages (e.g. insight)."""
    j = find_jamovi(); mods = user_modules_dir()
    libs = [os.path.join(mods, module, "R")] if module and os.path.isdir(os.path.join(mods, module, "R")) else []
    libs += [os.path.join(j, "Resources", "modules", m, "R") for m in ("jmv", "base", "scatr")] + list(extra_libs)
    env = dict(os.environ, R_LIBS_USER="notthere", R_LIBS=";".join(libs))
    if lang: env["LANGUAGE"] = lang   # jmvcore translates titles, column heads and notes from this
    return os.path.join(j, "Frameworks", "R", "bin", "Rscript.exe"), env

def run_rscript(args, timeout=None, module=None, lang=None):
    exe, env = r_env(module, lang=lang)
    return subprocess.run([exe] + list(args), env=env, capture_output=True, stdin=subprocess.DEVNULL, text=True, encoding="utf-8", errors="replace", timeout=timeout)

if __name__ == "__main__":
    a = sys.argv[1:]; mod = a[a.index("--module") + 1] if "--module" in a else None
    p = run_rscript(a, module=mod); sys.stdout.write(p.stdout); sys.stderr.write(p.stderr); sys.exit(p.returncode)
