# S4｜俄罗斯—中国热管理科研能力比较与互补性判断（2026-12-01）

status: COMPARATIVE_SYNTHESIS_COMPLETE_WITH_BOUNDARIES / NO_PORTFOLIO_TRANSITION / S5_NEXT
baseline_head: 17fa90690dd5a81016d8a9a0c92a431a93707dd1
mode: PUBLIC_ONLY
authority: DERIVED_COMPARATIVE_ANALYSIS / CANONICAL_CLAIMS_UPDATED_FOR_ORDERED_WICK_EVIDENCE

## 1. Goal lock and comparison rule

承接 S1–S3。决策问题不是国家排名，而是：哪些具体俄罗斯团队拥有可证明的手机/紧凑电子热管理相关能力，且相较中国国内替代、全球替代和内部建设，仍提供可辩护的增量；如果没有增量，应保留、降级或拒绝。

比较对象：
- 俄罗斯具体机构/实验室与论文所证实的能力；
- 中国最强相关团队/器件研究，而不是平均水平；
- 必要的全球技术反例；
- 公司内部产品几何、热负载、遥测、制造与IP属于内部控制层；其实际成熟度在本公开研究中 UNKNOWN，不凭空评分。

统一证据等级：
- DEVICE_DIRECT：目标紧凑电子器件/超薄器件实物与测试；
- MECHANISM_DIRECT：物理机制和实验观测直接，但装置不是手机密封VC；
- MODEL_METHOD：模型/理论/数值方法；
- ORGANIZATION：人员、培养、设施或机构关系。
这些标签不是一个总分。不同热流、工质、厚度、姿态、热源面积、试验边界不能直接作性能排名。

## 2. Executive judgment

1. 中国在手机/紧凑电子相关超薄两相器件、毛细芯工程、薄型LHP和器件制造证据方面，公开基线明显更直接。例：0.39 mm UTVC；0.7 mm、3.95 g mobile mLHP；0.31/0.41 mm UTVC微膜吸液芯。
2. 俄罗斯较可信的互补残余不在“更薄VC/更高热流/更先进吸液芯”，而在少数团队的机理诊断与长期观察：ITP Lab1.3 的干斑/沸腾危机高时空分辨观测、可逆/不可逆干斑演化；MPEI 的长日历周期表面/毛细状态证据；ICM 的特定两相蒸发稳定性解析方法；ITP-Ural 的LHP工作边界经验。
3. 这些残余目前多数是实验室或方法层面的互补可能性，不是手机产品优势，也没有已验证的数据访问权或合作意愿。
4. 新发现的中国有序铜纤维吸液芯论文（索引显示2026-12-01）与MPEI 2026有序多孔吸液芯论文高度同题。中国论文报告CFD阻力系数、瞬态毛细模型、VOF和放大样品可视化基准；MPEI论文为CAD/解析模型且明确待原型验证。该对照强化MPEI ordered-wick HOLD。
5. 本轮没有足够证据改变正式组合：P1 Kutateladze remains PRIMARY_COLLABORATION_DIRECTION / STRATEGIC_CANDIDATE; P2 MPEI long-duration remains CONDITIONAL_RESERVE; TPU HOLD; MPEI ordered wick HOLD; ICM/TSU foundational modeling RESERVE/WATCH; Lab6.6 extreme film RESERVE; Ural LHP and aeroacoustic WATCH。

## 3. Eight capability dimensions

