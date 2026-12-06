"""MCP server (stdio) exposing jamovi analyses to an AI agent. Everything runs locally; files are read and written only inside the project folder."""
import functools, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402
from mcp.server.fastmcp import FastMCP, Image  # noqa: E402

mcp = FastMCP(
    "jamovi",
    instructions=(
        "Run analyses of the user's local jamovi installation (built-in jmv and installed modules). "
        "Workflow: read_dataset to see the columns; list_analyses / describe_analysis to find the analysis and its options; "
        "run_analysis to run it. Every run is saved under <project_dir>/05_analysis_output/runs and logged in logs/run_log.md, "
        "including failed runs. Do not hide runs: report every specification you tried. "
        "For causal-inference modules, check the identification diagnostics (pre-trends, density test, first-stage strength, balance) before interpreting an effect."
    ),
)


def guard(fn):
    @functools.wraps(fn)
    def wrapper(*a, **k):
        try:
            res = fn(*a, **k)
            text = json.dumps(res, ensure_ascii=False, indent=1, default=str)
            plots = res.get("plots") if isinstance(res, dict) else None
            if plots:   # return the PNGs as image content so the client can show them
                return [text] + [Image(path=p) for p in plots if os.path.isfile(p)]
            return text
        except core.ToolError as e:
            return json.dumps({"error": str(e)}, ensure_ascii=False)
        except Exception as e:  # noqa: BLE001
            return json.dumps({"error": f"internal error: {type(e).__name__}: {e}"}, ensure_ascii=False)
    return wrapper


@mcp.tool()
@guard
def jamovi_env_check() -> str:
    """Check the jamovi installation, jamovi's R, and how many modules and analyses are available."""
    return core.env_check()


@mcp.tool()
@guard
def list_modules() -> str:
    """List installed jamovi modules (built-in jmv, scatr and user-installed) with version and number of analyses."""
    return core.list_modules()


@mcp.tool()
@guard
def list_analyses(module: str = "", query: str = "") -> str:
    """List analyses, optionally for one module and/or filtered by words (matched against module, analysis name, title and menu path), e.g. query='regression discontinuity'."""
    return core.list_analyses(module or None, query or None)


@mcp.tool()
@guard
def describe_analysis(module: str, analysis: str) -> str:
    """Describe one analysis: every option with its type, default, allowed values, and which options take column names."""
    return core.describe_analysis(module, analysis)


@mcp.tool()
@guard
def init_project(project_dir: str, title: str = "Untitled project") -> str:
    """Create the project folder skeleton (01_research_design ... 08_project_admin) with a pre-specification template. Existing files are never overwritten. Fill in 01_research_design/prespecification.md and get the user's confirmation before the main analysis."""
    return core.init_project(project_dir, title)


@mcp.tool()
@guard
def read_dataset(project_dir: str, data_path: str, head_rows: int = 5) -> str:
    """Summarise a .csv or .omv data file inside the project folder: rows, columns with type (numeric or factor), missing counts, ranges, levels, first rows. Use before choosing variables."""
    return core.read_dataset(project_dir, data_path, head_rows)


@mcp.tool()
@guard
def run_analysis(project_dir: str, module: str, analysis: str, data_path: str, options: dict | None = None, purpose: str = "", language: str = ""):
    """Run one jamovi analysis on a data file inside the project folder. `options` maps option names to values (column names for variable options). Returns the result tables as Markdown, the plots as images, click-by-click steps to repeat the analysis in the jamovi window (steps_in_jamovi), the equivalent R code, and saved LaTeX/CSV tables. Always pass these on to the user. Output language follows jamovi's own language setting (the result says which in `language`); write your reply in that language. `language` overrides it (en, zh, ja). The run is saved and logged; give `purpose` (e.g. 'main specification', 'robustness: wider bandwidth')."""
    return core.run_analysis(project_dir, module, analysis, options or {}, data_path, purpose or None, language=language)


@mcp.tool()
@guard
def build_report(project_dir: str, title: str, summary: str = "", methods: str = "", interpretations: dict | None = None, limitations: str = "", run_ids: list[int] | None = None, language: str = "", author: str = "") -> str:
    """Assemble all saved runs of the project into one report: 06_drafts/report.md and report.tex. The tool inserts the tables, figures, software versions, the full run list (failed runs too) and the steps to repeat each analysis in jamovi. YOU write the prose: `summary`, `methods`, `interpretations` ({run_id: one paragraph on what was tested, the result and what it does not show}) and `limitations`. Numbers in your prose must match the tables. If the result says needs_interpretation, write those paragraphs and call again. language: leave empty to follow the language set in jamovi (en, zh, ja); sets headings and the LaTeX setup."""
    import report
    return report.build_report(project_dir, title, summary, methods, interpretations, limitations, run_ids, language, author)


@mcp.tool()
@guard
def get_result(project_dir: str, run_id: int, element: str = "") -> str:
    """Re-read a saved run as Markdown. `element` limits the output to one result element (the path shown in brackets in the run output)."""
    return core.get_result(project_dir, run_id, element or None)


@mcp.tool()
@guard
def export_table(project_dir: str, run_id: int, table: str, format: str = "markdown") -> str:
    """Export one result table of a saved run as markdown, latex (booktabs) or csv. `table` is the path shown in brackets in the run output."""
    return core.export_table(project_dir, run_id, table, format)


if __name__ == "__main__":
    mcp.run()
