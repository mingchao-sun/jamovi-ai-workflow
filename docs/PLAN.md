# jamovi AI 自动化分析工作流：项目计划

起草：2026-12-04。参考：EXIST-D/spss-academic-workflow（SKILL.md、README、references/ 已读；脚本与模板只看了文件名）。

## 1. 参考项目的结构

| 层 | SPSS 项目的做法 | 作用 |
|---|---|---|
| Skill（SKILL.md + references/） | 11 步流程；显式分析模式与自动路由模式；止损规则；结果汇报规则 | 告诉 agent 怎么做、什么时候不做 |
| 执行引擎 | 外部 SPSS-MCP（把自然语言转 SPSS syntax，调本机 SPSS，返回 Markdown） | 真正算数 |
| 脚手架 | `scaffold_spss_academic.py` 建 01–08 目录 | 可复现的项目骨架 |
| 模板 | LaTeX 论文、表注、结果段落 | 把输出变成论文 |

它本身不含任何统计代码，价值全在流程约束和目录纪律。这一点可以直接借用。

## 2. 结论：可以做，但不要照搬

**可借用**
- 01–08 目录骨架（原始数据只读、清洗数据与脚本分层、日志、复现清单）。
- "显式分析 / 自动路由"两种模式，以及止损规则。
- 每次运行写日志（工具、输入、环境、版本）。
- 表格由结构化输出生成，不从截图或终端抄数。

**必须改的地方**
1. **引擎不需要 MCP 起步。** jamovi 的分析本质是 R 函数。你已经用 jamovi 自带的 R 无头运行 `smoke.R`、`reference.R`（PLAN.md §2），这条路径现成，且免费、可复现。先做一个命令行 runner，需要时再包成 MCP。
2. **路由依据不同。** SPSS 项目按因变量类型选模型。你的模块是因果推断，应按"识别设计"路由：有断点→rdfamily，有工具变量→ivfamily，处理时点交错→didfamily，单个处理单位→scmfamily，随机实验→expfamily。因变量是连续还是二值不决定方法。路由要先问设计，缺信息就停下来问用户，不自动猜。
3. **止损规则要更严。** 因果分析的主要风险是识别假设不成立，不是样本量。每种方法绑定必须通过的诊断：RD 的密度检验和协变量平衡、DiD 的预趋势和 Bacon 分解、IV 的第一阶段 F 和弱工具稳健推断、SCM 的预处理拟合和安慰剂。诊断不过要写进结果，不能默默略过。
4. **防规格搜索。** SPSS 项目的"自动补稳健性、异质性、机制"在因果场景等于 p-hacking 入口。改为：先在 `03_research_design/` 写好预设（主规格、允许的稳健性清单），再运行；所有运行都记入日志，报告时列出全部规格。
5. **语言和排版。** 它面向中文 LaTeX。你需要 en/ja/zh 三语结果段落和表注模板（ja/zh 用 LuaLaTeX 或 xeCJK），默认英文。
6. **方法说明可自动生成。** 每个分析的选项都在 `jamovi/*.a.yaml` 里，工具清单和选项参考可由脚本生成，不用手写，也不会和模块脱节。这是你比 SPSS 项目有利的地方。
7. **加一道独立核对。** 你已有 `stata_validation/` 和各模块 `tests/reference*.R`。Skill 可以要求 agent 对关键结果用第二个实现复核（有就用，没有就注明未复核）。

**不建议做的**
- 不做"一句话从数据到论文"的全自动。保留人工确认点：设计选择后、主结果后、写作前。
- 不在 jamovi 界面内嵌 AI。jamovi 没有这个接口，也不是目标。

## 3. 目标架构