| 能力维度 | 俄罗斯已证实能力 | 中国/全球最强公开对照 | 相对判断与可互补残余 |
|---|---|---|---|
| 基础科学 | ICM 力学微分方程部门的精确解、稳定性与两相蒸发建模；TSU理论力学与热传递研究人员交叉 | HIT/中科院合作的三维蒸发/冷凝长波失稳模型；SJTU等多尺度孔隙与传热理论 | 两边均有强基础研究。俄罗斯特定方法组合值得用作交叉验证，但无国家整体优势证据 |
| 物理机理 | ITP Lab1.3 对干斑、沸腾危机和介电液体两相演化的高时空分辨观测；Lab6.6剪切液膜失稳 | 中国薄膜沸腾、微射流干涸抑制、UTVC微膜毛细稳定设计；直接面向器件的多种干涸控制 | 俄罗斯在实验室危机分类/干斑演化上有残余；中国在器件机理到设计控制的连接更直接 |
| 理论建模 | ICM部分不变精确基态、谱/稳定性边界；TSU PCM/通道瞬态CFD；MPEI有序芯解析模型 | 中国三维非线性液膜稳定性、孔隙尺度模型、经实验校验的毛细芯模型、手机相关UTVC模型 | 不存在俄方普遍模型优势。ICM可保留方法储备；MPEI有序芯模型暂不具验证优势 |
| 实验研究 | ITP高速度热像/光学、干斑U-Net分析、薄膜和沸腾实验；MPEI长期表面状态观察 | 中国0.39mm UTVC、超薄LHP、吸液芯制备/可视化及微膜UTVC原位观测 | 中国器件尺度验证更强；俄罗斯实验室诊断可补充失效机理真值，但装置边界不同 |
| 器件设计 | ICM平板热管/LTCC电子模块历史实验；MPEI/ITP热管和热虹吸工程知识 | 0.39mm UTVC、0.7mm移动mLHP、0.7mm柔性LHP等实物 | 中国在公开的移动/紧凑器件形态上更强。俄罗斯未证明手机级器件领先 |
| 工程制造 | TPU激光/润湿性处理；MPEI有序结构参数建模和增材制造概念；部分合作型热虹吸装置 | 中国复合网/纤维吸液芯、超薄VC制造、表面改性和移动设备器件原型 | 中国目标器件制造证据更直接。俄罗斯尚无工艺特定的真空、放气、密封兼容、良率优势证据 |
| 系统集成 | ICM历史LTCC嵌入平板热管；Lab6.6电子冷却IP/主动气液概念 | 中国手机/折叠终端相关薄型LHP与VC结构、芯片/电子设备集成 | 中国移动终端系统适配更直接。俄罗斯集成线可作拓扑/失效分析支持，非产品优势 |
| 科研生态 | NSU–ITP培养、TSU理论力学/热质传递人员交叉、ICM跨机构论文、TPU实验教学 | CAS研究所—高校培养、SJTU/HIT/高校实验室及企业/器件路线 | 双方均有成熟基础研究组织。俄罗斯特定组织路径可借鉴，但不是独占优势或合作收益的充分条件 |

## 4. Eight research directions: Russia–China residual matrix

| 方向 / 当前状态 | 俄罗斯具体残余 | 中国/全球反证或更强基线 | 真正可能的互补价值 | 本轮判断 |
|---|---|---|---|---|
| DIR-FAILURE-AWARE-UTVC / PRIMARY_COLLABORATION_DIRECTION (STRATEGIC_CANDIDATE) | Kutateladze Lab1.3：干斑时空演化、可逆/不可逆危机、介电液体高速度IR/光学诊断与U-Net定量 | 中国微膜UTVC在0.31/0.41 mm下报告7 W/cm²逆重力运行；国内有VC/毛细芯/微射流干涸控制与内部压力/温度真值路线 | 若俄方重复实验原始数据/状态标签提供超出内部压力温度、饱和状态和中国器件模型的额外信息，可成为机制真值层 | 保留P1，但只买“可验证的机理增量”，不买通用dryout模型或器件性能 |
| DIR-HEALTH-AWARE-UTVC / CONDITIONAL_RESERVE | MPEI 42个月日历运行后表面/毛细状态变化的长期观察 | 中国铜水VC氧足迹寿命预测：高温老化+XPS/EDS，报告R²=0.98、约8%预测误差；中国0.7mm mLHP有90°C 30天稳定性测试 | MPEI若有中间时间序列/重复样本/表面化学数据，可能补充长期非氧化或先兆机制 | P2保持储备；42个月终点不等于预测模型或手机寿命优势 |
| DIR-FOUNDATIONAL-MODELING-ENABLER / RESERVE | ICM精确解、两相蒸发稳定性和参数闭合；TSU模型方法 | HIT/中科院三维蒸发冷凝液膜稳定性；中国孔隙尺度模型与目标器件UTVC模型 | 在一个同边界子问题上提供可解释的中性稳定边界、缩减实验搜索或发现现有产品模型遗漏的转变 | RESERVE；通用解析/CFD不构成俄罗斯差异化 |
| DIR-EXTREME-FILM-RESERVE / RESERVE | Lab6.6气液剪切薄膜、极限狭缝、干斑/破裂与流型转换 | 中国极高CHF薄膜沸腾、受限沸腾、微射流抑制微通道干涸；物理机理并不完全同类 | 仅在气剪切机制可转成手机级封闭回路并计入气泵功耗、压降、噪声、分离器/冷凝器体积时有价值 | 高风险机理储备，不按高热流宣传升级 |
| DIR-LHP-KNOWLEDGE-RESERVE / WATCH | ITP-Ural长期LHP启动、工质/毛细芯兼容与工作边界经验；现有试件多为毫米级或更大 | 中国0.7mm、3.95g移动mLHP和0.7mm柔性LHP；中国双蒸发器超薄LHP | 俄方可能补充启动/失效边界与工质兼容模型，但必须证明对亚毫米拓扑有无可迁移性 | WATCH；中国形态更贴近移动终端 |
| DIR-AEROACOUSTIC-METHOD-RESERVE / WATCH | TsAGI/PNRPU声学诊断、测量与噪声控制方法 | 中国小型多叶片离心风机已有声学、近场压力、时间分辨SPIV和DMD实验；中国也有轴流风扇LES/FW-H | 只有对同一手机微型离心风扇/风道的诊断能改变设计，才有俄方增量 | WATCH；不支持俄罗斯声学国家优势 |
| DIR-MPEI-ORDERED-WICK-HOLD / HOLD | MPEI 2026 CAD/解析有序多孔芯模型；尚无原型验证 | 中国WUT团队2026有序铜纤维芯CFD+瞬态模型+VOF+可视化基准，另有2024铜逆蛋白石芯实验/模型 | 仅在MPEI提供独立、可复现的几何/制造/数据，且超出中国基线和OEM先例时重开 | HOLD强化；新证据未证明手机级或模型优势 |
| DIR-SURFACE-PROCESS-CHALLENGER / HOLD | TPU激光微结构、润湿性和耐久性工艺能力 | 中国已有激光/氧化/润湿性处理、0.39mm复合吸液芯及0.31/0.41mm微膜UTVC | 只有真空放气、污染、封装后润湿保持、良率或瞬态重润湿出现工艺特定优势时重开 | HOLD；通用激光/双亲水图案已非增量 |

