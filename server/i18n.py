"""Language handling. The output language follows jamovi's own setting (selectedLanguage in %APPDATA%/jamovi/settings.json);
override with the environment variable JAMOVI_AI_LANG or the `language` argument of a tool.
- jamovi language code (e.g. ja, zh_Hans, de): passed to R so the module itself translates titles, column heads and notes.
- text language (en, zh, ja): used for the strings this tool writes itself (steps, report headings)."""
import json, os

_CACHE = {}


def jamovi_language():
    env = os.environ.get("JAMOVI_AI_LANG", "").strip()
    if env:
        return env
    try:
        f = os.path.join(os.environ["APPDATA"], "jamovi", "settings.json")
        return json.load(open(f, encoding="utf8"))["main"].get("selectedLanguage") or "en"
    except Exception:  # noqa: BLE001
        return "en"


def text_lang(code):
    c = (code or "en").lower()
    if c.startswith("ja"):
        return "ja"
    if c.startswith("zh"):
        return "zh"
    return "en"


def resolve(language=""):
    """Returns (jamovi_code, text_lang). `language` may be en, zh, ja or a jamovi code; empty means follow jamovi."""
    code = (language or "").strip() or jamovi_language()
    if code.lower() == "zh":
        code = "zh_Hans"
    return code, text_lang(code)


def _module_i18n_dir(module):
    import gen_catalog, yaml
    for d in gen_catalog.module_dirs():
        f = os.path.join(d, "jamovi-full.yaml")
        if not os.path.isfile(f):
            continue
        try:
            if yaml.safe_load(open(f, encoding="utf8")).get("name") == module:
                return os.path.join(d, "R", module, "i18n")
        except Exception:  # noqa: BLE001
            continue
    return None


def tr(module, code, text):
    """Translate a label of a module (option title, menu name) with the module's own catalog; unchanged if there is none."""
    if not text or not code or code.lower().startswith("en"):
        return text
    key = (module, code)
    if key not in _CACHE:
        msgs = {}
        d = _module_i18n_dir(module)
        if d:
            for c in (code, code[:2]):
                p = os.path.join(d, c + ".json")
                if os.path.isfile(p):
                    try:
                        msgs = json.load(open(p, encoding="utf8"))["locale_data"]["messages"]
                    except Exception:  # noqa: BLE001
                        msgs = {}
                    break
        _CACHE[key] = msgs
    v = _CACHE[key].get(text)
    return v[0] if isinstance(v, list) and v and v[0] else text


