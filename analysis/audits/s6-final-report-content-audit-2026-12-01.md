# S6｜最终研究报告内容审计与实质性修订（2026-12-01）

status: SUBSTANTIVE_AUDIT_COMPLETE / REPORT_REVISED_TO_V1_1 / NO_PORTFOLIO_TRANSITION
mode: PUBLIC_EVIDENCE_REVIEW / CANONICAL_SOURCE_RECONCILIATION
target:
- ../reports/russia-thermal-final-research-report-2026-12-01.md
- version: v1.0 -> v1.1

## 1. Audit conclusion

v1.0的主结论方向与当前WP1–WP4决策综合一致，但存在一项明确书目错误、若干关键证据表达不够精确，以及证据覆盖/专利反证没有充分进入正文的问题。报告不应仅做文字润色，必须补充证据链并修正表述。

本轮已将报告修订为v1.1。**八个研究方向的组合状态没有改变**：P1仍是唯一有条件的可行性候选，增量信息价值未测量；P2仍为数据依赖型储备；ICM/Lab 6.6保持科学储备；LHP/NovSU与气动声学保持WATCH；TPU与MPEI有序吸液芯保持HOLD。没有方向升级为手机产品候选或获批PoC。

## 2. Findings and corrections

| ID | Severity | v1.0 issue | Audit finding / correction in v1.1 |
|---|---|---|---|
| A-01 | CRITICAL | 0.39 mm sealed UTVC DOI误写为10.1016/j.applthermaleng.2024.122395 | 已改为正确来源PAPER-CN-UTVC-GEOM-001，DOI 10.3390/mi15050627；核对了82 × 58 × 0.39 mm、26 W、ETC等指标。 |
| A-02 | HIGH | 0.4 mm wettability-patterned UTVC的年份表达不够准确 | DOI含2025字样，但出版商记录显示2026年1月刊期；正文现按2026年出版标注，并保留DOI原值。 |
| A-03 | HIGH | P1仅概述“干斑空间演化”，没有充分解释实验方法和剩余差异 | 增加Surtaev等2026年论文的高速度IR、LED反射、CNN干斑统计、CHF附近双峰面积分布等来源事实；补充2024液层高度相关危机转换和2025结构表面干燥前沿研究作为机制谱系。 |
| A-04 | HIGH | P1对“俄罗斯独有”的边界不够具体 | 补充全球CNN/IR干斑识别、内部蒸汽温度/压力观测、饱和度瞬态模型，以及US10788847B2对功率+温差通用dryout观测/控制的先前技术。P1仅保留机制分辨危机形态/可逆—不可逆标签的窄假设。 |
| A-05 | HIGH | P2把“42个月”简化成一个终点，未区分热性能轨迹与毛细状态测量 | 修订为：论文有42个月周期运行期间的积分热阻观测（图中每个点为当月一组稳态测试的平均值）；热阻约0.015 K/W、约为光滑表面的三分之一是作者报告值；运行后SEM/EDX未见明显涂层侵蚀/污染，但毛细吸液速率下降。**没有时间分辨的毛细吸液状态轨迹、变化起点或预测提前量**。 |
| A-06 | HIGH | P2中国替代路线未覆盖生产流程先前技术 | 增加CN120404563A蒸汽腔预封装老化测试专利；并强化中国氧化失效、oxygen-footprint寿命估计和0.7 mm移动mLHP 90°C/30天测试的边界比较。 |
| A-07 | HIGH | MPEI有序吸液芯HOLD理由过于概括 | 加入2026年MPEI原文公式/几何一致性问题：孔体积/实体体积符号定义、圆柱通道体积求和与单元体积、润湿角假设前后不一致；明确这是需要作者澄清的可复现性问题，不等于论文无效。 |
| A-08 | HIGH | MPEI有序芯缺少同日中国对照 | 增加WUT 2026有序铜纤维芯研究：CFD阻力系数+一维瞬态模型+VOF+放大样品可视化；同时明确放大样品并非微尺度动态相似样本，也不是密封UTVC验证。 |
| A-09 | HIGH | 正文未覆盖已审阅专利组合 | 增加专利/权利要求边界章节，涵盖通用dryout观察、铜水VC老化测试、双亲自驱动UTVC、激光分级吸液芯、俄罗斯电子设备气/滴/液膜冷却专利等。明确不是FTO意见。 |
| A-10 | MEDIUM | 俄罗斯能力地图没有解释部分已恢复但未升格的能力 | 增加NovSU、UUST、MISIS、ITMO、BMSTU及ICM电子热管理线的支持性能力和迁移边界；区分ICM数学建模团队与电子热管理实验/集成线。 |
| A-11 | MEDIUM | 中国强基线的机构生态覆盖不足 | 增加Fudan晶圆级微流体封装和BIT超薄热管/VC、毛细多孔与微通道能力；明确其是芯片封装/研究能力，不等同于手机产品验证。 |
| A-12 | MEDIUM | 报告没有呈现证据库深读覆盖情况 | 增加50篇论文/36份深读、17项专利/16份深读及决策关键Tier-A覆盖边界；这些是项目语料/深读状态统计，不是领域文献总量或机构产出统计。 |
| A-13 | MEDIUM | 正文关键指标缺少稳定来源定位 | 在关键段落和附录增加仓库SOURCE ID及原始DOI/官方入口，避免仅靠描述性简称定位来源。 |
| A-14 | MEDIUM | README/STATUS/CONTINUE-HERE的阶段叙述出现历史待办残留 | 将项目当前入口更新到S6报告审计完成，并区分已关闭的公开证据桌面比较与仍开放的手机级匹配验证/产品迁移。 |
| A-15 | HIGH | 0.4 mm UTVC出版商可访问文本未提供完整性能表，早期修订中曾沿用未在Deep Read中核实的3.58 W/cm²数值 | 最终v1.1已删除该数字，只保留已核实的0.4 mm密封器件内润湿性图案化事实；明确不引用单一Qmax/热阻值。P1的方法也由“CNN”收紧为来源确认的“机器学习辅助分割”。 |
| A-16 | MEDIUM | 多蒸发器LHP的约70 W/级失效阈值来自项目历史技术审阅摘要，而非当前可访问来源卡的直接结果字段 | v1.1已明确标注该数值需要在对外引用前回到论文原文复核，不将其作为定量排名依据。 |
| A-17 | MEDIUM | MPEI 2026长期运行论文为N.S. Ivanov单作者，使用“团队”可能暗示未核实的共同作者/数据归属 | v1.1机构能力表改为“MPEI / N.S. Ivanov”，不从致谢、雇佣或资助关系推断共同作者和数据所有权。 |