## 5. Decision-critical paper comparisons

### 5.1 ITP Lab1.3: mechanism diagnostics, not device superiority
2025/2026公开研究报告将高速红外热像、LED反射成像与CNN/U-Net用于介电液体HFE-7100和Novec 649沸腾干斑的定量分析；可获得干斑密度、接触线长度、尺寸分布及危机前后动态。研究报告CHF附近存在双峰干斑面积分布，指向大尺度长寿命干区先于不可逆干斑形成。
- 这是MECHANISM_DIRECT证据。
- 试验使用透明蓝宝石加热面/开放液体沸腾，不是密封亚毫米铜水VC。
- 中国器件研究已具备超薄毛细芯/原位观察/干涸控制能力；本轮没有证明中国已有完全同样的Lab1.3危机标签数据，但也不能称其全球独有。
- P1的价值必须以重复原始数据、明确标签、同步时间序列和跨工况稳定性证明，并超过内部温度/压力真值与国内强基线。

### 5.2 MPEI ordered wick vs WUT ordered copper fiber
**MPEI 2026**（Bulayeva, Savchenkov, Savchenkova, DOI 10.30724/1998-9903-2026-28-4-193-205）：
- CAD参数化单元格 + Darcy/毛细压力/水力直径解析；
- 水50°C，报告Π≈0.63、Re≈89、Lmax 4.6–640 mm；
- 明确没有原型实验，未来研究需验证。
- 本轮对原始PDF做公式审计：印出的单元孔道体积相加在字面上超过立方单元体积；孔隙率定义/公式变量存在疑似混淆；理想润湿与后续cosθ=0.0071假设衔接不清。应视为需要作者澄清的可复现性问题，而非未经澄清就判论文无效。

**WUT相关作者组2026-12-01索引新论文**（Zhao, Wu, Liu, Li, Ming, DOI 10.1016/j.ijheatfluidflow.2026.110785）：
- 稳态CFD提取几何阻力系数，接入一维瞬态毛细上升模型；
- 使用瞬态VOF作目标尺度对照，并以可视化实验作基准；
- 报告方形/三角排列在上升速度和最终高度上的权衡；
- 明确说明放大实验样品不是微尺度结构的动态相似复制件。
WUT同一作者线2024铜逆蛋白石吸液芯论文（DOI 10.1016/j.ijthermalsci.2024.108986）报告模型与实验相对误差低于7.7%，并实制梯度结构。不同拓扑/不同论文不能视作同一实验重复。
**结论：**中国对照的验证链更完整，但尚未验证手机密封UTVC；MPEI模型不能凭解析形式被称为俄罗斯优势。MPEI HOLD继续。

### 5.3 MPEI long-duration reliability vs China copper-water lifetime method
中国2026铜水VC寿命论文（仓库既有规范来源 PAPER-CN-AGE-002）Guo et al., *Research on a rapid prediction method for the service life of copper-water vapour chambers*, Applied Thermal Engineering, DOI 10.1016/j.applthermaleng.2026.131067，报告150–200°C加速老化、XPS/EDS、氧含量与寿命关系，R²=0.98、预测误差约8%，目标是量产批次的快速寿命检测。当前本项目仅完成出版商摘要核查，样本量、误差/不确定度、独立留出验证及跨批次验证仍未审计。MPEI的42个月是实际日历运行/表面状态观察，二者不是相同样本/工质/器件，不能直接用数值比较。
- 中国在产品材料体系、寿命预测和生产QA链更完整。
- MPEI潜在残余是长期日历暴露和后验毛细状态，不是已证实的先兆预测器。
- P2只在获得时间序列、重复样本和化学/形貌数据，并显示超出氧化足迹的独立信息时才有合作价值。

