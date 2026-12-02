> **后续修订：** 本 QA 记录的是 Audience Language v1 视觉样板。用户新增正式材料语言约束后，四页文字和 Speaker Notes 已重写；当前文本、编号清理和构建检查以 [Audience Language v2 QA](./Russia-Thermal-PPT-v1.1-P02-P04-P08-P17-audience-language-v2-QA-2026-12-02.md) 为准。不得将旧版 P1/P2、G0–G5 等内部符号复制到正式材料。

# P02 / P04 / P08 / P17 Editorial Pilot v1｜构建与 QA

**日期：** 2026-12-02  
**状态：** SUPERSEDED_BY_AUDIENCE_LANGUAGE_V2  
**内容基线：** 2026-12-01 最终研究报告 v1.1  
**视觉基线：** 用户已明确接受 P02 / P08 Editorial Redesign v2  
**范围：** 四张代表页；不是最终 18 页汇报。

## 1. 页面构图

- **P02 管理简报：** 已接受。非对称结论区 + 规则化组合台账 + 明确管理边界。
- **P04 科研能力矩阵：** 新版原生可编辑矩阵。按“直接实验与机理 / 器件与工程方法 / 模型与方法”分组；显示七条核心研究线。为保证投影字号，TPU 与 TSU 次级研究线的细节放到 P06 展开，未从全篇研究范围中删除。
- **P08 科研证据页：** 已接受。实验元数据 + 大型原生可编辑概念剖面 + 论文直接发现层级。剖面明确标注为概念示意，不是论文原图或实测装置图。
- **P17 阶段门流程：** 新版原生可编辑 G0–G5 主线；G0→G1 单独授权、G4→G5 另行审批；每阶段失败出口汇入 STOP；P2 重启条件独立；M3 推理输入边界单列。

首轮卡片式 pilot 仍为 SUPERSEDED，不能重新进入生产基线。

## 2. 结构 QA

- 4 页；16:9（13.333 × 7.5 in）。
- 4 份嵌入式 Speaker Notes；每页均含 Part I 页面讲解和 Part II 来源逐条解读。
- 幻灯片 XML 中 495 个 DrawingML 字体声明，495 个均显式为 Microsoft YaHei。
- Notes 页面正文 Run、Notes Master 默认样式、主题 Latin / East Asian / complex-script 字体均显式指定 Microsoft YaHei；Notes 不再依赖未解析的 `+mn-*` 主题引用。
- 所有文字和绘图对象均在画布范围内。
- P02 渲染与上一版已接受样板在 2134 × 1200 分辨率下逐像素一致。P08 的构图与内容保持不变，重新导出仅存在轻微渲染差异。
- LibreOffice PDF 导出成功；4 页均渲染为 2134 × 1200 PNG，并完成逐页视觉检查。

## 3. 内容与证据 QA

- P04 区分研究内容、证据形态和手机迁移缺口；不赋予统一能力分数或机构排名。
- ICM 数学建模团队与 ICM 电子热管理团队分开；ITP-Ural LHP 与 NovSU 主动毛细工作分开。
- MPEI 的 42 个月限定为特定 R410A 热虹吸系统的周期性日历运行，不描述为连续在线监测或早期预警。
- P17 保留 G0 内部准备、G1 单独授权、G2 数据审计、G3 样本外 M0–M3 比较、G4 L0→L2 手机可观测桥接、G5 另行批准。
- M3 与 M0–M2 使用相同推理输入；实验室 IR / 光学 / 内部压力不得泄漏到手机推理输入。
- P2 重启条件不接入 P1 成功主线。
- 未将外部接洽、数据请求、预算、合作或手机硬件 PoC 描述为已获授权。

## 4. 尚待验收

- P02 / P08 已由用户接受为视觉基准。
- P04 / P17 已完成新构图和渲染，等待用户分别验收；两页是不同页面角色，不以 P02 / P08 的接受替代其验收。
- Linux 渲染环境没有安装 Microsoft YaHei；LibreOffice 预览使用系统替代字体。PPTX 内已显式声明微软雅黑，但仍需在安装微软雅黑的 Windows PowerPoint 环境做实际渲染复核。
- 当前未启动 18 页批量生产。四页样板验收后，剩余 14 页仍需按各自页面角色设计与内容/Notes 对齐。

## 5. 可复现文件

- `build_editorial_pilot.js`：四页 pilot 的 PptxGenJS 源码。
- `patch_office_fonts.py`：主题与 Notes 字体显式化脚本。
- `Russia-Thermal-PPT-v1.1-P02-P04-P08-P17-editorial-pilot-2026-12-02.pptx`：可编辑 PowerPoint。
- 同名 PDF 与四张 PNG：用于视觉审阅。