```
jamovi-ai-workflow/
├── skills/jamovi-causal-workflow/
│   ├── SKILL.md                    流程、模式、止损、汇报规则
│   ├── references/
│   │   ├── design-routing.md       识别设计 → 模块 → 分析（决策树）
│   │   ├── assumptions/<method>.md 每种方法的必做诊断与解读口径
│   │   ├── catalog/<module>.md     由 yaml 自动生成：分析、选项、默认值
│   │   ├── reporting.md            汇报规则、因果语言规范
│   │   └── env.md                  jamovi 自带 R、R_LIBS、模块安装位置
│   ├── assets/                     paper.tex（en/ja/zh）、表注、结果段落模板
│   └── scripts/
│       ├── scaffold.py             建项目目录
│       ├── jmv_run.R               runner：模块+分析+options.json+数据 → results.json/csv/png/log
│       ├── gen_catalog.py          读 *.a.yaml 生成 catalog 和 options 的 JSON Schema
│       ├── tables_to_tex.R         results.json → booktabs 表
│       └── check_env.ps1           检查 R、模块版本、LaTeX
├── examples/                       用已有数据：Prop 99、Castle、mpdta、columbus 等
└── evals/                          黄金用例：给 agent 一个任务，对照已知数值
```

项目目录（每个用户项目）沿用 01–08，改两处：`04_spss_syntax` → `04_r_scripts`（每次运行一个脚本 + options.json）；`08_project_admin` 增加 `module_versions.md`（锁定 .jmo 版本和 R 版本）和 `run_log.md`（全部运行记录，含未采用的规格）。

## 4. 分阶段计划

时间按一个人、间歇投入估计。

### 阶段 0：验证可行性（半周）
- 用 jamovi 自带 R 在命令行调用一个模块分析（建议 rdfamily 的 `rd`），把结果表取成数据框和 JSON，把图存成 PNG。
- 确认结果对象能结构化导出（表格、注释、警告都要拿到），并和 jamovi 界面显示一致。
- 确认 `.omv` 读写（`jmvReadWrite`）是否可用。我没有验证 jamovi 是否有官方的远程连接接口，不要依赖它。
- **验收**：一条命令产出 results.json 和图，数值与 `tests/reference.R` 一致。

### 阶段 1：runner 与脚手架（1 周）
- `jmv_run.R`：参数为模块、分析名、options.json、数据文件；自动设置 R_LIBS；写入运行日志（版本、耗时、警告）。
- 对长耗时分析（如 HonestDiD 约 4 分钟）支持超时和后台运行。
- `scaffold.py`。
- **验收**：10 个模块各挑 1–2 个分析经 runner 跑通，覆盖 `smoke.R` 已有的场景。

### 阶段 2：知识层（1.5–2 周，主要工作量）
- `gen_catalog.py` 生成 11 个模块的目录与选项 schema。
- 手写 `design-routing.md` 和 8 份方法诊断文件（rd、did、scm、iv、matching、experiments、dml/het、spatial）。内容来自你各模块已有的 Method notes 和 Data guide，不需要重新研究。
- `SKILL.md`：两种模式、人工确认点、止损规则、预设纪律。
- **验收**：只读 skill 的 agent 能对"给定数据 + 一句研究问题"正确选出设计并列出必做诊断。

### 阶段 3：报告与论文模板（1 周）
- `tables_to_tex.R`：回归表、事件研究图、诊断表。
- 三语结果段落和表注模板；`paper.tex`（英文基线，ja/zh 变体）。
- 因果语言规范：识别假设未通过时不得用"证明/导致"。
- **验收**：Castle、Prop 99 两个例子从数据到可编译 PDF。

### 阶段 4：评测与护栏（1 周）
- `evals/`：每个模块 2–3 个黄金任务（含故意违反假设的数据，例如弱工具变量、预趋势不成立、断点处密度跳变），检查 agent 是否报告问题而不是硬出结论。
- 检查运行日志完整、未采用规格也被记录。
- **验收**：黄金任务数值与参考一致；坏数据任务全部触发止损。

### 阶段 5（可选）：MCP 封装（1 周）
- 工具：`list_analyses`、`describe_analysis`（返回 schema）、`run_analysis`、`read_dataset`、`export_table`。底层调 `jmv_run.R`。
- 只在需要 Claude Desktop 或其他客户端直接调用时做。Claude Code 里 skill + runner 已经够用。

