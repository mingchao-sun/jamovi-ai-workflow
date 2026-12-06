# Usage guide / 使用指南 / 使い方

[English](#english) | [中文](#中文) | [日本語](#日本語)

A complete sample project (RD, synthetic data, English output) is in `examples/sample-project/`. Open `06_drafts/report.md` first.

---

## English

### 1. Before you start
- jamovi installed (and the modules you need). Python 3.10+ with `pip install -r requirements.txt`.
- The MCP server registered and the client restarted (see the README). Check: ask "Run jamovi_env_check". It should list jamovi's R and the number of modules and analyses.
- The skill uploaded (recommended): `dist/jamovi-analysis-workflow.zip`. Without it the tools work, but the agent has no stop rules, teaching mode or report routine.
- Output language is whatever jamovi is set to (Settings > Language). To change it, change jamovi, not the chat.

### 2. Put your data in a project folder
Make an empty folder, for example `D:\work\scholarship`, and put the `.csv` (or `.omv`) file in it. Data files outside the project folder are refused. Tell the AI the folder path.

### 3. Ask
**Quick analysis (descriptives, t-test, ANOVA, regression, factor analysis, ...)**
> "In D:\work\survey, data.csv: compare satisfaction between the two groups and give me a report."

The agent reads the data, runs 3–8 analyses with assumption checks, then writes `06_drafts/report.md` and `report.tex`. It does not pause.

**Causal question (effect of a policy, scholarship, training, ...)**
> "In D:\work\scholarship, data.csv: a scholarship goes to students with score x >= 0; y is later earnings. Estimate its effect."

Here the agent stops and asks. Expect questions such as: how was the cutoff / voucher / adoption decided, could people influence it, is anything else changing at the same point. Answer in plain words. It then writes `01_research_design/prespecification.md` and asks you to confirm. After you confirm it runs the diagnostics first, then the main estimate, then the listed robustness checks.

### 4. Read the answer
After each run you get: the tables, the plots, a plain-words explanation, and `steps_in_jamovi`, a list such as "open the file, Analyses > ..., put y here". Do the same clicks in jamovi; numbers should match up to rounding. If they do not, give the AI your option settings and compare with the run's `options.json`.

### 5. If the agent stops
A failed diagnostic (density jump, covariate imbalance, weak first stage, pre-trend) is a result, not an error. The agent reports it first, does not state the effect, and offers choices: a sensitivity analysis labelled as such, a descriptive analysis, or checking the data source. You decide. It will not try other settings until the result looks good.

### 6. Where things are
| Folder | Content |
|---|---|
| 01_research_design | analysis plan, pre-specification |
| 02_data_raw / 03_data_clean | copy of the data, data profile |
| 04_r_scripts | one R script per run, `run_all.R` |
| 05_analysis_output | runs, figures, tables (`.tex`, `.csv`), `logs/run_log.md` |
| 06_drafts | `report.md`, `report.tex` |
| 07_references | `references.md` |
| 08_project_admin | module versions, file index |

Compile `report.tex` with pdflatex (English), xelatex (Chinese) or lualatex (Japanese).

### 7. Troubleshooting
| Problem | What to do |
|---|---|
| The jamovi tools do not appear | Restart the client fully. Check the path in the config file and that `python` runs `server/server.py`. |
| `jamovi_env_check` cannot find jamovi | jamovi must be installed in the normal place. Set `JAMOVI_HOME` if you moved it. |
| "data file outside the project" | Move the file into the project folder, or list its folder in `JAMOVI_AI_ALLOW_DIRS`. |
| A module's analysis is missing | Install the module in jamovi, then ask the AI to run `list_modules` again. |
| Output is in the wrong language | Change jamovi's language. For one run only, set `JAMOVI_AI_LANG` to `en`, `zh` or `ja`. |
| Analysis error / "Table is empty" | The agent reports it and should not retry with other options. Check variable types (numeric vs. factor) in the data profile. |
| Numbers differ from my jamovi | Compare the option settings; see section 4. |

### 8. What it will not do
Run arbitrary R code, clean your data, choose a design for you, or make a result causal. The effect is only as credible as the design you confirmed.

---

## 中文

示例：`examples/sample-project/` 是一个完整的示例项目（RD、合成数据、英文输出），先看其中的 `06_drafts/report.md`。

**1. 准备**：安装 jamovi 和所需模块；`pip install -r requirements.txt`；注册 MCP 并重启客户端（见 README）。验证：让 AI 运行 `jamovi_env_check`。建议上传 `dist/jamovi-analysis-workflow.zip` 技能，否则没有停止规则、教学模式和报告流程。输出语言跟随 jamovi 的语言设置（设置 > 语言）。

**2. 建项目文件夹**：新建空文件夹（如 `D:\work\scholarship`），把 `.csv` 或 `.omv` 放进去，并把路径告诉 AI。文件夹之外的数据会被拒绝。

**3. 提问**
- 快速分析（描述统计、t 检验、方差分析、回归、因子分析等）：说明数据和问题，AI 会连续运行 3–8 个分析并生成 `06_drafts/report.md` 和 `report.tex`，中途不停。
- 因果问题（政策、奖学金、培训的效果）：AI 会先停下来问你设计：断点/工具变量/实施时间是怎么定的，人们能否影响它，同一点上是否还有别的变化。请用平实的话回答。它写好预先登记（`prespecification.md`）后请你确认，确认后先跑诊断，再跑主估计，最后跑列出的稳健性检验。

**4. 看结果**：每次运行都会给出表格、图、通俗解释和 `steps_in_jamovi`（在 jamovi 里怎么点）。照着点一遍，数字应与结果一致（四舍五入除外）。不一致时把你的选项设置发给 AI，对照该次运行的 `options.json`。

**5. AI 停下来时**：诊断没通过（密度跳变、协变量不平衡、第一阶段弱、事前趋势）本身就是结果。AI 会先报告，不给出效应，并列出选项：标明为敏感性分析的结果、描述性分析、或检查数据来源。由你决定。它不会为了让结果好看而反复换设置。

**6. 文件位置**：01 研究设计（分析计划、预先登记）；02/03 数据副本与数据概况；04 R 脚本；05 运行结果、图、表（`.tex`/`.csv`）、`logs/run_log.md`；06 报告；07 参考文献；08 模块版本与文件索引。`report.tex`：英文用 pdflatex，中文用 xelatex，日文用 lualatex。

**7. 常见问题**
- 看不到 jamovi 工具：完全退出并重启客户端，检查配置里的路径。
- 找不到 jamovi：确认安装在默认位置；改过位置的话设置环境变量 `JAMOVI_HOME`。
- "数据在项目之外"：把文件移进项目文件夹，或把其目录写进环境变量 `JAMOVI_AI_ALLOW_DIRS`。
- 缺少某个模块的分析：先在 jamovi 中安装该模块。
- 输出语言不对：改 jamovi 的语言；仅临时改用环境变量 `JAMOVI_AI_LANG`（`en`/`zh`/`ja`）。
- 报错或 "Table is empty"：AI 应报告而不是换选项重试；检查数据概况里的变量类型。

**8. 它不做什么**：不运行任意 R 代码，不清洗数据，不替你选择设计，也不会让结果自动成为因果结论。结论的可信度取决于你确认的设计。

---

## 日本語

サンプル：`examples/sample-project/` に完成例（RD、合成データ、英語出力）があります。まず `06_drafts/report.md` を開いてください。

**1. 準備**：jamovi と必要なモジュールをインストールし、`pip install -r requirements.txt`、MCP を登録してクライアントを再起動します（README 参照）。確認は「`jamovi_env_check` を実行して」と頼みます。`dist/jamovi-analysis-workflow.zip` のスキル追加を推奨します（ないと停止ルール、教材モード、レポート手順が働きません）。出力言語は jamovi の言語設定（設定 > 言語）に従います。

**2. プロジェクトフォルダ**：空のフォルダ（例 `D:\work\scholarship`）を作り、`.csv` または `.omv` を入れて、パスを AI に伝えます。フォルダ外のデータは拒否されます。

**3. 依頼の仕方**
- 通常の分析（記述統計、t 検定、分散分析、回帰、因子分析など）：データと問いを伝えると、3〜8 個の分析を途中で止まらずに実行し、`06_drafts/report.md` と `report.tex` を作ります。
- 因果の問い（政策・奨学金・研修の効果）：AI はまず止まって設計を尋ねます。カットオフ・バウチャー・導入時期はどう決まったか、人が操作できたか、同じ点で他に変わることはないか。普通の言葉で答えてください。事前登録（`prespecification.md`）を書いて確認を求め、承認後に診断 → 主推定 → 頑健性の順で実行します。

**4. 結果の読み方**：各実行で表、図、平易な説明、`steps_in_jamovi`（jamovi での操作手順）が出ます。同じ操作をすれば、丸めを除いて数値が一致するはずです。違う場合は設定を AI に伝え、その実行の `options.json` と比べます。

**5. AI が止まったとき**：診断の不合格（密度の跳び、共変量の不均衡、弱い第 1 段階、事前トレンド）は結果であってエラーではありません。AI は最初にそれを報告し、効果は述べず、選択肢（感度分析として明記した結果、記述的な分析、データの出所の確認）を示します。決めるのはあなたです。結果が良くなるまで設定を変えることはしません。

**6. ファイルの場所**：01 研究設計、02/03 データと概要、04 R スクリプト、05 実行結果・図・表（`.tex`/`.csv`）・`logs/run_log.md`、06 レポート、07 参考文献、08 モジュール版数。`report.tex` は英語なら pdflatex、中国語なら xelatex、日本語なら lualatex でコンパイルします。

**7. よくある問題**
- jamovi のツールが出ない：クライアントを完全に終了して再起動し、設定のパスを確認。
- jamovi が見つからない：標準の場所にインストール。場所を変えた場合は環境変数 `JAMOVI_HOME` を設定。
- 「データがプロジェクト外」：ファイルをフォルダ内へ移すか、環境変数 `JAMOVI_AI_ALLOW_DIRS` に追加。
- モジュールの分析がない：jamovi にモジュールを入れてから再実行。
- 言語が違う：jamovi の言語を変更。一時的には `JAMOVI_AI_LANG`（`en`/`zh`/`ja`）。
- エラーや "Table is empty"：AI は報告するだけで、設定を変えて再試行してはいけません。データ概要で変数の型を確認。

**8. できないこと**：任意の R コードの実行、データの整形、設計の代行、結果の自動的な因果化。結論の信頼性は、あなたが確認した設計次第です。
