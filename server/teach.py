"""Learner support: turn a finished run into (1) click-by-click steps in the jamovi window and (2) the equivalent R call,
so a student can repeat the analysis by hand and check the numbers."""
import json, os


def _menu(an):
    parts = [x for x in (an.get("menuGroup"), an.get("menuSubgroup"), an.get("menuTitle")) if x]
    return " > ".join(parts)


def _label(o):
    return o.get("title") or o["name"]


def steps(mod, an, options, data_path, lang="en", code="en"):
    """Plain-language steps in the user's language. Labels are the option titles from the module definition, translated with the module's own catalog."""
    import i18n
    m = mod["module"]
    tt = lambda x: i18n.tr(m, code, x)
    spec = {o["name"]: o for o in an["options"]}
    L = [i18n.t("step_open", lang, f=os.path.basename(data_path))]
    parts = [tt(x) for x in (an.get("menuGroup"), an.get("menuSubgroup"), an.get("menuTitle")) if x]
    if len(parts) >= 2:
        where = i18n.t("step_menu", lang, g=parts[0], t=" > ".join(parts[1:]))
    elif parts:
        where = i18n.t("step_menu1", lang, g=parts[0])
    else:
        where = i18n.t("step_menu1", lang, g="")
    if m != "jmv" and mod.get("source") == "user":
        where += i18n.t("step_module", lang, m=mod.get("title") or m)
    L.append(where)
    var_steps, other = [], []
    for name, val in options.items():
        o = spec.get(name)
        if not o:
            continue
        t, lab = o["type"], tt(_label(o))
        if t in ("Variable", "Variables"):
            vals = val if isinstance(val, list) else [val]
            var_steps.append(i18n.t("step_move", lang, v=", ".join("**" + str(v) + "**" for v in vals), b=lab))
        elif t == "Bool":
            if bool(val) != bool(o.get("default", False)):
                other.append(i18n.t("step_tick" if val else "step_untick", lang, b=lab))
        elif t in ("Integer", "Number", "String", "List", "Level"):
            if val != o.get("default"):
                other.append(i18n.t("step_set", lang, b=lab, v=val))
        else:
            other.append(i18n.t("step_struct", lang, b=lab))
    L += var_steps + other
    L.append(i18n.t("step_compare", lang))
    L.append(i18n.t("step_caveat", lang))
    return L


def _rlit(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    if isinstance(v, (int, float)):
        return repr(v)
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, list):
        if v and all(isinstance(x, list) for x in v):
            return "list(" + ", ".join(_rlit(x) for x in v) + ")"
        return "c(" + ", ".join(_rlit(x) for x in v) + ")" if len(v) != 1 else _rlit(v[0])
    if isinstance(v, dict):
        return "list(" + ", ".join(f"{k} = {_rlit(x)}" for k, x in v.items()) + ")"
    return json.dumps(v)


def r_code(module, fname, options, data_path):
    base = os.path.basename(data_path)
    read = f'data <- jmvReadWrite::read_omv("{base}")' if base.lower().endswith(".omv") else f'data <- read.csv("{base}", stringsAsFactors = TRUE)'
    args = ["data = data"] + [f"{k} = {_rlit(v)}" for k, v in options.items()]
    call = f"{module}::{fname}(\n  " + ",\n  ".join(args) + "\n)"
    return f"library({module})\n{read}\nresult <- {call}\nresult"