## 3. Specific technical interpretation controls

### P1
- Main source: PAPER-RU-DRY-001, DOI 10.1016/j.ijheatmasstransfer.2025.127855, published February 2026.
- Supporting mechanism line: PAPER-RU-DRY-002 (liquid-layer-height-dependent crisis mode) and PAPER-RU-DRY-003 (directional drying-front propagation on capillary-porous coatings).
- Generic CNN/IR dry-spot segmentation is not unique; global 2019/2023 work exists.
- Global internal T/P measurement, saturation-aware transient dryout/rewet modeling and generic temperature/power dryout-control patent prior art are mandatory baselines.
- The remaining P1 proposition is not “Russia can detect dryout”; it is whether a reproducible spatial crisis taxonomy adds held-out information and changes validation decisions after the strongest combined baselines.
- Status remains STRUCTURAL_SIGNAL / VALUE_NOT_DEMONSTRATED / NO_PORTFOLIO_PROMOTION.

### P2
- Main source: PAPER-RU-AGE-001, DOI 10.1016/j.pes.2026.100314.
- The 42-month operation includes a longitudinal integral thermal-resistance record; the post-operation capillary imbibition assessment is not a time-resolved capillary-state trajectory.
- The reduced imbibition rate is a possible mechanism-state observation, not a demonstrated precursor or online health metric.
- The China copper-water oxygen/lifetime/QA chain and pre-encapsulation aging patent remain stronger product-path alternatives.
- Status remains RESERVE / INCREMENTAL_VALUE_NOT_DEMONSTRATED.

### MPEI ordered wick
- Main source: PAPER-RU-MPEI-ORDERED-WICK-2026-001, full primary PDF read.
- WUT source: PAPER-CN-WUT-ORDERED-WICK-2026-001, publisher abstract/method excerpts and enlarged-sample validation boundary.
- Formula/geometry flags must be presented as reproducibility questions, not a categorical invalidity judgment.
- Both remain pre-device or non-phone-device evidence; no sealed phone UTVC ranking is justified.
- Status remains HOLD.

## 4. Evidence that was deliberately not promoted

- No 0.015 K/W MPEI value was promoted to a cross-device comparison; it remains a source-specific thermosyphon result.
- No 7→13 W/cm² coupon CHF result was merged with the 0.31/0.41 mm sealed UTVC 7 W/cm² anti-gravity device result.
- No smartphone-display laser-heater stack result was described as a native SoC/PMIC/RF workload.
- No 0.7 mm mobile mLHP accelerated aging result was equated with 42 months of calendar operation.
- No 90° flexible-LHP bend test was described as repeated fold-cycle qualification.
- No Fudan/BIT institutional capability was described as a smartphone product deployment.
- No patent claim was converted into a legal FTO conclusion.
- No public evidence gap was interpreted as proof that internal/OEM capability does not exist.

## 5. Remaining open gates

| Area | Remaining unknown | Consequence |
|---|---|---|
| P1 | reusable synchronized run-level raw data, label protocol, independent specimen replication and usage rights | no external feasibility project; no phone value claim |
| P1 transfer | sealed sub-mm copper-water UTVC mechanism correspondence and L2 phone-observable mapping | no hardware/firmware change |
| P2 | time-resolved capillary/wetting measurements, sample count, uncertainty and relation to later failure | no early-warning/lifetime prediction claim |
| WUT comparator | complete uncertainty tables and micro-scale dynamic-similarity validity | comparator strength is higher than MPEI's public validation chain, but no sealed-device superiority claim |
| China institutional anchors | official research capability does not prove mass-production adoption or phone integration | keep institutional and device evidence types separate |
| Patents | jurisdiction/family/status/prosecution and legal scope require counsel review before filing or product decisions | no FTO or legal clearance claim |
| Internal platform | actual phone geometry, heat-source waveforms, sensors, surface limits, QA and owner remain unknown | no internal readiness score or costed roadmap |

## 6. Decision and transaction

- Portfolio transition: NONE.
- P1: KEEP_NARROW / conditional feasibility thesis only.
- P2: RESERVE.
- ICM and Lab 6.6: RESERVE.
- LHP/NovSU and aeroacoustics: WATCH.
- TPU and MPEI ordered wick: HOLD.
- Phone hardware PoC: NOT JUSTIFIED by current public evidence.
- External outreach: NOT AUTHORIZED.
- Report: revised from v1.0 to v1.1 with source IDs, corrected DOI, expanded P1/P2 baselines, patent boundary and support-capability coverage.

Next smallest step: complete DOCX typesetting only after the user accepts the v1.1 content as the report baseline; before any external publication, run a separate citation-by-citation source/figure/page audit.
