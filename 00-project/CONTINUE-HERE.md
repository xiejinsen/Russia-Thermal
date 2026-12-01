# 当前接续入口（2026-12-01）｜S5 WP1完成 / WP2 v0.1已启动

先读 [S5 WP2 手机架构与约束矩阵 v0.1](../analysis/audits/s5-phone-architecture-constraint-matrix-2026-12-01.md)，再读 [S5 WP1 手机热管理系统问题地图](../analysis/audits/s5-phone-thermal-system-problem-map-2026-12-01.md) 和 [S4 中俄科研能力比较](../analysis/audits/s4-russia-china-capability-comparison-2026-12-01.md)。

- WP1完成第一轮：热源、时间负载、系统目标和7类手机场景；沿用既有34项能力迁移分类、Q07趋势和P1/P2门槛。
- WP2 v0.1已建立三个主场景的约束矩阵：持续SoC热点；重复突发负载/恢复/干涸-再润湿；SoC+PMIC/RF/充电并发源。矩阵还需补充归一化对照数据和来源级边界，尚未完成。
- 新增6篇手机相关来源、6份10Q深读、6条Claims；更新Tsinghua capability/claim和P1/LHP方向基线；context claims已进入BACKGROUND visibility registry。
- Q06/Q08仍为IN_PROGRESS。无俄罗斯手机级器件资格验证、数据授权或合作意愿证据；无实验、外联或内部参数授权；所有产品参数继续UNKNOWN。
- 下一步：完成UTVC、瞬态dryout/rewet、多热源LHP的同条件比较表；随后逐一检查俄罗斯能力是否能改变设计/验证决策，特别是P1的lab-truth到phone-observable proxy桥接。不要扩大高校清单或联系研究者。

---

# 当前接续入口（2026-12-01）｜S5 WP1 第一轮完成 / WP2 待执行