### 5.4 ITP-Ural LHP vs China mobile LHP
俄罗斯公开的12 mm级蒸发器/数百瓦实验及长回路LHP经验，证明工作边界和系统设计积累；中国公开0.7mm/3.95g移动mLHP和0.7mm柔性LHP更接近终端形态。热阻、功率、热流密度和等效热导率不能跨装置直接排名。保留俄罗斯启动/工质/毛细失效知识的条件性互补，方向维持WATCH。

### 5.5 TsAGI aeroacoustics vs China small centrifugal fan
中国2024小型多叶片离心风机研究结合近/远场声学、压力波动、时间分辨立体PIV与DMD，直接分析小风机噪声源；2025小型电子冷却轴流风机LES/FW-H研究也分析正常/失速工况噪声来源。俄罗斯TsAGI/PNRPU方法与设施仍有价值，但没有同一手机微风扇上的匹配对照，故不宣称俄方优势。

## 6. Relative complementarity: who is worth preserving and why

按当前公开证据的“潜在增量”而不是大学排名排序：

1. **Kutateladze ITP Lab1.3 — highest residual candidate (P1).** 最有价值的可能输出是可复用的干斑/危机真值数据与标签，而非高热流器件。需先证明原始数据、重复性和可映射观测量。
2. **MPEI long-duration surface aging — conditional data reserve (P2).** 只有中间时序/重复样本/化学表征能补充中国氧化寿命方法时才值得重开。
3. **ICM differential mechanics — method reserve.** 精确解/稳定性边界可能有助于模型闭合，但需同一封闭VC子问题上的定量增量。
4. **Kutateladze Lab6.6 — high-risk mechanism/IP reserve.** 气剪切薄膜机理有特色，但手机闭环功耗、声学、体积和密封约束尚无解。
5. **ITP-Ural LHP — watch.** 工作边界知识可保留，手机尺度迁移尚未证明。
6. **TSU PCM/transient modeling — watch.** 主要是数值方法，必须与中国/内部相同脉冲、质量体积和完整再凝固基线比较。
7. **TsAGI/PNRPU aeroacoustics — watch.** 需在相同手机微型离心风扇和风道上显示增量。
8. **MPEI ordered wick / TPU surface process — hold.** 当前中国目标器件和验证基线更强，泛化概念不构成合作理由。

内部必须保留：手机热源/负载与几何、器件架构、工质和密封过程、产品遥测/健康估计、制造QA、整机验证标准、最终产品模型与前景IP。

## 7. Portfolio and ten-question regression

- Q01–Q04：S1–S3已组织机构/人员/方法证据；本轮强化中国比较基线和具体能力边界，但不是全俄机构普查或年度论文统计。
- Q05：八维对照表显示中国器件/制造/系统集成证据更直接；俄方残余集中在少数机制诊断/长周期/理论方法。
- Q06：手机迁移仍未通过实物资格验证；每个方向保留明确物理/封装/可靠性边界。
- Q07：未来可观察方向包括失效感知、长周期健康状态、薄型毛细结构动态权衡；不是产品路线承诺。
- Q08/Q09：只保留P1和条件P2的狭窄潜在增量；其他合作任务需先过同基线门槛，未授权外联。
- Q10：正式组合不变。Q01–Q10既有公共证据验收3项直接/7项有边界不变。

Classification: DIRECTION_COMPARATOR_STRENGTHENED / NO_DECISION_TRANSITION. No partner access, data rights, willingness, experiment or product validation is assumed.

## 8. S5 next: phone-transfer and system-value gate

下一阶段不再扩大国家机构清单，而是把存活的俄方残余映射到真实手机约束。建立统一矩阵：
- thermal source: SoC/PMIC/charging/RF/other;
- temporal workload: sustained / burst-idle / repeated burst / recovery;
- heat transport: source footprint, spreader path, interface and sink;
- package: thickness, footprint, mass, bend/shock, keep-out and assembly;
- fluid/device: fluid compatibility, capillary limit, orientation, startup, dryout/rewet, sealing and contamination;
- active route: pump/fan power, pressure drop, acoustics, condenser/separator volume;
- reliability: aging, corrosion, non-condensable gas, fill ratio, manufacturing variation;
- observability: which state can be measured in product and which exists only in lab.
No internal product values are inferred. Unknown product limits remain fields to be filled only with authorized data.

S5 acceptance: for each surviving direction, state whether it changes a design/validation decision under phone constraints; compare against strongest Chinese and internal alternatives; produce a bounded collaboration task only if the residual survives. Otherwise close with boundary and preserve no more than WATCH/RESERVE.
