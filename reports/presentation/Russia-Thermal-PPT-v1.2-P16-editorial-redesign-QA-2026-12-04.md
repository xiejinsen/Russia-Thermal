# P16 人员矩阵页面重排与标题修订 QA｜2026-12-04

## 本轮修改原因

初版 P16 使用四张大卡片加四条紧凑卡片，视觉上过于模块化，接近自动生成的信息看板；标题描述了资料整理动作，没有直接给出页面建议。根据用户反馈，保留已核对的人员与研究线信息，重做页面信息层级和版式。

## 最终标题

**首轮交流建议围绕四条研究线展开：沸腾诊断、液膜、数学建模与热管器件**

标题直接给出首轮交流的组织方式，并明确四条具体研究线。它没有把候选人员写成已确认合作对象，也没有将同一机构内不同研究线合并。

副标题：四支重点团队分属三家机构，研究主题和人员归属各自独立。

## 版式变化

- 最终移除右上角“按研究方向区分，不作专家排名”的解释性标签，避免把页面做成防误读说明；副标题改为“四支重点团队分属三家机构，研究主题和人员归属各自独立”。

- 删除圆角卡片和重复的编号徽章式卡片结构。
- 采用与 P04/P06 接近的浅底色、深蓝标题、细分隔线和编辑式排版。
- 上半页使用三列人员矩阵：机构/实验室、代表研究人员、主要研究主题。
- 四支优先了解团队按行排列；机构归属、人员身份和研究主题各占固定列。
- 下半页用四个开放式栏位列出 MPEI、NovSU、TPU、TSU 的补充研究线，不再使用卡片。
- 仅保留必要的页脚来源与职务复核提示；详细证据和归属边界放在 Speaker Notes。

## 人员与归属处理

- Kutateladze Lab 1.3：Alexander N. Pavlenko（实验室负责人）；Anton S. Surtaev（高级研究人员）。
- Kutateladze Lab 6.6：Dmitry Yu. Kochkin（代理实验室主任）；Oleg A. Kabov（首席研究员、教授）。不得把 Kabov 写成现任实验室主任。
- ICM 力学微分方程系：Victoria B. Bekezhanova（系负责人）；Irina V. Stepanova（相关研究人员）。与 ICM 电子热管理研究线分开呈现。
- ITP Ural 热传递器件实验室：Yury F. Maydanik（实验室负责人）；Mariya A. Chernysheva、Sergey V. Vershinin（高级研究人员）；Anna S. Panasenko（研究工程师）。
- 补充研究线：MPEI / Nikita S. Ivanov；NovSU / Yuri V. Kiliba；TPU / Dmitry V. Feoktistov；TSU / Mikhail A. Sheremet、Nadezhda Bondareva、Nikita Gibanov。
- 论文署名不自动证明当前在岗、团队归属或合作意愿；正式联系前复核当前职务和研究兴趣。

## 技术 QA

- 输出：5 页审阅版 PPTX，页面顺序为 P04/P06/P08/P09/P16。
- P16 为原生 PowerPoint 文本框、形状和连接线，不是整页图片。
- P16 原生形状数：54；独立可编辑文本对象：40。最终标题采用“首轮交流建议围绕……”的自然建议句式。
- Speaker Notes 保留讲述稿、来源链接和事实边界。
- 所有 P16 文本 run 显式使用 Microsoft YaHei。
- LibreOffice 成功导出 PDF，并生成 P16 PNG 预览。
- 文本检查通过：四支优先团队、四条补充研究线、关键人员姓名和职务均存在。
- 仅检查结构、字体声明和渲染；PowerPoint/Office 环境仍建议进行最终打开检查。

## 交付文件

- `Russia-Thermal-v1.2-P04-P06-P08-P09-P16-editorial-redesign-v2.pptx`
- `Russia-Thermal-v1.2-P04-P06-P08-P09-P16-editorial-redesign-v2.pdf`
- `P16.png`