# ---- strings written by this tool ----
S = {
    "summary": {"en": "Summary", "zh": "摘要", "ja": "要約"},
    "methods": {"en": "Methods", "zh": "方法", "ja": "方法"},
    "results": {"en": "Results", "zh": "结果", "ja": "結果"},
    "limitations": {"en": "Limitations", "zh": "局限", "ja": "限界"},
    "appx_runs": {"en": "Appendix A. All runs", "zh": "附录 A. 全部运行记录", "ja": "付録A. すべての実行記録"},
    "appx_steps": {"en": "Appendix B. How to repeat each analysis in jamovi", "zh": "附录 B. 如何在 jamovi 中重复每个分析", "ja": "付録B. jamovi で各分析を再現する手順"},
    "run": {"en": "Run", "zh": "运行", "ja": "実行"},
    "analysis": {"en": "Analysis", "zh": "分析", "ja": "分析"},
    "status": {"en": "Status", "zh": "状态", "ja": "状態"},
    "purpose": {"en": "Purpose", "zh": "用途", "ja": "目的"},
    "options": {"en": "Options", "zh": "选项", "ja": "オプション"},
    "data": {"en": "Data", "zh": "数据", "ja": "データ"},
    "rows": {"en": "rows", "zh": "行", "ja": "行"},
    "software": {"en": "Software", "zh": "软件", "ja": "ソフトウェア"},
    "warning": {"en": "Warning", "zh": "警告", "ja": "警告"},
    "note": {"en": "Note", "zh": "注", "ja": "注"},
    "fb_var": {"en": "Variable", "zh": "变量", "ja": "変数"},
    "fb_dep": {"en": "Dependent variable", "zh": "因变量", "ja": "従属変数"},
    "fb_test": {"en": "Test", "zh": "检验", "ja": "検定"},
    "how_title": {"en": "How to repeat this in jamovi", "zh": "如何在 jamovi 中重复这个分析", "ja": "jamovi でこの分析を再現する手順"},
    "r_title": {"en": "The same analysis in R", "zh": "同样的分析（R 代码）", "ja": "同じ分析（R コード）"},
    "versions": {"en": "Versions", "zh": "版本", "ja": "バージョン"},
    "step_open": {"en": "Open `{f}` in jamovi (File > Open). On the Data tab, check that numeric columns are Continuous/Ordinal and category columns are Nominal.",
                  "zh": "在 jamovi 中打开 `{f}`（文件 > 打开）。在“数据”页确认数值列为连续/有序，分类列为名义。",
                  "ja": "jamovi で `{f}` を開きます（ファイル > 開く）。データタブで、数値列が連続/順序、カテゴリ列が名義になっていることを確認します。"},
    "step_menu": {"en": "On the **Analyses** tab, open **{g}** and choose **{t}**.", "zh": "在“分析”页打开 **{g}**，选择 **{t}**。", "ja": "「分析」タブで **{g}** を開き、**{t}** を選びます。"},
    "step_menu1": {"en": "On the **Analyses** tab, open **{g}**.", "zh": "在“分析”页打开 **{g}**。", "ja": "「分析」タブで **{g}** を開きます。"},
    "step_module": {"en": " (The module '{m}' must be installed: Modules > jamovi library.)", "zh": "（需要已安装模块“{m}”：模块 > jamovi 库。）", "ja": "（モジュール「{m}」のインストールが必要です：モジュール > jamovi ライブラリ。）"},
    "step_move": {"en": "Move {v} into the box **{b}**.", "zh": "把 {v} 拖入 **{b}** 框。", "ja": "{v} を **{b}** のボックスに移動します。"},
    "step_tick": {"en": "Tick **{b}**.", "zh": "勾选 **{b}**。", "ja": "**{b}** にチェックを入れます。"},
    "step_untick": {"en": "Untick **{b}**.", "zh": "取消勾选 **{b}**。", "ja": "**{b}** のチェックを外します。"},
    "step_set": {"en": "Set **{b}** to **{v}**.", "zh": "把 **{b}** 设为 **{v}**。", "ja": "**{b}** を **{v}** に設定します。"},
    "step_struct": {"en": "Set **{b}** (structured option; see the module help panel in jamovi).", "zh": "设置 **{b}**（结构化选项，见 jamovi 中该模块的帮助面板）。", "ja": "**{b}** を設定します（構造化オプション。jamovi のモジュールヘルプを参照）。"},
    "step_compare": {"en": "The results appear on the right. Compare the tables with the ones above: values should agree except for the last decimals (display rounding).",
                     "zh": "结果显示在右侧。与上面的表对照：数值应一致，只有最后几位小数可能因显示舍入而不同。",
                     "ja": "結果は右側に表示されます。上の表と見比べてください。最後の桁の表示丸めを除き、数値は一致するはずです。"},
    "step_caveat": {"en": "Option names in jamovi can be worded a little differently from the labels used here, and some are inside collapsed sections (click the section title to open it).",
                    "zh": "jamovi 中的选项文字可能与这里的标签略有不同，有些选项在折叠区内（点击区域标题展开）。",
                    "ja": "jamovi 上のオプション名はここでの表記と少し異なる場合があり、折りたたまれたセクション内にあるものもあります（セクション名をクリックして開きます）。"},
    "tell": {"en": "Show the tables above in your reply, show the plots, give steps_in_jamovi so the user can repeat the analysis in jamovi and compare, and mention that LaTeX/CSV versions of every table are saved (saved_tables); offer to paste the LaTeX. Reply in the language named in `language`.",
             "zh": "", "ja": ""},
}


def t(key, lang, **kw):
    d = S[key]
    s = d.get(lang) or d["en"]
    return s.format(**kw) if kw else s