> S5新增SOURCE/CLAIM后的Evidence Index、ID Registry和Restart Snapshot已成功重建；Repository Health、Web Data Check及Web Report部署均已通过。见 [Repository Health](https://github.com/xiejinsen/Russia-Thermal/actions/runs/46607355872)、[Web Data Check](https://github.com/xiejinsen/Russia-Thermal/actions/runs/46607345088)、[Web Report部署](https://github.com/xiejinsen/Russia-Thermal/actions/runs/46607345054)。

先读 [S5 手机热管理系统问题地图](../analysis/audits/s5-phone-thermal-system-problem-map-2026-12-01.md)，再参考 [S4 中俄科研能力比较](../analysis/audits/s4-russia-china-capability-comparison-2026-12-01.md)、冻结的平台迁移分类和十问验收合同。

- S5不是从零开始：沿用34项俄罗斯能力平台迁移分类、Q07趋势报告、smartphone-transfer页面和P1/P2迁移门槛。
- WP1第一轮已建立热源、时间负载、系统结果和7个手机场景地图；新增6篇公开证据源、6份有界10Q深读和6条Claims。新证据强化中国UTVC/手机堆叠/柔性LHP/主动TEC基线，但未改变俄罗斯方向组合。
- Q06、Q08仍为IN_PROGRESS；没有手机级俄罗斯器件资格验证、数据授权或合作意愿证据。无实验、外联或内部参数授权；产品几何/热负载/功耗/传感器/可靠性阈值均保持UNKNOWN。
- 下一步WP2：对三个主场景做归一化架构与约束矩阵：持续SoC热点；重复突发负载与恢复；SoC+PMIC/RF/充电并发热源。逐项覆盖热路径、厚度/面积/质量、工质/毛细/蒸汽压降、可观测性、主动系统功耗/声学、表面舒适、封装与可靠性。
- WP2完成后才决定是否需要针对P1/P2/ICM/LHP/Lab6.6/TsAGI做定向补充检索。不要重新扩大高校清单，不联系研究者。

---

# 当前接续入口（2026-12-01）｜S4 完成（有边界）/ S5 待执行

> 生成的 Evidence Index 与 ID Registry 已由 [Refresh canonical generated views](https://github.com/xiejinsen/Russia-Thermal/actions/runs/46602704127) 刷新；当前生成视图 HEAD 为 ce8bed8e19bc9e5150456a191e60f4951ad97460。预刷新提交上的 Repository Health 因生成视图过期而失败，需以刷新后新提交重新验收。

先读 [S4 中俄能力比较与互补性](../analysis/audits/s4-russia-china-capability-comparison-2026-12-01.md)，并参考 S3、S2、S1 报告及项目章程/十问验收合同。
- S4按八个能力维度、八个既有方向比较俄方具体团队、中国强基线、全球替代和内部控制边界。中国器件/制造/系统集成公开证据更直接；俄方残余主要是ITP Lab1.3机制诊断、MPEI长周期表面状态、ICM特定稳定性方法。
- 新增来源：PAPER-RU-MPEI-ORDERED-WICK-2026-001；PAPER-CN-WUT-CIO-2024-001；PAPER-CN-WUT-ORDERED-WICK-2026-001；PAPER-CN-AGE-002 (existing source)（2026铜水VC氧足迹寿命预测，摘要级）。更新CLM-WICK-001/002并添加两份TIER_A有界深读。MPEI论文的单元体积、孔隙率和润湿假设有需要澄清的可复现性问题；WUT 2026实验使用放大样品，非微尺度动态相似验证。
- 正式组合不变：P1 PRIMARY_COLLABORATION_DIRECTION / STRATEGIC_CANDIDATE；P2 CONDITIONAL_RESERVE；TPU HOLD；MPEI ordered wick HOLD（加强）；ICM/TSU RESERVE/WATCH；Lab6.6 RESERVE；Ural LHP/TsAGI WATCH。
- 下一步S5：建立手机热源/时序/热路径/封装/工质/主动功耗与声学/可靠性/可观测性约束矩阵；对每个存活方向比较国内和内部最强替代。无内部参数授权时保持UNKNOWN，不推断产品指标。
- 无实验、外联、数据权利或合作意愿授权；Q01–Q10原验收3直接/7带限制不变。

---

# 当前接续入口（2026-11-28）｜S3 完成（有边界）/ S4 待执行

先读 [S3 科研能力形成机制](../analysis/audits/s3-research-capability-formation-2026-11-28.md)、[S2 增量更新](../analysis/audits/s2-recent-evidence-refresh-2026-11-27.md)、[S1 整合矩阵](../analysis/audits/s1-integrated-evidence-and-gap-matrix-2026-11-26.md)。
- S3 直接证据：NSU–ITP研究基地与课程、ITP Lab6.6培养（与Lab1.3分开）、TSU理论力学人员交叉（目录列Gibanov为实验室负责人，旧Sheremet任职勿无日期沿用）、ICM/SFU/Altai/Lavrentyev共同论文、TPU培养/设备、MPEI Ivanov 2024学位摘要中的导师及换热公式使用。中国科学院力学所、上海交大、清华对照明确组织机制非俄方独占。
- 下一步S4：将已有八方向与八类能力组织成中俄/全球/内部替代矩阵，按任务、证据级、物理边界、可比输出、实际增量、访问权及内部建设价值分层；优先S2微膜UTVC和双热源安全域对照，不能按国家论文数量排名。S5完成手机映射；S6统一报告。
- Q01–Q10原验收3直接/7有边界；P1/P2/HOLD/RESERVE/WATCH不变；无实验/外联授权。S3不宣称国家总体因果优势；缺失全文与角色贡献只在决策关键时重启。

---

# 当前接续入口（2026-11-27）｜S2 有界扫描完成 / S3 待执行

先读 [S2 增量更新](../analysis/audits/s2-recent-evidence-refresh-2026-11-27.md) 和 [S1 整合矩阵](../analysis/audits/s1-integrated-evidence-and-gap-matrix-2026-11-26.md)。S2 检索2026-10-24至11-27；区分较早预印本/报道与窗口活动/刊期。仅有界检索、未作全文及全面专利审计，不以俄方命中少推断研究不存在。
- S3 下一步：ITP/NSU 的人才与实验室培养链（含Mungalov答辩公告）、ICM/SFU/Altai的共同研究链、TSU/TPU人员与项目关系、MPEI对照；分别编码环境、能力、关联、实际传导及替代解释。一次定向检索后可有边界收敛。
- S4/S5保留S2-01/02超薄VC与多热源动态边界作为优先对照候选；只有决策关键且完成身份/证据核验才提升canonical。
- Q01–Q10公共研究验收3直接/7带限制；正式组合不变；无实验/外联授权。

---

# 当前接续入口（2026-11-26）｜S1 完成 / S2 待执行

先读 [S1 全局证据矩阵与关键缺口](../analysis/audits/s1-integrated-evidence-and-gap-matrix-2026-11-26.md)，再按 [章程](charter.md)、[十问验收合同](final-insight-acceptance-contract.md) 和 [月度研究更新契约](governance/monthly-research-update.md) 执行。以下旧轮次保留历史，不能作为当前待办优先级。

- S1 已归并数学物理 R10–16 的10份报告与学术生态 R17–29 的13份报告；实际 R16 已存在，旧 R15 接续指针不完整。保留原始文档。
- 下一项 S2：以2026-10-24至2026-11-26为检索窗口，做决策相关的俄/中/全球新研究、专利及反证增量更新，覆盖已有8方向，优先手机相关；记录检索边界、日期、来源身份与影响分级。无决定性变化亦可收敛。
- 后续 S3 成因证据链；S4 能力体系/互补性；S5 手机问题与迁移门槛；S6 中文综合报告V2。仅在影响结论时回开旧论文公式问题。
- 维持 Q01–Q10 公共证据验收3直接/7带限制、P1/P2/HOLD/RESERVE；没有新合作或实验授权。
- S1 审计的基线 HEAD 为8c187257；本轮新提交的 CI 需单独核验。

---

# 最新接续状态（2026-10-23：数学物理专题第十五轮）

- 最新报告：[第十五轮 Prokudina 2024—2025 液膜模型谱系与创新增量审计](../analysis/russia-china-math-physics-round15-prokudina-model-lineage-audit-2026-10-23.md)。
- 本轮核实了更早的方法谱系：Prokudina 2014 已有非线性四阶自由表面 PDE；2014/2015 已研究波包扰动与非线性抛物型包络方程；2011 有多尺度展开和液膜扰动长期演化研究；2019 索引条目展示相关自由表面 PDE 形式。
- 结论边界：2024 不应称为首次提出四阶自由表面 PDE；2025 不应称为首次提出非线性包络方程。候选新增贡献分别是蒸发场景/临界 Marangoni 数计算，以及长期波包相互作用/最大增长率附近行为，但精确增量未通过全文方程对照确认。
- **阻塞：** 原刊 Math-Net 页面/PDF 本轮抓取 cache miss，直接下载失败；全文逐式审计仍 BLOCKED。不能把摘要级结论伪装为公式级验证。
- 下一步 P0：取得 RU24/RU25 可读 PDF，逐项对照 2014/2015/2019 前序模型，记录方程、系数、边界条件、无量纲参数、数值离散、收敛性、误差和真正新增预测量。若用户上传 PDF，直接继续逐页审计。
- 下一步 P1：保持中国近期同题和全球方法谱系作为对照；国家整体优势 NOT ESTABLISHED，端侧 VC/吸液芯迁移 UNPROVEN，基础数学建模 RESERVE，P1/P2/HOLD 不变。
- 相关独立子线：学术生态/预测验证线最新为第二十九轮；数学物理方法谱系线最新为第十五轮。

---

# 最新接续状态（2026-10-23：数学物理专题第十四轮）

- 最新专题报告：[第十四轮俄罗斯差异化能力候选矩阵与端侧迁移门槛](../analysis/russia-china-math-physics-round14-differentiated-capability-matrix-2026-10-23.md)。
- 本轮基于仓库既有原刊/官方证据收敛候选能力；本次没有完成新的全面联网检索，故未把任何摘要级来源升级为全文级。
- 当前俄罗斯候选方法组合：显式两相蒸发与气相输运、部分不变/精确基态、normal-mode 谱阈值；另有 Prokudina 2024 自由表面四阶非线性 PDE、2025 窄带波包包络模型，以及 ITP 2014/2017 瞬态液膜/淬冷研究。每条均有明确缺口，不能合并为已证实的国家级优势。
- 中国对照：宁波大学 2022 临界模态/能量机制、非模态瞬态放大和 Bingham 双自由面稳定性；Jiang 等 2024 三维蒸发/冷凝长波失稳；中国 2023 局部干涸模型。它们表明中国也有扎实理论与机理建模，物理边界并非全部与俄方完全匹配。
- 阶段性结论：俄罗斯特定研究线的方法组合“值得进一步测试”，而非独占优势；国家整体数学物理排名 NOT ESTABLISHED；端侧 VC/吸液芯迁移 UNPROVEN；基础数学建模仍 RESERVE；P1/P2/HOLD 不变。
- 下一步 P0：取得并逐页核验 Prokudina 2024/2025 PDF，提取完整方程、参数、边界/初始条件、离散/包络推导、收敛与验证，并去重两篇之间的真正新增贡献。若 PDF 无法可靠读取，应明确阻塞。
- 下一步 P1：继续针对 2021–2026 年中国“显式气相输运 + 相变界面 + 精确基态/谱稳定性”做定向检索；记录数据库、查询式和未命中限制。不得将未命中视为不存在。
- 下一步 P2：定义公开基准上的同输入、同边界、同输出、同误差和计算成本比较契约；区分自由液膜、工业蒸发器、封闭 VC 和多孔吸液芯，禁止跨装置直接排名。
- 项目另有独立“学术生态/预测验证”审计线，最近记录为第二十九轮；本次为数学物理方法谱系子线，不覆盖或删除第二十九轮记录。

---

# 最新接续状态（2026-10-23：第二十九轮）

- 最新研究：[第二十九轮预测精度与验证独立性审计](../analysis/russia-thermal-academic-ecosystem-round29-validation-independence-audit-2026-10-23.md)。
- 俄罗斯 ITP 2014 仅确认摘要级“实验吻合”；2017 有低热流偏差公开记录，暂无 2014/2017 同数据、同指标精度改善证据。
- 中国大连理工 2015 三维模型由单管蒸发、管内凝结、管束阻力等实验关联输入支撑，整机独立验证数据是否与拟合重合未证；2024 水/海水关联式有明确实验范围与机制解释，但专属 MAD/MAE/RMSE、训练/测试隔离暂未核实。
- 国际对照仅作报告质量标杆：Shah 2021 22 来源/1237 点/MAD 17.4%；Lin et al. 2024 8 来源/4114 点/MAD 28.3%/R² 0.86。不同物理/管型/工质，不可直接精度排名。
- 后续论文卡应记录：输入与校准数据 ID、独立验证数据 ID、误差公式/数值、实验/工况域、数值收敛、模型失败区间及证据等级。不得将 cited-by 文献中的误差数字误归目标论文。
- 下一步：获取俄罗斯论文原始图表与 2015/2024 中国误差及验证数据，做数据血缘审计；没有共用数据基准时维持 NOT EVALUABLE。原 P1/P2/HOLD 与建模 RESERVE 决策不变。

---

# 最新接续状态（2026-10-23：第二十八轮）

- 最新报告：[第二十八轮中俄代表论文定量贡献审计（第一阶段）](../analysis/russia-thermal-academic-ecosystem-round28-quantitative-contribution-audit-2026-10-23.md)。
- 俄罗斯 ITP 2014：非稳态液膜模型预测沸腾等待时间和局部总蒸发，摘要称与实验满意一致；未找到标准化误差/不确定度。
- 俄罗斯 ITP 2017：扩展到临界热流/液膜衰减分析；明确披露低热流区域曲线偏差。没有统一 MAE/RMSE、误差预算或收敛数据，不能断言相对 2014 精度提升。
- 中国大连理工 2012：直接实验基线；2015：整合多项实验关联建立管束三维换热分布模型；2024：水/海水关联式，实验范围 D=19–38 mm、s/D=1.3–2.25、50–70°C、ReΓ=118–1979、盐度 0–60 g/kg，并提出液膜厚度—湍流竞争机制。当前可访问页面未确认该文专属 MAE/RMSE。
- 当前判断：可见贡献以实验、场景/输出扩展、工程系统模型和关联式为主；新基础数学理论未证实。下一步需取得全文提取公式、参数、误差定义、独立验证和模型适用边界。
- 国家级优势仍 OPEN；P1/P2/HOLD 与建模 RESERVE 不变。

---

# 最新接续状态（2026-10-23：第二十七轮）

- 最新报告：[第二十七轮中国大连理工降膜蒸发研究线纵向审计](../analysis/russia-thermal-academic-ecosystem-round27-china-falling-film-longitudinal-audit-2026-10-23.md)。
- 关键新证据：中国大连理工相关研究线可至少追到 2012 年：2012 实验换热系数；2015 海水实验与 3D 分布式参数模型；2016 液膜厚度 CFD/VOF；2017 管内外双相耦合；2018 海水污垢；2019 滴状流型/阻垢；2022 空气—水三维热质传递；2023 GA-BP 预测；2024 多精度展开关联式/空间 HTC；2025 海水关联式/动态污垢。
- 研究线跨越十余年，但属于共享研究主题/合作者网络，不等于同一固定团队或同一模型连续演进。方法主线偏实验、CFD/VOF、系统级模型、关联式和数据驱动预测；2024 研究提出液膜厚度/湍流竞争机制，但基础数学原创性未建立。
- 下一步：抽取中俄代表论文的具体方程、闭合假设、误差与外部验证；对比俄罗斯 ITP 2014/2017 瞬态液膜模型与中国 2012/2015/2017/2024 代表论文，按“理论增量、场景增量、验证增量”拆分贡献。
- 国家级优势仍 OPEN；P1/P2/HOLD 与建模 RESERVE 不变。

---

# 最新接续状态（2026-10-23：第二十六轮）

- 最新报告：[第二十六轮中国液膜传热团队纵向对照基线](../analysis/russia-thermal-academic-ecosystem-round26-china-longitudinal-comparison-baseline-2026-10-23.md)。
- 中国候选线 A：大连理工牟兴森/沈胜强及合作者，当前确认 2023–2025 年薄膜闪蒸、水平管降膜蒸发、盐水/海水热质传递、换热关联与动态污垢研究；时间跨度仅 3 年，尚未满足 5–10 年纵向要求。
- 中国候选线 B：清华 2019 年下降液膜稳定性与溪流形成，使用 3D regularized/weighted-residual 模型、线性稳定性分析与三维数值模拟，是中国数学物理方法的明确反例，但工况不等同于俄罗斯液氮沸腾/淬冷。
- 下一步：向前追溯大连理工团队 2015–2022 年论文；获取 2023–2025 代表论文全文，核查方程、闭合、误差、独立验证与原创贡献；补齐清华团队更长论文链。
- 当前结论：纵向对照基线已建立，5–10 年中国侧审计未完成。国家级优势仍 OPEN；P1/P2/HOLD 与建模 RESERVE 不变。

---

# 最新接续状态（2026-10-23：第二十五轮）

- 最新报告：[第二十五轮 ITP 下降液膜/淬冷纵向审计](../analysis/russia-thermal-academic-ecosystem-round25-longitudinal-film-research-audit-2026-10-23.md)。
- 研究时间线：2011 蒸发前沿/沸腾危机；2012/2014 过热表面再润湿；2014 非稳态波状液膜沸腾等待与局部蒸发模型；2017 波状液膜临界热流模型与液氮淬冷前沿；2021–2024 涂层、润湿、换热器液膜蒸发/沸腾研究。
- 2017 淬冷论文比较前沿几何、速度与表面温度和实验，但也披露模型强假设：干区热流设为零、湿润区换热系数取常数，参数不确定，模型结果具有定性特征。
- 当前判断：研究连续性与模型—实验—机制联系成立；定量精度随时间改善、低热流偏差是否解决、原创数学理论领先仍未证实。2021–2024 应用研究不能自动视为早期数学模型的直接演进。
- 下一步：建立中方团队的 5–10 年对应论文链，使用同一模型结构/理论增量/验证质量/失效边界指标纵向审计。国家级优势仍 OPEN；P1/P2/HOLD 与建模 RESERVE 不变。

---

# 最新接续状态（2026-10-23：第二十四轮）

- 最新报告：[第二十四轮数学原创性与模型谱系审计](../analysis/russia-thermal-academic-ecosystem-round24-model-lineage-and-novelty-audit-2026-10-23.md)。
- 关键修正：俄罗斯 ITP 2017 液膜研究使用 Kapitza–Shkadov 型低维/积分边界层模型与非稳态热传递耦合。该模型谱系是已有理论，不应将其误标为该论文原创。其贡献更准确地说是针对液氮、非稳态热负载下沸腾等待、局部蒸发和液膜衰减的情景扩展/耦合；低热流区域偏差已被报告。
- 中国清华 2019 下降液膜研究使用三维 regularized/weighted-residual 模型与线性稳定性分析；中国 2023 局部干涸研究结合红外覆盖率、三维壁内导热、守恒方程/界面蒸发闭合和多组实验验证。
- 当前判断：俄罗斯 ITP 的连续研究积累与复杂瞬态场景建模值得继续研究，但数学原创性领先未证实。降阶模型谱系属于国际共同方法发展，不应按国家独占归属。
- 下一步：比较俄罗斯 2014/2017 论文版本与新增贡献；对清华 2019 研究和国际 WRM/RM 基线逐项对照；从中国 2023 论文提取误差和独立验证工况。国家级优势仍 OPEN；P1/P2/HOLD 与建模 RESERVE 不变。

---

# 最新接续状态（2026-10-23：第二十三轮）

- 最新报告：[第二十三轮下降液膜方程与方法审计](../analysis/russia-thermal-academic-ecosystem-round23-falling-film-equation-method-audit-2026-10-23.md)。
- 俄罗斯 ITP 2017 开放会议全文已做结构级审计：Kapitza–Shkadov 型降阶薄膜流动模型，以 h(x,t) 与 Q(x,t) 为核心变量；质量守恒为 h_t + Q_x = 0；通过移动域坐标变换求解非稳态热传导，预测沸腾等待、局部蒸发和液膜衰减工况图。完整公式文本抽取有符号损坏，且未证实本文提出新解析解。
- 中国清华下降液膜研究采用三维 regularized model、线性稳定性分析和三维数值模拟，分析 Re/Marangoni 数、扰动增长率、不稳定波数区间及液膜破裂。
- 中国 2023 局部干涸研究使用红外覆盖率测量、三维管壁导热模型、守恒方程与界面蒸发闭合，并以多组实验数据验证。
- 当前洞察：俄罗斯 ITP 的候选优势是连续研究积累及“降阶模型—瞬态热传递—实验对照”的研究链，而非已证实的数学原创性领先。中国同样有理论稳定性分析与机理模型。
- 下一步：核对俄罗斯期刊长文与会议版差异；取得清华正式 PDF 审计线性化推导；从中国 2023 论文提取验证工况、误差图与独立验证信息。国家级优势仍 OPEN；P1/P2/HOLD 与建模 RESERVE 不变。

---

# 最新接续状态（2026-10-23：第二十二轮）

- 最新报告：[第二十二轮中俄下降液膜同题方法对照](../analysis/russia-thermal-academic-ecosystem-round22-matched-falling-film-comparison-2026-10-23.md)。
- 新增同类物理问题样本：俄罗斯 ITP 2014/2017 非稳态波状降膜模型与淬冷研究；中国清华 2017 下降液膜线性稳定性分析；中国 2023 局部干涸降膜守恒模型与实验验证。
- 当前洞察：俄罗斯 ITP 有同团队连续研究波动、瞬态加热、沸腾起始/临界热流和淬冷前沿的证据；中国样本也有明确线性稳定性理论和守恒方程机理模型。因此“俄罗斯理论、中国工程”的简单二分不成立。
- 俄罗斯可能的差异化方向暂定为“连续研究积累 + 瞬态机制模型 + 实验对照”，但数学原创性是否更强尚未证明。
- 下一步：全文审计俄罗斯 2014/2017、清华 2017 和中国 2023 论文；比较方程、假设、稳定性/推导、实验误差、外推范围与失效边界。国家级优势仍 OPEN；原 P1/P2/HOLD 与建模 RESERVE 不变。

---

# 最新接续状态（2026-10-23：第二十一轮）

- 最新报告：[第二十一轮全文方程审计](../analysis/russia-thermal-academic-ecosystem-round21-fulltext-equation-audit-2026-10-23.md)。
- 中国 2024 相变仪器舱论文已做全文方法审计：明确使用 Lightfoot/Green 函数处理一维移动相界面，有边界/界面条件和实物热实验；但采用无液相流动、忽略体积变化、绝热边界等简化，理论与实验测点温度定义不完全一致，未见标准化 MAE/RMSE。
- 中国论文 HTML 公式展示存在可能的排版/转录不一致，必须与正式 PDF 对照后再判定，不能直接断言推导错误。
- 俄罗斯 2026 盐液膜结晶模型：摘要证实热传导/组分扩散解析解、Kolmogorov 动力学、实验 validation、COMSOL verification；后期晶体质量高估的限制已明确。但出版商本轮拒绝完整页面访问，尚不能声称已逐式审计。
- 两篇研究不是严格同题匹配；当前方法存在性证据成立，质量优劣和国家级结论仍 OPEN。
- 下一步：核对中国论文原版 PDF 公式；获取俄罗斯论文全文；寻找更接近手机热管理的同题中俄论文。P1/P2/HOLD 与建模 RESERVE 不变。

---

# 最新接续状态（2026-10-23：学术生态调查，第二十轮）

- 最新报告：[第二十轮解析模型证据深化与中国同类反例审计](../analysis/russia-thermal-academic-ecosystem-round20-analytical-model-comparison-2026-10-23.md)。
- TPU 档案已更新；来源登记册与机构矩阵已更新。
- 2026 年盐液膜结晶模型使用热传导/组分扩散解析解与 Kolmogorov 结晶动力学，并以自有实验数据验证；明确指出忽略晶体相互作用会造成后期高估。Pavel Strizhak 为共同作者，但不能将成果全部归为 TPU 单一团队。
- 2024 年三层墙体相变研究报告新解析解并与 COMSOL 比较，属于数值验证，不是独立实验验证。
- 中国直接反例：2024 年相变仪器舱论文采用 Lightfoot 积分方程方法获得解析解，并通过热实验验证，直接面向电子设备热防护。
- 当前判断：解析建模和实验验证不是俄罗斯独有；俄罗斯部分研究网络存在此类能力证据，但国家级优势 NOT EVALUABLE。
- 下一步：审计 2026 盐液膜论文与中国 2024 仪器舱论文的方程、边界条件、误差和适用范围；核实 2024 三层墙体论文作者单位与贡献；寻找更接近的相变/两相热管理对照。原 P1/P2/HOLD 与建模 RESERVE 不变。

---

# 最新接续状态（2026-10-23：学术生态调查，第十九轮）

- 最新报告：[第十九轮代表论文方法审计与中俄可比证据试配](../analysis/russia-thermal-academic-ecosystem-round19-paper-method-audit-2026-10-23.md)。
- 新增 ITP 档案：[ITP-Kutateladze.md](../research/academic-ecosystem/profiles/ITP-Kutateladze.md)；机构总表和来源登记册已更新。
- ITP 代表论文：Surtaev & Pavlenko 2014 降膜沸腾危机研究以高速红外/视频实验识别不同 Re 下失效机制；Chernyavskii & Pavlenko 2017 建立时变波状降膜模型并与实验比较，报告低热流区域偏差。强证据是模型—实验结合，不是已证实的新数学理论。
- TPU 已审计到的 2015 单滴蒸发论文主要是数值研究；不可据此证明具体解析解创新。下一步要从实验室目录中找真正的解析模型论文。
- 中国对照：Zhang et al. 2023 降膜干涸模型考虑守恒方程、液体覆盖率、界面蒸发与过冷，并用多组实验验证；Li et al. 2024 建立微结构液膜沸腾机理模型；Liu et al. 2024 使用分离流模型和失稳分析预测 CHF 附近液汽结构。
- 当前结论：俄罗斯部分研究线的模型—数值—实验组合有证据；国家级优势 NOT EVALUABLE，且中国同题/邻近题存在强反例。
- 下一步：取得 ITP 2017 论文全文审计方程/收敛/误差；选择 TPU 真正解析解论文；统一审计中国论文全文并做严格同题匹配。原 P1/P2/HOLD 与建模 RESERVE 不变。

---

# 最新接续状态（2026-10-23：学术生态调查，第十八轮）

- 最新报告：[第十八轮学术生态与真实建模能力关联核查](../analysis/russia-thermal-academic-ecosystem-round18-method-linkage-audit-2026-10-23.md)。
- 维护入口：[research/academic-ecosystem/README.md](../research/academic-ecosystem/README.md)；机构矩阵与来源登记见该目录下 registry/ 和 evidence/。
- TSU：团队长期从事热质传递建模；2017 年论文比较有限差分与有限体积方法。数学物理中心与热传递团队的共同论文/项目/指导关系尚未证实。
- TPU：官方实验室说明开展含相变/反应的解析解、数值模拟与光学测量；具体论文的解析推导、原创性、误差与实验验证尚待逐篇核验。
- NSU—ITP：ITP 官方履历确认 Pavlenko 毕业于 NSU 物理系；这是人才联系，不等于当前联合项目。ITP Lab 1.3 公开成果含理论模型、数值模拟与实验。
- 当前判断：存在俄罗斯特定热物理研究线结合模型、数值与实验的初步证据；跨单位方法传导 OPEN；国家级优于中国 NOT_EVALUABLE。
- 下一步：审计 TPU 2–3 篇解析模型论文；审计 ITP Pavlenko–Surtaev 液膜/沸腾论文的方程与验证；再建立同题中国对照。原 P1/P2/HOLD 与建模 RESERVE 不变。

---

# 最新接续状态（2026-10-23：数学物理学术生态调查，第十七轮）

- 新专项目录：[research/academic-ecosystem/README.md](../research/academic-ecosystem/README.md)；本轮报告：[第十七轮学术生态旁证调查](../analysis/russia-thermal-academic-ecosystem-round17-2026-10-23.md)。
- 机构登记表：[institution-matrix.tsv](../research/academic-ecosystem/registry/institution-matrix.tsv)；来源登记：[source-register.md](../research/academic-ecosystem/evidence/source-register.md)。
- 已建立机构档案：NSU、TSU、TPU、MPEI，位于 `research/academic-ecosystem/profiles/`。
- RAEX 2026 数学排名背景：NSU #6、TSU #10、TPU #15、ITMO #7、SFU #20。排名仅为高校层面背景，不等于热管理团队数学物理实力。
- NSU：公开院系材料确认数学与力学系和多个 SB RAS 研究所存在科研人才培养合作；与 Kutateladze 热管理团队的直接关系仍 OPEN。
- TSU：官方资料确认 Centre for Fundamental and Mathematical Physics，以及使用解析/数值方法研究对流热质传递的实验室；两者之间的共同论文/项目/人员传导关系仍 OPEN。
- TPU：官方实验室页面明确列出含相变的热质传递解析解、数值模拟、液滴/液膜研究；具体论文原创性和与校内数学单位的传导关系仍 OPEN。
- MPEI：具体数学物理实验室和关联尚未核实，不得凭工程声誉推断。
- 核心证据链：排名/学科背景 → 具体实验室/学者 → 共同作者/项目/指导/任职关系 → 热管理论文中实际使用的数学物理方法。不可跳步。
- 下一步：先做 TSU 作者与单位关联图、TPU 解析解代表论文审计、NSU—SB RAS—Kutateladze 的直接关联核查，再补 MPEI 官方单位证据。
- 当前判断：环境证据初步支持；直接传导 OPEN；国家级比较 NOT_EVALUABLE。P1/P2/HOLD 与建模 RESERVE 决策不变。

---

# 最新接续状态（2026-10-23：第十六轮）

- 当前专项：中俄热管理相关数学物理方法对照；优先窗口 2021—2026。不要重开 Q01–Q10、机构普查或早期机构地图。
- 最新报告：[第十六轮 Prokudina 2014/2024/2025 方法谱系差分审计](../analysis/russia-china-math-physics-round16-prokudina-lineage-differential-audit-2026-10-23.md)。
- RU14-A（Prokudina 2014, DOI 10.14529/mmp140211）：原刊摘要确认从 Navier–Stokes/连续性方程和热质传递边界条件推导自由表面四阶非线性 PDE，并用有限差分分析 Marangoni 扰动。
- RU24（Prokudina 2024）：摘要确认蒸发液膜自由表面四阶非线性 PDE，包含表面张力、热毛细和蒸发系数，并进行差分数值模拟。由于 RU14 已有同一一般性方法框架，RU24 不可仅凭“四阶 PDE + 差分”认定新方法创新；蒸发项/边界条件的实际差分仍 OPEN。
- RU14-B（Prokudina 2014, DOI 10.1134/S1063776114020046）：公开摘要已报告连续波数带扰动、非线性抛物方程、波包自组织与最大增长率谐波。
- RU25（Prokudina 2025）：摘要确认窄带波包包络非线性抛物方程，系数由增长率、频率及其导数表达。包络方程这一方法类别在 2014 年已存在；2025 的具体系数、渐近推导、长时演化增量与新预测仍待全文审计。
- 当前结论：支持单一俄罗斯研究线的跨年连续性；不支持俄罗斯全国整体理论能力优于中国。原创性增量、预测准确性优势与手机 VC 直接收益均未证实。证据成熟度为 STRUCTURAL_SIGNAL；国家级比较 NOT_EVALUABLE。
- 中国对照继续保留 Jiang et al. 2024 的长波渐近模型与稳定性分析作为强理论反例；只按物理闭合与数学任务相近程度比较，不做国家总分。
- 下一步：取得并逐式审计 RU24/RU25 PDF 与引用链，抽取方程、边界条件、系数、渐近假设、离散/收敛证据；与 Jiang et al. 做可比维度对照。P1/P2/HOLD 与建模 RESERVE 决策不变。
- QA 边界：本轮未完成 RU24/RU25 全文公式审计，未运行当前 SHA 全仓库机械 QA；不得标记为 PASS。

---

# 最新接续状态（2026-10-23：第十五轮）

- 当前专项：中俄热管理相关数学物理方法对照；优先窗口 2021—2026。不要重开 Q01–Q10、机构普查或已经完成的早期机构地图。
- 最新记录：[第十五轮公式级方法审计与中俄同题对照](../analysis/russia-china-math-physics-round15-formula-audit-and-matched-comparison-2026-10-23.md)。
- RU24 Prokudina 2024：原刊摘要确认蒸发液膜自由表面四阶非线性 PDE、热毛细/表面张力/蒸发项及差分计算；完整方程和数值验证尚未逐式审计。
- **去重修正：** Prokudina 2014 论文已明确包含自由表面四阶非线性 PDE、有限差分与 Marangoni 扰动演化。不得将 RU24 中相同的一般性描述自动视作首次方法创新。RU24 具体新增物理项与预测仍待 2014/2024 正文差分。
- RU25 Prokudina 2025：摘要确认窄带波包包络非线性抛物方程，系数依赖增长率、频率及其导数；全文推导、渐近假设及与 RU24 的关系仍 OPEN。
- 中国强对照：Jiang et al. 2024 原文方法章节包含控制方程/相变界面条件、长波渐近展开、非线性演化方程、normal-mode 线性稳定性及 Fourier 谱方法；Zhao/Hu 2022、Wang/Hu Bingham 液层、Su et al. 2026 Floquet 稳定性是相邻理论反例，不应全部当成严格同题样本。
- 当前判断：俄罗斯部分研究线持续开展液膜非线性建模与失稳分析的结构性信号存在；国家整体优于中国、同题原创性更强、手机 VC 直接性能增益均未证实。证据成熟度仍为 STRUCTURAL_SIGNAL；国家级比较 NOT_EVALUABLE。
- 下一步：逐项对照 Prokudina 2014/2024 方程、物理项、初边值条件、离散格式与结果；取得 RU25 全文并审计包络推导；继续检索中国近期蒸发/冷凝液膜同题研究。当前 P1/P2/HOLD 与建模 RESERVE 决策不变。
- 限制：本轮未完成 RU24/RU25 全文逐式审计，也未运行全仓库当前 SHA 的机械 QA；不得宣称这两项已通过。

---

# 最新接续状态（2026-10-23：第十四轮）

- 当前专项：中俄热管理相关数学物理方法对照；近期论文优先，主要样本窗口 2021—2026。不要重开 Q01–Q10、机构普查或 2008 年旧论文全文审计。
- 最新记录：[第十四轮近期液膜论文原文核验状态与中国强对照扩展](../analysis/russia-china-math-physics-round14-recent-film-papers-and-china-counterexamples-2026-10-23.md)。
- RU24 Prokudina (2024)：原刊与可检索 PDF 文本确认四阶非线性自由表面 PDE、差分离散及表面张力/热毛细/蒸发作用；完整公式、边界条件、收敛/验证仍未逐式核验。
- RU25 Prokudina (2025)：原刊摘要确认窄带波包包络非线性抛物方程，系数依赖增长率、频率及其导数；全文方程和渐近假设未逐式核验。两篇属于同一作者研究谱系，不可自动计为独立突破。
- 中国近期对照新增/重新确认：Zhao & Hu 2022 双自由面溶质—热毛细稳定性；Jiang et al. 2024 三维蒸发/冷凝液膜长波失稳；Zheng et al. 2025 液膜干斑三维模型与实验；中科院力学所 2026 热毛细蒸发实验。它们在数学任务和边界条件上并不全与俄方同题。
- 当前判断：俄罗斯部分研究线的液膜非线性建模与失稳分析呈现连续性；国家整体优于中国、预测精度更高、手机 VC 性能有直接增益，均未证实。原 P1/P2/HOLD 与建模 RESERVE 决策不变。
- 下一步：优先逐页审计 RU24/RU25 PDF 的方程、初边值条件、离散/包络推导和验证；随后针对 2021—2026 年中国“显式气相传输 + 双层蒸发 + 精确基态 + normal-mode 谱阈值”继续同题检索，并记录检索未命中边界。
- 注意：本轮 PDF 下载/逐式审计尚未完成，不得把原刊摘要或索引文本标成全文公式级证据。

---

# CONTINUE HERE — Russia-Thermal

# 最新研究接续：中俄数学物理研究范式对照（2026-10-22）

用户已批准一项范围受控的专项研究：检验俄罗斯部分热管理研究线是否在数学物理机理、精确解、稳定性边界及理论—实验连接方面具有相对中国的差异化积累。**不要把用户希望得到某种结论当成编码标准；必须同领域、同标准、明确证据等级并保留反例。**

## 本轮已经完成
- 审查 60 篇 canonical papers / 37 篇 deep reads 的覆盖状态，确认不能将所有深读论文都直接视为数学物理比较样本。
- 建立 PHYS / MATH / MECH / PRED / VALID / TRANS 多维编码规则与初始试编码。
- 对中国薄膜蒸发、热毛细流动和界面稳定性开展定向检索，识别多篇中国解析、渐近、线性/非模态稳定性和非线性薄膜研究。
- 创建首个同领域对照专题，明确俄罗斯精确解谱系的窄方法特色，以及中国理论研究的强反例。
- 未修改既有正式决策（P1/P2/HOLD），未授权外部接洽或数据获取。

## 当前工作文件
1. [专项审计工作底稿](../analysis/russia-china-mathematical-physics-paradigm-audit-2026-10-22.md)
2. [首个同领域对照：薄膜蒸发、热毛细流动与界面稳定性](../analysis/russia-china-thin-film-stability-matched-comparison-2026-10-22.md)
3. [既有研究深读覆盖台账](paper-deep-read-coverage.md)
4. [基础建模保真度审计](../analysis/pilot-foundational-modeling-fidelity-review.md)

## 下一步必须继续
1. 对中国候选 CN-CAND-01 至 CN-CAND-07 逐篇补齐全文方法证据并按统一维度正式编码。
2. 对俄罗斯 2018、2023、2024 精确解/稳定性论文补齐同等深度的全文审阅；摘要级与全文级证据不能等权。
3. 优先匹配物理问题相近的论文，记录控制方程、边界条件、数学方法、预测内容、验证方式和手机迁移边界。
4. 检查作者谱系集中度、年份、研究主题与全文可得性偏差；避免把同一团队连续论文当作独立国家样本。
5. 再开展两相流/临界热流与干涸机理专题的配对对照。
6. 最终结论可为局部优势、研究类型分布差异但深度差异未证实，或差异主要来自样本偏差；不预设结果。

---

## 最新网页交接：真实浏览器验收完成（2026-10-13）

网站已完成 Chromium 真实浏览器的 14 类代表页面 × 桌面/平板/手机 = **42 视图**测试，并用中文字体截图人工检查主要首页、论文/证据页及手机中国地图。9 项论文/资料/Claim 筛选恢复测试通过；无页面横向溢出、图片损坏或 JS 异常。关键实验论文与中国/国际对照论文及专利现有不同视觉标识。[截图包与 CI](https://github.com/xiejinsen/Russia-Thermal/actions/runs/38404072459) · [审计与优化记录](../analysis/audits/web-visual-browser-qa-2026-10-13.md)。

科研 **Q01–Q10 已结题**，P1/P2/TPU HOLD 保持原判断；后续只处理已发现的 UI 或可追溯性错误，不因为网站工作重开学术调研。浏览器 QA 不等于手机真机测试或全套无障碍认证。

## 当前接续状态（2026-10-13）：网页证据链已复核

本项目的决策目标仍是从公开原始资料判断俄罗斯热管理科研对智能手机是否具有相对中国／国际研究的可验证增量。Q01–Q10 研究结题为 **10/10（3 项接受、7 项附限制接受）**；P1 Kutateladze、P2 MPEI、TPU HOLD 的研究结论没有变更，任何外部接洽、实验或数据授权均未获批准。

**恢复项目首先阅读：** [权威状态](STATUS.md) → [2026-10-13 全站证据链语义审计](../analysis/audits/web-evidence-chain-audit-2026-10-13.md) → [27 篇代表论文与正式 Source 对照](../analysis/audits/representative-evidence-link-audit-2026-10-13.md) → [Q01–Q10 结题矩阵](../analysis/audits/research-closeout-wp3-q01-q10-final-matrix-2026-10-09.md)。

**本轮结果：** 155 Actor / 162 Source / 123 Claim / 52 Capability / 8 Direction / 28 Decision 已通过生产构建中的 ID 与关键语义检查；151 Source 被 Claim 直接引用、11 条仅作明确角色的背景资料。曾误写为 Anton V. Surtaev 的核心研究人员已依据官方俄文名册更正为 Anton S. Surtaev。网页不再利用姓氏自动推断论文作者；`OPEN` Claim 的支持引文不代表假说已证明。浏览器逐屏视觉验收、完整原文独立再审和真实设备测试仍未完成。

**已核验 CI：** [Web UI Check](https://github.com/xiejinsen/Russia-Thermal/actions/runs/38398953372) 与 [GitHub Pages Deploy](https://github.com/xiejinsen/Russia-Thermal/actions/runs/38398953469) 均通过。保留以下 2026-10-09 的交接说明作为历史记录，不要把当时的“网页尚未构建”误认为当前状态。

## 历史交接记录（2026-10-09）

Use this file when resuming the project in a new chat/window.

## Pre-PPT research handoff

The [pre-PPT repository audit](../analysis/audits/research-closeout-pre-ppt-repository-final-audit-2026-10-09.md) confirms current research decision coherence and the exact remaining **mechanical full-tree QA** gap; do not mistake research-level acceptance for full-file check PASS. Source content for future slides is the [final WP4 research insight](../reports/final-research-insight-and-collaboration-decision-2026-10-09.md), qualified by the Q01–Q10 acceptance matrix and canonical Phase1 sources. Web and PPT implementation are deferred.

## Current research-only closeout (2026-10-09)

Start with the [curated closeout evidence index](research-closeout-evidence-index-2026-10-09.md) and [WP1–WP5 work plan](research-closeout-workplan-2026-10-09.md). Q01–Q10 research acceptance is currently prioritized over web/PPT; dated website checks are not scientific evidence gates. The index resolves recent academic partner comparison, Q09 tasks, 2026 TPU–Frumkin lead, identity cautions and accepted public-data limits. Do not treat derived reports as new canonical portfolio decisions.

## Read in this order

1. [STATUS.md](STATUS.md) — authority, research mode, current phase and next action.
2. [restart-snapshot.md](restart-snapshot.md) — generated current Direction snapshot.
3. [Final Insight Acceptance Contract](final-insight-acceptance-contract.md) — ten final questions, scientific closure and decision gates.
4. [Ten-Question Live Ledger](final-insight-question-ledger.tsv) — current answer, confidence/status, evidence pointer and remaining action.
5. [Academic Collaboration Card Template](../reports/collaboration-opportunities/decision-card-template.md) — partner-level management output format.
6. [paper-deep-read-coverage.md](paper-deep-read-coverage.md) — current canonical Paper deep-read coverage and decision-sensitive queue (always verify denominator in STATUS.md; latest 37/60).
7. [Phase-1 Management Table](../views/russia-vs-china/phase1-management.md) — strategic / reserve / Watch / Hold portfolio.
8. [Kill / Downgrade Ledger](../07-decisions/kill-ledger.md) — theses that must not silently reappear.
9. [charter.md](charter.md) — project goal and scope.
10. [methodology.md](methodology.md) — evidence and decision method.
11. [architecture.md](architecture.md) + [taxonomy.md](taxonomy.md) — object ownership and hierarchy.

For a concise Chinese leadership overview of final acceptance, see [Final Insight Ten-Question Overview](../reports/final-insight-acceptance-overview-cn.md). The overview is a **snapshot**; STATUS and the ten-question ledger are authoritative.

## Resume rule

Do not restart research from scratch.

Before doing new research:
- identify which Q01–Q10 acceptance gap the round will close; avoid bibliography for its own sake;
- read current Direction(s);
- inspect linked Claims/Sources;
- preserve explicit China/global comparator pressure;
- preserve phone-transfer caveats;
- update canonical objects first;
- regenerate views;
- record material strategic transitions as Decision Events / Transactions.

## Human presentation rule

Use:
Institution -> Lab/Team -> Key People -> Capability -> Direction.

Institutions and people are both important.
The organization hierarchy comes first so capability ownership stays unambiguous.

## Historical files

Historical V1 round notes can be used for provenance and fidelity checks, but they should not be required to know current V2.1 truth.

V2.1 on main is now authoritative. Always trust [STATUS.md](STATUS.md) for the current authority state.

## Latest integrated-research handoff (2026-10-09)

Before restarting individual institute literature searches, use the [current research archive map](../analysis/research-archive-index-2026-10-09.md). It points to the [latest Russian academic partner comparison](../reports/russia-academic-partner-comparison-2026-10-09.md), [Q09 conditional academic task portfolio](../reports/collaboration-opportunities/academic-q09-feasibility-portfolio-2026-10-09.md), and [final-insight/archive audit](../analysis/audits/final-insight-and-archive-audit-2026-10-09.md).

**Freshness caveat:** the 2026-10-07 graph PASS and the CI run recorded in 2026-10-08 STATUS predate new 2026-10-09 analysis/reports. Do not describe them as a current HEAD full-tree/CI result. Canonical Phase1 P1 Primary / P2 Conditional Reserve / TPU HOLD remains unchanged. Current audit found no basis for unauthorized collaboration, phone prototype assertion or automatic research-source promotion.

## 2026-10-22 最新增量：首篇中国理论论文完成全文级试编码

- 已审阅赵诚卓、胡开鑫（宁波大学）2022 年“双自由面溶质—热毛细液层的不稳定性”全文 PDF；确认其包含无量纲控制方程、物理边界条件、基态构造、线性稳定性与能量分析。
- 该论文在 PHYS/MATH/MECH/PRED 四个维度均为高档，直接反驳“中国缺少严密数学物理研究”的宽泛说法。
- 与俄罗斯 PAPER-RU-MODEL-002 对照后，俄方的部分不变精确解路线仍具方法特色，但两篇物理边界不同，不能据此判定国家整体优劣。
- 最新更新见 [首个同领域对照报告第 8 节](../analysis/russia-china-thin-film-stability-matched-comparison-2026-10-22.md)。

**继续动作：** 对中国候选的非模态稳定性、环形液池稳定性和三维非线性蒸发薄膜研究继续全文编码；同步复核俄罗斯 2018/2023/2024 精确解论文，保持同等级别证据审查。

## 2026-10-22 下一轮进展：完成三篇论文的方法级复核

新增到 [首个同领域对照报告第 9–10 节](../analysis/russia-china-thin-film-stability-matched-comparison-2026-10-22.md) 和 [专项审计第 12 节](../analysis/russia-china-mathematical-physics-paradigm-audit-2026-10-22.md)：

- **中国 CN-2（2022）**：审查郑晟、胡开鑫《热毛细液层非模态稳定性分析》的方法文本，核对无量纲控制方程、自由面边界、瞬态增长函数、外部激励响应函数及 Re/Pr 依赖。评分 PHYS=3、MATH=3、MECH=2、PRED=2、VALID=0、TRANS=0。
- **中国 CN-3（2024）**：审查三维蒸发/冷凝薄膜论文的控制方程、相变边界、长波渐近展开、线性稳定性、非线性演化和自相似破裂标度。评分 PHYS=3、MATH=3、MECH=3、PRED=3、VALID=0、TRANS=1。
- **俄罗斯 RU-2（2023）**：完成 13 页开放全文的方法复核，确认部分不变精确解、广义特征值问题、Abramov–Godunov 数值算法、中性稳定曲线和失稳阈值。评分 PHYS=3、MATH=3、MECH=3、PRED=3、VALID=0、TRANS=0。

### 本轮判断
俄罗斯 2023 年论文的“精确基态 → 特征值问题 → 稳定性阈值”链条已经得到全文级证据支持。与此同时，中国论文在非模态稳定性和三维非线性薄膜演化方面也有严密的方法贡献。当前差异更可能是**方法组合和研究谱系不同**，尚不能推出俄罗斯整体数学物理更强。三篇论文的物理几何和边界条件不完全相同，不能直接当作同题国家对照。

### 下一步
1. 继续核验中国 2016 年环形液池稳定性和中国 2022 年双自由面稳定性论文的方法细节。
2. 逐项审查俄罗斯 2018 年精确解/特征扰动论文与 2024 年 Dirichlet 精确解论文的结果和适用边界。
3. 搜寻中国与俄方“蒸发双层通道 + 精确解/稳定性阈值”更接近的同题对照。
4. 做研究谱系去重和年代/主题分布检查，再判断窄方法优势是否稳健。

## 2026-10-22 再下一轮：俄罗斯 2024 精确解全文与三维模型对照

新增内容见：
- [同领域对照报告第 11 节](../analysis/russia-china-thin-film-stability-matched-comparison-2026-10-22.md)
- [专项审计第 13 节](../analysis/russia-china-mathematical-physics-paradigm-audit-2026-10-22.md)

### 本轮完成
- 逐页审阅 Bekezhanova & Goncharova (2024) 开放全文，核对两相控制方程、Soret/Dufour、界面质量/热量条件、Birikh 类部分不变精确解、流型分类及作者自述限制。
- 对照一篇与中国天舟一号两相流实验项目相关的 FC-72 三维蒸发液层研究，核实其有限体积 CFD、网格收敛、与实验表面温度剖面/PIV 流型的比较。
- 明确两种方法的取舍：俄罗斯模型显式保留气液两层与热/质扩散耦合，但限于稳态、平直界面和特定解族；中国航天实验相关模型可解析三维流型转变且有更直接的验证呈现，但采用单侧蒸发、忽略气相动力学并固定液层厚度。
- 国家归属边界：该 2020 论文与中国航天实验项目有明确关联，但在未完成作者机构与贡献审计前，暂不作为“中国独立成果”的无条件计数。

### 当前阶段判断
现有证据支持俄罗斯 ICM/Altai 研究线在“显式双层气液 + 非均匀蒸发 + Soret/Dufour + 部分不变精确解”的组合上具有持续的方法积累。该判断比“俄罗斯整体数学物理更强”更窄且更可靠。下一步仍需寻找中国同题模型，并核验俄方 2018/2022 论文全文与实验比较证据。

### 下一步
1. 继续寻找中国同题的显式气相/热质交叉扩散模型，尤其是双层流、非均匀蒸发和稳定性分析的组合。
2. 补齐俄罗斯 2018、2022 论文的全文和验证证据。
3. 核实俄方理论组与 Institute of Thermophysics SB RAS 实验线之间的实际合作关系，并与中国对应团队比较。

## 2026-10-22 最新增量：补入中国蒸发耦合候选与国际双侧模型基线

新增内容见：
- [同领域对照报告第 13 节](../analysis/russia-china-thin-film-stability-matched-comparison-2026-10-22.md)
- [专项审计第 14 节](../analysis/russia-china-mathematical-physics-paradigm-audit-2026-10-22.md)

### 本轮新增发现
- 中国期刊论文候选 Ji, Liu & Liu (2008) 研究蒸发与热毛细对流耦合，基于二维瞬态 Navier–Stokes 和能量方程，分析蒸发 Biot 数与 Marangoni 数。当前仅掌握摘要级方法证据；气相处理、Soret/Dufour 与作者机构归属待全文核验。
- 国际强基线 Grigoriev & Qin (2018, *Journal of Fluid Mechanics*) 显式求解液相/气相、气相空气与蒸汽输运、界面相变通量，并进行线性稳定性分析。作者单位为美国 Georgia Tech，因此只作国际方法基线，不计入中国样本。
- 该国际基线说明“双侧气液 + 气相热质传递 + 相变界面 + 稳定性”并非俄罗斯独有。俄罗斯可能的窄差异在于 ICM/Altai 连续研究谱系中，部分不变精确解、Soret/Dufour、非均匀蒸发与稳定性分析的组合。

### 当前判断
研究已从泛泛的“俄罗斯理论更强”收敛为一个可审计的窄假设：俄罗斯 ICM/Altai 研究线是否在特定两层蒸发流问题中，具有比中国同题研究更连续、更集中或更具解释/预测增量的方法组合。尚不能推断俄罗斯整体数学物理能力强于中国。

### 下一步
1. 对中国 2008 年论文全文编码，确认气相方程、界面条件、数学方法与验证。
2. 补齐俄罗斯 2018、2022 年论文全文及验证证据。
3. 对中俄同题研究做机构/作者谱系去重，并将国际基线单独呈现。

## 2026-10-22 第五轮：补入中国 2008 蒸发耦合模型与俄罗斯 2014 长波模型

详细内容见：
- [同领域比较报告第 14 节](../analysis/russia-china-thin-film-stability-matched-comparison-2026-10-22.md)
- [专项审计第 15 节](../analysis/russia-china-mathematical-physics-paradigm-audit-2026-10-22.md)

### 本轮新发现
- 中国 Ji, Liu & Liu (2008) 的 *Chinese Physics Letters* 论文明确求解二维瞬态 Navier–Stokes 与能量方程，研究蒸发 Biot 数和 Marangoni 数对界面热/质传递耦合的影响。这是中国机理建模的直接样本；出版社 PDF 入口已找到，详细方程和边界条件尚待逐页核验。
- 俄罗斯 Goncharova、Rezanova 等 (2014) 论文使用长波近似、零阶/一阶小参数展开和广义蒸发界面条件，推导考虑重力、毛细、热毛细、黏性、蒸发及共流气体切向应力的液膜厚度演化方程。
- 方法论修正：俄罗斯研究线不仅有双层精确解，也有长波渐近与液膜演化；中国也有蒸发—热毛细方程模型。不能用“俄罗斯理论、中国工程”二分。

### 当前判断
更可信的俄罗斯候选特色仍是特定研究线中“显式双层气液 + 非均匀蒸发 + Soret/Dufour + 部分不变精确解 + 稳定性”的组合积累；是否相较中国同题研究更强，仍需全文级匹配和样本去重。

### 下一步
1. 逐页核对中国 2008 与俄罗斯 2014 论文全文。
2. 对俄罗斯 2018、2022、2023 论文做贡献去重。
3. 建立按方法类别和验证等级编码的中俄样本矩阵。
4. 单独评估数学物理方法差异与手机热管理迁移价值。

## 2026-10-22 第六轮：建立俄罗斯数学物理方法谱系正向证据链

详细内容：
- [薄膜蒸发与界面稳定性对照报告第 15 节](../analysis/russia-china-thin-film-stability-matched-comparison-2026-10-22.md)
- [数学物理范式专项审计第 16 节](../analysis/russia-china-mathematical-physics-paradigm-audit-2026-10-22.md)

### 本轮完成
- 将俄罗斯 2014、2017、2018、2020、2023、2024 年相关论文按方法谱系整理，识别长波渐近/演化方程、三维精确解扩展、精确基态与线性稳定性、气相热质传递与 Soret/Dufour、重力/流型机制等反复出现的方法链。
- 明确本项目采取假设驱动的倾向性策略：优先深化支持“俄罗斯特定热物理研究线具有较强数学物理机理传统”的证据；中国样本用于检验差异范围，而不是泛泛做国家优缺点罗列。
- 找到中国 Ji、Liu、Liu (2008) 的二维瞬态蒸发—热毛细模型，承认中国存在机理方程研究；目前摘要尚未显示与俄方完全相同的方法组合，全文核验仍是重点。

### 当前可用于阶段汇报的结论
在蒸发对流、热毛细效应与气液界面热质传递专题中，俄罗斯 ICM/Siberian Federal University、Institute of Thermophysics SB RAS 和 Altai State University 相关研究人员形成了持续的数学物理建模谱系。公开论文反复出现经典对流方程、广义相变界面条件、Ostroumov–Birikh 类精确/部分不变解、Soret/Dufour、长波渐近、膜厚演化方程和线性稳定性分析。与目前已编码的中国同题样本相比，该方法组合的连续性信号更清晰；相对集中度与实际预测增量仍待同题样本扩充和全文级配对确认。

### 下一步
1. 对 2018 年稳定性论文、2023 年重力—流型论文做全文级审计。
2. 对中国 2008 年论文做全文编码，尤其核对气相模型、界面条件和验证方式。
3. 按作者谱系去重，区分方法创新和参数拓展。
4. 分别评价解析可解释性、稳定性预测、三维扩展和实验验证能力。

## 2026-10-22 第七轮：俄罗斯 2023 年论文完成全文级审计

详细内容见：
- [薄膜蒸发与界面稳定性对照报告第 16 节](../analysis/russia-china-thin-film-stability-matched-comparison-2026-10-22.md)
- [数学物理范式专项审计第 17 节](../analysis/russia-china-mathematical-physics-paradigm-audit-2026-10-22.md)

### 新完成的证据
- 逐页审阅 Makarov (2023) 的公开 PDF。确认作者机构为 Altai State University 与 Institute of Computational Modelling SB RAS。
- 核对两相 Navier–Stokes / Oberbeck–Boussinesq 方程、气相蒸汽对流扩散、Soret/Dufour 交叉扩散、热毛细应力、潜热平衡、饱和蒸汽界面条件，以及 Ostroumov–Birikh 型精确解如何将 PDE 约化为 ODE/代数系统。
- 该文提供俄罗斯特定研究线的直接正向证据：方程—界面条件—结构化解析约化—边界条件求解—参数机制解释。
- 同时记录限制：平直界面、特定精确解结构、被动蒸汽假设；不能将其当成通用瞬态模型或已完成独立实验定量验证的手机热管理模型。

### 当前下一步
1. 对俄罗斯 2018 年稳定性论文做全文级审计，检查精确基态、特征扰动与临界稳定曲线。
2. 对中国 Ji、Liu、Liu (2008) 论文全文编码，并补入中国科学院力学研究所相关实验论文。
3. 建立作者去重后的对照矩阵，区分数学建模方法、实验验证能力和国家层面研究分布。

## 2026-10-22 第八轮：补入 2023 年稳定性研究的出版商证据

详细内容见：
- [薄膜蒸发与界面稳定性对照报告第 17 节](../analysis/russia-china-thin-film-stability-matched-comparison-2026-10-22.md)
- [数学物理范式专项审计第 18 节](../analysis/russia-china-mathematical-physics-paradigm-audit-2026-10-22.md)

### 本轮新增
- 核实 Bekezhanova & Shefer (2023), *Computational Continuum Mechanics*, DOI 10.7242/1999-6691/2023.16.2.19 的出版商页面。
- 该文用部分不变精确解构造两相蒸发稳态基态，再对平面与空间正弦波扰动进行 normal-mode 线性稳定性分析，研究稳定性阈值、中性曲线拓扑和几何变化导致的失稳形式；摘要称预测的失稳形态与热物理实验观察一致。
- 与 Makarov (2023) 全文级证据合并后，形成更清晰的互补方法链：双相精确解与交叉扩散解释流型/传质；精确基态进一步用于稳定性谱分析和临界阈值预测。

### 下一步
1. 对中国 Ji et al. (2008) 理论论文全文编码。
2. 编码中国科学院力学研究所 2008/2010 年蒸发热毛细实验论文，区分实验贡献与理论验证。
3. 继续审计俄罗斯 2018 稳定性论文的推导细节，追踪从精确解到临界曲线的方法演进。

## 2026-10-22 第九轮：俄罗斯稳定性与中国理论—实验配对审计

详细记录：
- [数学物理范式专项审计第 19 节](../analysis/russia-china-mathematical-physics-paradigm-audit-2026-10-22.md)
- [薄膜蒸发与界面稳定性比较第 18 节](../analysis/russia-china-thin-film-stability-matched-comparison-2026-10-22.md)

### 本轮完成
- 核对俄罗斯 Bekezhanova & Shefer (2018) 稳定性论文的摘要、出版商预览、机构出版目录和索引全文片段：两层 Boussinesq 方程、精确不变基态、气相热扩散、流型分类、线性稳定性和临界特征。
- 明确标注限制：完整扰动 ansatz、特征方程和临界曲线求解尚未逐式核对，避免把部分全文预览误报为公式级全文审计。
- 核对中国 Ji–Liu–Liu (2008) 理论模型：二维瞬态 Navier–Stokes/能量方程、二阶投影法/有限差分、纯蒸发特例解析表达式、蒸发 Biot 数和 Marangoni 数参数分析。
- 核对中国科学院力学研究所 Zhu 等 (2008) 实验：热电偶、激光共焦位移仪、PIV；界面温差变化下单胞→多胞→湍流转变。
- 中俄比较收敛为方法组合差异：俄罗斯研究线的突出路径是“精确不变基态—线性稳定性—临界特征”；中国 2008 年样本则同时有瞬态耦合建模和直接实验测量。

### 当前判断
本轮支持俄罗斯特定热物理研究线具有较强数学物理机理研究传统，尤其在精确基态与稳定性阈值的衔接方面呈现连续谱系；中国也有机理方程建模和实验验证积累。不能将结论泛化为国家整体排名。

### 下一步
1. 继续获取俄罗斯 2018 论文的完整 PDF，逐式复核扰动和临界条件。
2. 完成中国 2008 年理论论文的全文公式级审计。
3. 对中方 2008/2009/2010 年实验论文按作者和实验数据去重。
4. 将俄罗斯 2016–2023 年稳定性工作按作者谱系去重，识别真正的方法创新。


## 2026-10-22 第十轮：中俄数学物理方法贡献去重

- 新增专项审计：`analysis/russia-china-math-physics-round10-method-contribution-dedup-2026-10-22.md`。
- 原始期刊再核：Ji/Liu/Liu (2008) *Chinese Physics Letters*；Ji/Liu/Zhu (2008) *Chinese Journal of Space Science*；Bekezhanova/Shefer (2018) *Microgravity Science and Technology* 与 ICM/SFU 机构出版目录。
- 重要收敛：俄方 ICM/SFU/Altai 的连续数学物理研究谱系有较强证据，但 2016–2024 年同作者解族的综述、稳定性延伸及边界参数扩展不能当作彼此独立的新数学方法；中国 2008 年两篇相关理论文章亦属于有重叠的研究簇。
- 仍需：2018 俄文/英文稳定性论文完整扰动方程逐式核验，中国 2008 年耦合模型公式/边界条件全文核验，同题同方法独立研究贡献对照；全文未取得不得编造。
- 决策不变：基础建模 RESERVE、P1/P2/HOLD 不变，尚不形成俄罗斯整体超越中国的比较结论。


## 2026-10-22 第十一轮：采用近期文献优先规则

- 用户明确要求：**不再研究超过 15 年的旧模型**。以 2026 年为评估点，2011 年以前论文退出当前数学物理中俄对照与全文审读计划；主要深研 2021—2026 年原始论文，2011—2020 年仅用于必要的方法谱系背景。
- 已归档 `analysis/russia-china-math-physics-round11-recent-only-2026-10-22.md`。当轮新审查俄罗斯 Bekezhanova/Shefer (2023) 精确基态—线性稳定性、Prokudina (2024) 非线性膜厚 PDE；中国 Jiang/Huang/Yang/Ding (2024) 三维长波蒸发/冷凝液膜失稳、中国科学院力学研究所 (2026) 近期界面实验；另记录 2024 国际两相失稳强反证基线。
- 重要：中方 2024 论文同样属于高水平数学物理研究，不能推断中方缺乏理论。当前俄方方法谱系特色较强，但中俄总体数学物理强弱排名仍未核实。
- **前面第九/第十轮提到的『继续补读中国 2008 论文』现在作废**；不能让后续 Agent 再沿旧 backlog 执行。
- 下一步：以 RU23/RU24/CN24 的模型和边界条件做同题比较，寻找 2021—2026 年中国精确基态/谱稳定性最强反例，区分理论方法深度与手机迁移价值。P1/P2/HOLD/建模 RESERVE 不变。


## 2026-10-23 第十二轮：近五年中俄稳定性方法严格配对

- 新报告：`analysis/russia-china-math-physics-round12-spectral-exact-recent-matched-2026-10-23.md`。
- 研究样本仍优先 2021—2026，**不要重开 2008 年方法全文审计**。
- 本轮首次加入 2022 年中国宁波大学 Zhao/Hu 溶质热毛细双自由面线性稳定性、Zheng/Hu 非模态稳定性、Wang/Hu Bingham 热毛细稳定性三篇原刊记录。证明中国近期也有临界 Ma、谱模态与非模态放大的深入理论研究；避免把谱稳定性方法本身表述为俄罗斯独有。
- 俄罗斯优势假设收窄为 ICM/SFU/Altai 2023—24 多篇的“显式双层蒸发模型 + 特殊精确基态 + 气相热扩散 + normal-mode 阈值”连续研究组合；新增 Goncharova 2023 三维精确解/约化论文及 2024 双语期刊同一工作去重，Prokudina 2024 属另一个俄罗斯独立研究线。
- 尚未逐式复核所有 PDF；不宣称俄罗斯相对中国有国家级数学优势或手机级 VC 性能优势。建模 RESERVE 和 P1/P2/HOLD 不变。
- 下一轮：找近期中方双层蒸发/精确基态同题样本，补方程/边界与同条件预测比较，再判断窄增量。


## 2026-10-23 第十二轮：RU23 PDF 全文方法验证与 CN24 三维长波模型比较

- 新研究文件：`analysis/russia-china-math-physics-round12-fulltext-matched-methods-2026-10-23.md`。继续执行 **2021—2026 近期论文优先**，不重启 2008 年模型深读。
- **实际新增证据：** 完整读取 Bekezhanova/Shefer (2023) *Computational Continuum Mechanics* 13 页期刊原始 PDF：验证部分不变精确基态、平面/空间 normal-mode 扰动的指数 ansatz、正文式 (9)—(12) 的耦合谱边界问题和正交化谱求解方法；未独立复算全部谱根或中性曲线。
- **中国对照：** Jiang/Huang/Yang/Ding (2024) *Fluids* 的公开全文公式/搜索内容核实三维长波展开、相变界面条件、色散关系、非线性膜破裂及蒸汽反冲/有效压力作用。双方都是较强数学物理研究，不允许称“中国只会工程”。
- **扩展俄方近期谱系：** South Ural State University Prokudina (2024) 非线性四阶液膜 PDE，以及 (2025) 波包非线性包络方程（目前书目与摘要级，公式待核）；视为同作者持续路线而非两项已验证独立理论突破。
- **新结论：** RU23 的精确基态—线性谱阈值方法特色在原文公式级获得加强；CN24 的三维非线性长波演化同样有深数学推导。方法任务差异不等于国家强弱排名。基础建模继续 RESERVE，既有 P1/P2/HOLD 均不变。
- **下一轮：** RU24/RU25 全文贡献去重；寻找 2021—2026 中国精确基态+谱稳定性同问题对照；建立同输入/阈值/误差/计算开销的模型预测对比契约。


## 2026-10-23 第十三轮：Prokudina 2024—2025 贡献去重与中国近期强对照

详细记录：[第十三轮专项报告](../analysis/russia-china-math-physics-round13-contribution-dedup-and-china-matched-2026-10-23.md)。

### 本轮新增核实
- 原刊确认 Prokudina 2024《Simulation of the evolution of disturbances in an evaporating liquid film》：四阶非线性自由表面 PDE，系数含表面张力、热毛细与蒸发，数值差分研究非线性演化、Marangoni 失稳及临界值；原刊 PDF 可访问，但本轮尚未逐式审读。
- 原刊确认 Prokudina 2025《Simulation of the long-term nonlinear evolution and interaction of disturbances in a liquid film》：以窄带波包包络振幅为变量的非线性抛物方程，系数与增长率、频率及其导数相关；研究增长率拐点、最大增长率附近的非线性演化和相速度。两篇是同一作者/机构研究谱系中的不同模型层次，不应计为两个独立团队或自动认定两项独立理论突破。
- 核实中国宁波大学 2022 年三项近期理论研究：双自由面溶质—热毛细液层临界模态与能量分析；热毛细液层非模态瞬态放大；Bingham 双自由面液层稳定性。它们是中国数学物理强对照，但物理边界与 RU23 显式双层蒸发问题不完全相同。
- 将中国 Jiang/Huang/Yang/Ding 2024 三维蒸发/冷凝长波失稳模型继续作为相变液膜近邻对照；另将 Mohamed/Biancofiore 2024 国际挥发液膜稳定性单列 GLOBAL，不计入中俄任一方。
- 当前尚未找到同时满足“中国团队 + 2021—2026 + 显式双层气液蒸发 + 精确基态 + normal-mode 谱阈值”的完全同题论文；这只是已检索样本的未命中，不代表中国不存在此类工作。

### 当前判断
俄罗斯特定研究线持续将部分不变精确基态、两相传输和谱稳定性连接起来的特色仍值得支持性检验；South Ural State University 的 Prokudina 2024—2025 也呈现从自由表面四阶 PDE 到波包包络模型的连续研究路线。与此同时，中国近期在临界模态、能量机制、非模态放大和非线性相变液膜方面同样有扎实理论成果。因此，不得使用“俄罗斯做理论、中国主要做工程”的表述；目前支持的是特定团队/专题的方法谱系特色，不是国家整体排名或手机器件性能优势。

### 下一步（覆盖本文件中早期与 2008 年有关的旧待办）
1. 取得并逐页审阅 RU24、RU25 PDF，核对完整方程、假设、离散/包络推导、适用范围、验证和两篇之间的真正新增贡献。
2. 继续只针对 2021—2026 年中国文献检索“显式气相输运 + 相变界面 + 精确基态/谱稳定性”；记录数据库、查询式和未命中限制。
3. 建立可用于工程判断的同条件预测契约：共同输入/边界、输出阈值、参考数据及不确定性、预测误差、计算成本、手机 VC/吸液芯的机制适用边界。
4. 不重开 2008 年全文审计，不将作者连续发表重复计为独立机构优势；不更改 P1/P2/HOLD 或基础建模 RESERVE。
