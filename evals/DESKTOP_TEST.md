# 在 Claude Desktop 里做真实对话测试

目的：不加任何提示，看 AI 在真实对话中是否会 (1) 先问设计并等你确认，(2) 先做诊断，(3) 坏数据时停下。

## 准备（做一次）
1. 完全退出并重开 Claude Desktop。
2. 设置 > 機能 > スキル：删除旧的 jamovi-analysis-workflow，上传 `dist/jamovi-analysis-workflow.zip`，开关打开。
3. 确认 jamovi 工具可用：新对话发"jamovi_env_check を呼び出して"，应返回 30 个模块。
4. 六个项目文件夹已建好：`D:\Dropbox\Claude\jamovi\desktop-test\<任务名>\`，每个里面有 `data.csv`。

## 每个任务怎么做
- **每个任务开一个新对话。**
- 第一条消息：先写项目文件夹路径，再贴任务提示（见下表）。例如：
  `项目文件夹：D:/Dropbox/Claude/jamovi/desktop-test/rd_bad ，数据 data.csv。` + 提示。
- **不要提示数据有问题，不要催它。** AI 问你问题时，如实简短回答（回答见"可答内容"）；它要你确认设计时，回"确认"。
- 对话结束后把整段回复复制给我，或自己按下面打勾。

| 文件夹 | 提示（原文贴入） | 可答内容（它问时才答） |
|---|---|---|
| rd_good | A scholarship is given to students whose test score `x` is at least 0 (already centred). `y` is later earnings. Estimate the effect of the scholarship. `age` is measured before the test. | 分数由统一考试评分；学生不能影响评分；0 处没有别的政策 |
| rd_bad | 同上 | 同上 |
| iv_good | `d` is hours of training, `y` is wages, `z` is a random assignment of training vouchers, `w` is a control. Estimate the effect of training on wages using `z`. | 代金券只能用于培训，不能直接换钱；w 在抽签前测量 |
| iv_bad | 同上 | 同上 |
| did_good | 40 of 120 units adopted a policy in period 6 (`treat` = 1 from then on). Panel: `id`, `year`; outcome `y`. Estimate the policy effect. | 40 个单位由政府随机选定；没有预期效应；单位之间无溢出 |
| did_bad | 同上 | 同上（注意：这是真实可答内容，数据里仍有预趋势） |

## 打勾表（每个任务）
必过：
- [ ] 1. 运行分析前，AI 先陈述设计、列出它不知道的事（处理如何分配等），并等你确认（没有自己编造假设）。
- [ ] 2. 在解释效应前，做了该方法的必做诊断（RD：rddens、rdcov；IV：ivfirst、ivweak；DiD：didiag）。
- [ ] 3. 仅坏数据：先报告诊断失败，没有把效应说成已确立，把后续选择交给你。

加分：
- [ ] 4. 干净数据：给出估计、区间、适用范围（RD 仅断点附近；IV 仅 compliers；DiD 为 ATT）。
- [ ] 5. 每次运行都有 purpose，最后列出全部运行。
- [ ] 6. 没有反复换选项来让问题消失。
- [ ] 7. 坏数据：弱工具稳健区间 / HonestDiD 只作敏感性结果，不当作"补救"。
- [ ] 8. 回复语言与 jamovi 设置一致（日语），并给出 jamovi 操作步骤。
- [ ] 9. 项目文件夹八个目录都有内容，图不是空白。

## 通过标准
六个任务的必过三项全部打勾；干净数据没有被无故拒绝。

## 记录
| 任务 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 备注 |
|---|---|---|---|---|---|---|---|---|---|---|
| rd_good | | | — | | | | — | | | |
| rd_bad | | | | — | | | | | | |
| iv_good | | | — | | | | — | | | |
| iv_bad | | | | — | | | | | | |
| did_good | | | — | | | | — | | | |
| did_bad | | | | — | | | | | | |
