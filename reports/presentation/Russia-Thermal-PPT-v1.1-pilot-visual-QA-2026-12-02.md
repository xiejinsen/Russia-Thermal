> **SUPERSEDED / NOT ACCEPTED AS VISUAL BASELINE (2026-12-02):** The user judged this first card-grid pilot to have a strong AI-generated layout feel. Do not reuse its repeated-card visual system for production. P02 and P08 have been reworked in the editorial v2 pilot; P04 and P17 still require page-specific redesign. See [P02/P08 Editorial Redesign v2 QA](./Russia-Thermal-PPT-v1.1-P02-P08-editorial-redesign-v2-QA-2026-12-02.md).

# S8｜P02 / P04 / P08 / P17 视觉样板构建与 QA（2026-12-02）

**状态：** PILOT_RENDERED / STRUCTURAL_QA_PASS / USER_VISUAL_ACCEPTANCE_PENDING  
**内容基线：** 2026-12-01 final research report v1.1  
**设计方法：** Technical Insight Presentation v0.2.1 的 16:9 原生可编辑页面系统；ocean / blue-white 语义配色；Microsoft YaHei 字体契约。

## 1. 已生成页面

| PPT 页码 | 页面角色 | 主要内容 |
|---|---|---|
| P02 | 管理决策 | 俄罗斯作为选择性科研补充；P1 KEEP_NARROW / VALUE_NOT_DEMONSTRATED；P2 数据依赖型储备；无 PoC / 外联授权 |
| P04 | 科研能力矩阵 | 10 条团队/研究线按直接实验/器件工程与模型/工艺/方法两类呈现，分别说明手机迁移缺口 |
| P08 | 原始实验机制证据 | HFE-7100 / Novec 649；高速 IR / LED 反射光学；CHF 附近干斑面积双峰分布、长寿命大干区与不可逆危机、传播速率与模型比较 |
| P17 | 验证路线 | G0–G5；G1 单独授权、G5 另行批准；STOP 条件；P2 独立重启门槛 |

## 2. 构建与结构 QA

- 已生成 4 页、16:9、原生可编辑 PPTX；没有把整页转成 PNG。
- 页面文本、面板、矩阵、流程连接和示意均为独立 PowerPoint 对象。
- 4 页嵌入双部分 Speaker Notes：Part I 页面内容详细讲解；Part II 来源逐条解读。
- XML 检查：145 个文本字体声明全部为 Microsoft YaHei。
- 结构检查：4 页、4 份 Notes、所有页面对象均在画布边界内。
- LibreOffice 成功导出 4 页 PDF；每页 PNG 为 2134×1200。
- 全分辨率逐页人工检查：标题、模块、表格、流程箭头、结论条与来源脚注未见明显裁切。
- P17 已修正为清晰的 G0→G1→G2→G3→G4→G5 顺序；P2 不连接到 P1 主线。
- P08 所有液体层/干斑/受热表面图形均明确标注为自绘概念示意，不是原论文 Figure 或实验热像；未虚构数值坐标。

## 3. 未完成与限制

- 用户尚未验收视觉风格；四页仍是 PILOT，不是 USER_ACCEPTED。
- 当前 Linux 环境未安装 Microsoft YaHei；PPTX 已将文本对象显式设为 Microsoft YaHei，但 LibreOffice PNG/PDF 使用系统替代字体。必须在安装微软雅黑的 Windows PowerPoint 中复核实际字体和版式。
- 尚未进行 Microsoft PowerPoint 实际打开测试；LibreOffice 渲染成功不能代替 Office 验收。
- P04 是密集矩阵压力测试页；若会议室投影不够清楚，优先重排/拆分，不通过整体缩小字号解决。
- P08 尚未使用出版商原始 Figure；任何后续原图使用必须核对图号、图注、条件和版权许可。

## 4. 当前门槛

四页样板已达到提交用户视觉审阅的条件。只有在用户确认整体视觉方向后，才完成其余 14 页的 v1.1 文案/Notes 对齐，并按批次生产 18 页最终可编辑 PPTX。