### 阶段 6：发布
- 独立 GitHub 仓库，README 英/中/日；放进书稿的配套材料。
- 注意：仓库里不打包你的模块源码，只引用 .jmo 版本，和 SPSS 项目对 SPSS-MCP 的做法一致。
- 另需处理：spatialfamily 的库审核、synthcontrol 审核仍在你的待办里，skill 里引用模块版本要和发布状态一致。

总计约 5–6 周的间歇工作量（含可选 MCP 约 6–7 周）。

## 5. 风险

| 风险 | 处理 |
|---|---|
| 模块在 jamovi 自带 R 与系统 R 里依赖不同（如 synthdid、augsynth 在 jamovi R 里缺失） | env.md 写明；runner 启动时检查并报告缺失，不静默跳过 |
| 结果对象里的图和注释难以结构化提取 | 阶段 0 先验证；不行则回退到 `asDF` + 单独绘图 |
| agent 误选设计或编造识别假设 | 设计选择后强制人工确认；路由缺信息就提问 |
| 规格搜索 | 预设文件 + 全量运行日志 |
| 数据隐私 | 全部本地运行，不上传数据；skill 里写明 |

## 6. 已确定的决定（2026-12-04）与由此带来的计划修订

1. **公开发布。** 英文为主，README 英/中/日。仓库只含 skill、runner、MCP 服务、脚本和文档，不打包任何模块源码或第三方数据；示例数据只用许可允许再分发的，并写明来源。许可证 MIT（待确认）。
2. **范围是 jmv 的全部分析，包括自带和追加模块。** 本机已有 30 个模块、227 个分析（bundled：jmv 28 个、scatr 8 个；user：22 个社区模块加你的 10 个）。修订：
   - 目录由 `jamovi-full.yaml` 自动生成，已验证对 jmv 和所有已装模块都适用（`scripts/gen_catalog.py`）。
   - 路由分两层：**因果层**按识别设计（沿用前文）；**通用层**按变量类型与研究问题（t 检验、ANOVA、回归、因子、信度等，可借 SPSS 项目的 routing 表）。
   - runner 不能再假设结果结构。第三方模块输出的元素类型更多，需逐个模块跑冒烟测试，不能运行的列入"不支持"清单并说明原因。
   - 没有 R 实现或需要界面交互的分析（如部分 scatr 画图、依赖 jamovi 内部状态的）列入"不支持"清单。
   - 目录里的 `version` 是 jamovi 应用版本，不是 R 包版本。runner 在运行时用 `packageVersion()` 记录真实版本。
3. **需要 MCP。** 阶段 5 由可选提前为核心交付，与 runner 同期设计：
   - 服务端用 Python（官方 MCP SDK），调用 Rscript 执行 runner；仅本地 stdio。
   - 工具：`jamovi_env_check`、`list_modules`、`list_analyses`、`describe_analysis`（返回选项 schema）、`read_dataset`（列名、类型、缺失概览）、`run_analysis`、`get_result`（表格/文本/图片路径）、`export_table`（markdown/LaTeX）。
   - 每次 `run_analysis` 自动追加到项目的 `run_log.md`，并保存 options.json 和 results.json，保证可复现。
   - 安全：只在项目目录内读写；选项经 schema 校验，未知选项直接拒绝；不执行任意 R 代码。

### 修订后的阶段

| 阶段 | 内容 | 状态 |
|---|---|---|
| 0 | 无头调用与结构化导出的可行性 | **已完成 2026-12-04**，见 §7 |
| 1 | runner 加固：超时、错误分类、库隔离、无包装函数模块 | **已完成 2026-12-04**（`.omv` 读取已接入但未测；scaffold 未做） |
| 2 | 全模块覆盖：逐模块冒烟测试，产出支持/不支持清单 | **自动部分完成**：165/227 在自动填充选项下跑通，其余需手写用例，见 `docs/SUPPORT_MATRIX.md` |
| 3 | MCP 服务 | **首版完成 2026-12-04**：8 个工具，经真实 MCP stdio 协议测试；jmv 宽表已重排、空占位行已过滤、`.omv` 读取与运行已测通（2026-12-04）；Claude Desktop 已接通并能调用（2026-12-06）；新增学习者功能：每次运行返回 jamovi 操作步骤、等价 R 代码、图片、每表 .tex/.csv、report.md（`server/teach.py`） |
| 4 | 知识层：SKILL.md、通用路由表、因果路由与诊断文件 | **首版完成 2026-12-04**：`skills/jamovi-analysis-workflow/`（SKILL.md、2 份路由、9 份方法诊断、报告规范、环境说明、13 个模块的自动目录）、`scaffold.py`、MCP 工具 `init_project`；待做：用真实任务检验 agent 能否选对设计（验收见阶段 6） |
| 5 | 报告与论文模板（en/ja/zh）、表格导出 | **自动报告首版 2026-12-06**：工具 `build_report` 把全部运行汇成 report.md/report.tex（LaTeX 已试编译通过）；SKILL.md 增加自动报告模式；项目各目录自动填充（图、脚本、数据副本与画像、参考文献、版本，`server/projectfiles.py`，2026-12-06）；输出语言跟随 jamovi 设置（en/zh/ja，`server/i18n.py`，ja 报告 lualatex 编译通过，2026-12-06）；待做：论文模板、zh 实测编译 |
| 6 | 评测与护栏（黄金用例、坏数据用例） | **部分完成 2026-12-06**：`evals/` 有 RD、IV、DiD 的好/坏数据，诊断检测检查 4/4 通过（`evals/RESULTS.md`）；agent 行为测试 6/6 通过（`evals/AGENT_RESULTS.md`，仅明显违规、未独立评分）；待做：真实对话中的确认步骤测试、边界值数据、其余方法的坏数据（SCM、匹配、实验、空间）、黄金用例数值对照 |
| 7 | 公开发布：许可证、README 三语、安装文档、示例 | 待做 |

工作量相比前文增加约 2–3 周（全模块覆盖和 MCP），总计约 8–10 周的间歇工作。

### 仍待你确认
- 仓库名与许可证（暂用 `jamovi-ai-workflow`、MIT）。
- 是否把本目录加入 `sync_to_dev.ps1` 并在 `C:\dev` 建 git 仓库（现在还没做）。
- 第三方模块的使用说明：公开发布时只说明"支持已安装的模块"，不转载它们的文档。

## 7. 阶段 0 结果（2026-12-04）

环境：jamovi 28.17.0.0 自带 R 4.6.0；`R_LIBS_USER=notthere`，`R_LIBS` 依次为模块 R 目录、`Resources\modules\jmv\R`、`Resources\modules\base\R`（与 `run_all_tests.ps1` 的 bundled 环境相同）。

- `scripts/jmv_run.R` 能无头调用任意已装模块的分析（`module::analysis(data=, ...)`），把结果树（Table、Html、Notice、Image、Group）导出为 `results.json`，图存 PNG，并记录模块版本、R 版本、耗时、警告。
- 核对：rdfamily 的 `rd` 在 rdsenate 数据上的系数和标准误与直接调用 `rdrobust` 一致（7.414131、7.506502；SE 1.458716、1.741258）。内置 `jmv::ttestIS` 同样跑通。
- 发现：没有默认值的选项必须传 NULL（runner 已自动补）；Table 的 `asDF` 列名在 jmv 里带 `[stud]` 之类后缀，下游需要按列名映射；`fromJSON` 会把单元素数组压成标量，对 `jmv` 无影响，但 MCP 的 schema 校验要按类型归一化。
- `scripts/gen_catalog.py`：从 `jamovi-full.yaml` 生成目录，30 个模块、227 个分析。
- 尚未验证：`.omv` 读写（`jmvReadWrite` 是否在 bundled 库里）、长耗时分析的超时、含公式或多层 Array 的第三方模块输出。
