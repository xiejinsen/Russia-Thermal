# S5-WP1｜手机热管理系统问题地图与科研能力迁移起点（2026-12-01）

status: WP1_FIRST_PASS_COMPLETE / WP2_ARCHITECTURE_AND_CONSTRAINT_MATRIX_NEXT / S5_OPEN
mode: PUBLIC_ONLY
authority: DERIVED_SYSTEM_PROBLEM_MAP / NO_PORTFOLIO_TRANSITION
target: SMARTPHONE_PRIMARY / FOLDABLE_SECONDARY / TABLET_WEARABLE_ADJACENT
baseline_head: b7224e86ce38cb97d963e32f16d97ab82f4c1c05

## 0. Why S5 starts here

S1–S4 have already established a Russia-first capability atlas, China/global counterexamples, eight capability dimensions and eight research directions. The repository also already contains:
- frozen platform-transfer taxonomy v1.0;
- platform-transfer categorization for 34 Russian capabilities;
- Q07 2027–2029 trend synthesis;
- smartphone-transfer web page;
- P1 Kutateladze public-data stop gate and P2 MPEI reliability pilot.

Therefore S5 must not repeat a generic phone-thermal overview or recategorize all capabilities. Its missing decision work is to map a **specific phone operating scenario -> source and time profile -> thermal path -> binding product constraint -> physical failure/control point -> Russian evidence -> strongest China/global/internal alternative -> transfer gate**.

North-star remains the approved final-insight question:
Which Russia-based academic capabilities add a specific and defensible increment over strongest China/domestic and global alternatives, and what exact research should be pursued, reserved or rejected?

## 1. Goal lock and scope

### In scope
- Smartphone thermal system, with foldable smartphone as a secondary form-factor stress case.
- Passive hardware: graphite/solid spreaders, UTVC/VC, heat pipes/LHP, wick/interface/surface engineering, PCM as an enabling route.
- Active hardware: fan/forced air, TEC, pumped or gas-liquid two-phase routes, only when complete system overhead is counted.
- Enabling mechanism/model/diagnostics where they change a phone design or validation decision.
- Software/system thermal management: limited scan only; no exhaustive OS/DVFS/compiler/runtime research.

### Out of scope
- Treating public academic prototype as a commercial handset or production qualification.
- Reconstructing confidential product dimensions, heat maps, thermal budgets or sensor data.
- Choosing a phone architecture or setting internal acceptance limits without authorized product inputs.
- Reopening frozen P1/P2/TPU decisions without a new decision event.
- Treating a laboratory heat-flux number, effective conductivity or single temperature delta as a universal ranking.

### Evidence labels
- DEVICE_DIRECT: complete target-platform device or representative stack explicitly tested.
- DEVICE_PROTOTYPE: sealed/assembled thermal device tested, but not integrated into a complete handset.
- MECHANISM_DIRECT: physical state measured in a relevant laboratory rig.
- MODEL_METHOD: analytical/numerical model or design method.
- ADJACENT: other compact electronics / wearable / laptop / externally supported system.
- UNKNOWN: evidence not publicly verified.

These are evidence-directness labels, not one overall score. Capability maturity and evidence confidence remain separate.

## 2. New evidence added in this S5 opening pass

| Source ID | Direct contribution | Evidence boundary |
|---|---|---|
| PAPER-CN-UTVC-MICROMEMBRANE-2026-001 | 0.31/0.41 mm UTVC; micromembrane quasi-enclosed wick; 7 W/cm² anti-gravity device result; in-situ observation/model/simulation | DEVICE_PROTOTYPE, not full handset |
| PAPER-GLOBAL-SMARTPHONE-UTVC-DISPLAY-2026-001 | UTVC vs graphite measured in a smartphone-display stack under constant and transient laser heating | DEVICE_DIRECT stack, not native phone workload; abstract-only numeric data |
| PAPER-GLOBAL-SMARTPHONE-BATTERY-HEAT-2026-001 | Smartphone LCO-graphite cell heat separated into reversible/irreversible components; C-rate, temperature and aging dependence | battery-cell experiment, not phone thermal-stack integration |
| PAPER-GLOBAL-SMARTPHONE-THERMAL-EXPERIENCE-2026-001 | Surface temperature at ten front/rear/frame landmarks across slate and two foldable form factors and video scenarios | study-specific user-response thresholds, not regulatory limits |
| PAPER-CN-FLEX-LHP-2026-001 | 0.7 mm flexible LHP; performance under 90° bend | wearable/foldable prototype, no hinge-cycle qualification |
| PAPER-CN-SMARTPHONE-ITEC-2025-001 | Smartphone demo with integrated water-cooled TEC; ~16°C backside reduction in the tested setup | external water loop, not self-contained phone architecture |

The six source records and bounded 10Q reads were added to the canonical evidence layer. The Tsinghua thermal claim/capability and P1/LHP direction baselines were updated by reference. No duplicate source ID was created for previously catalogued work.

## 3. Phone thermal system: source, time and outcome are separate dimensions

### 3.1 Heat-source inventory

| Source | Typical system role | S5 modeling rule |
|---|---|---|
| SoC / application processor / GPU / NPU | concentrated, spatially nonuniform compute heat; sustained or bursty | primary hotspot scenario; distinguish die/package junction from chassis surface |
| PMIC / power conversion | conversion losses coupled to compute and charging states | separate source node when co-located or thermally coupled; do not fold into a generic SoC wattage |
| RF front-end / modem / PA | communication-dependent and potentially localized heat | include as a concurrent source scenario; exact duty/placement remains product-specific |
| Battery cell | electrochemical reversible and irreversible heat; depends on current, temperature and aging | model separately from SoC; do not assume the VC should spread SoC heat into the cell |
| Charging path / connector / wireless charging | PMIC, coil and battery-related losses under charge state | treat as a distinct combined charging scenario; internal heat split is UNKNOWN without product data |
| Display / camera / other components | scenario-dependent secondary sources | include only where a specific use case or measurement demonstrates material contribution |

### 3.2 Time-profile inventory

- SUSTAINED: gaming, video rendering, long AI inference or camera processing; thermal equilibrium and performance retention matter.
- BURST / IDLE: short intense operations separated by low-load intervals; thermal inertia and recovery matter.
- REPEATED BURST: repeated bursts may produce cumulative heating, incomplete rewetting or hysteresis; average power alone may hide state history.
- CONCURRENT SOURCES: SoC + PMIC + RF or SoC + charging; source interaction and shared spreader limits matter.
- CHARGE / DISCHARGE / AGING: electrochemical heat and aging state vary independently of SoC workload.
- ENVIRONMENT / GRIP: ambient, case, hand contact, posture and form factor change heat rejection and perceived surface temperature.

### 3.3 System outcomes

Do not optimize only one proxy. Keep separate:
1. SoC / component junction temperature and time above a relevant operating region;
2. sustained performance or throttling behavior;
3. maximum and spatial distribution of front/back/frame surface temperature;
4. battery temperature and aging-related constraints;
5. recovery time after a burst and repeatability over cycles;
6. complete thermal resistance / spreading uniformity only when the boundary and source geometry are defined.

The 2026 smartphone user-experience study reports study-specific discomfort and pain ranges (43–45°C and 46–48°C). These are not universal safety, regulatory or product limits and must not be inserted as company acceptance criteria.

## 4. Scenario map: where a technology could matter

| Scenario | Main source / time profile | Dominant physical/system question | Relevant architecture levers | Most relevant Russian residual | Transfer gate |
|---|---|---|---|---|---|
| A. Sustained localized SoC hotspot | SoC/GPU/NPU; sustained high load | Can heat be spread without creating local capillary starvation, vapor pressure-drop or surface hotspot? | graphite + UTVC stack, wick architecture, vapor-core design, interface and chassis path | P1 Lab1.3 dryout/irreversible-crisis ground truth; ICM stability/model reserve | matched sealed UTVC geometry and fluid; show the Russian mechanism label changes a design/validation decision beyond Chinese UTVC and internal T/P baselines |
| B. Burst / repeated burst / recovery | SoC and related power rails; burst-idle cycles | Does the device recover fully, or does dryout/rewet history create hysteresis and accumulated thermal resistance? | thermal mass, VC/LHP transient behavior, wick saturation/recovery, limited system control | P1 mechanism-state labels; ICM model closure; TSU transient/PCM method as WATCH | same input waveform, geometry, fill ratio, orientation and boundary; quantify time-to-dryout, time-to-rewet and recovery hysteresis |
| C. Concurrent multi-source operation | SoC + PMIC + RF; possibly charge | Do multiple sources compete for shared transport/sink capacity or shift hotspots? | multi-source spreader/VC, multiple evaporators, source placement, thermal network | ICM electronics packaging/method reserve; ITP-Ural LHP only as knowledge reserve | compare same source map and simultaneous/alternating loads; include shared condenser, cumulative pressure drop and footprint |
| D. Charging and battery heating | battery + PMIC/charging path; charge/discharge/aging | How much heat is electrochemical vs conversion loss, and how does aging change it? | battery-specific heat path, thermal isolation/spreading, charge-control boundary | MPEI P2 only if its 42-month surface-state history adds non-oxidation precursor knowledge; otherwise weak fit | use cell chemistry, C-rate, SOC, age and thermal boundary matched to the actual battery; do not infer from R410A thermosyphon |
| E. User-contact surface comfort | all sources; sustained and transient | Does spreading lower local surface peaks or merely move heat to finger-contact regions? | layer order, graphite/VC hybrid, chassis path, grip-zone design | no demonstrated Russia-specific capability; TsAGI is not a skin-comfort capability | measure spatial surface temperature under realistic grip/form factor and exposure; separate comfort from junction temperature |
| F. Foldable / wearable deformation | SoC and display-related sources; dynamic bend/orientation | Can a thin two-phase path survive bend, hinge cycling, orientation and sealing? | flexible LHP/VC, flexible lines, wick continuity and strain relief | ITP-Ural LHP knowledge is adjacent; no Russia phone-scale flexible-device evidence | repeated fold-cycle, bend-radius, shock, startup, capillary limit, seal and lifetime tests against Chinese flexible LHP/VC baseline |
| G. Active cooling | local SoC hotspot; sustained or burst | Does local cooling benefit survive full-system energy, hot-side rejection, acoustics and volume? | fan/blower, TEC, pumped liquid or gas-liquid loop | TsAGI aeroacoustic method WATCH; Lab6.6 gas-shear film only mechanism/IP reserve | count fan/pump/TEC input, hot-side heat, pressure drop, noise, radiator/separator/coolant volume, mass and ingress protection against passive UTVC |

## 5. What the current public baselines already tell us

### 5.1 Passive spreader / UTVC
- Existing repository baseline: PAPER-CN-UTVC-GEOM-001 (0.39 mm composite-wick UTVC, 26 W reported limit under its apparatus) and PAPER-CN-UTVC-WP-001 (0.4 mm sealed UTVC with wettability-patterned composite wick).
- New November 2026 comparator: PAPER-CN-UTVC-MICROMEMBRANE-2026-001 reports 0.31/0.41 mm UTVC and 7 W/cm² against gravity. This strengthens the China device-prototype baseline for capillary return and dryout suppression.
- New 2026 phone-stack study: PAPER-GLOBAL-SMARTPHONE-UTVC-DISPLAY-2026-001 evaluates UTVC and graphite in a smartphone-display stack under both steady and transient heating. It is more system-relevant than a free-standing material conductivity comparison, but is still a controlled heater study rather than native SoC workloads.

### 5.2 LHP / flexible route
- Repository baselines already include China dual-evaporator LHP and multi-evaporator capillary/pressure-drop failure studies.
- PAPER-CN-FLEX-LHP-2026-001 adds a 0.7 mm flexible LHP prototype and 90° bend evidence. This is a foldable/wearable comparator, not a completed phone hinge qualification.
- ITP-Ural retains useful startup, working-boundary and failure-analysis knowledge, but current public evidence does not show a sub-mm smartphone LHP advantage.

### 5.3 Battery and surface experience
- PAPER-GLOBAL-SMARTPHONE-BATTERY-HEAT-2026-001 confirms a distinct electrochemical source and C-rate / temperature / aging dependencies. It should not be mixed into a single SoC heat-source term.
- PAPER-GLOBAL-SMARTPHONE-THERMAL-EXPERIENCE-2026-001 shows why front/rear/frame temperature distribution and user grip matter. Study-specific sensation values are context, not acceptance limits.

### 5.4 Active cooling
- PAPER-CN-SMARTPHONE-ITEC-2025-001 reports about 16°C lower phone backside temperature, but uses a 40 × 40 × 10 mm³ TEC, 5 A current and external coolant at 1 L/min. The result demonstrates local cooling potential, not a phone-native complete system.
- The relevant comparison is not “TEC vs UTVC” on a single temperature delta. It is full-system heat removal and user/performance benefit subject to input power, hot-side rejection, volume, mass, noise, sealing and reliability.

## 6. Russian capability-to-scenario map: first-pass status

| Russian direction | Scenario fit | Current transfer assessment | Why it may matter | Why it is not yet a phone capability |
|---|---|---|---|---|
| DIR-FAILURE-AWARE-UTVC / P1 Kutateladze Lab1.3 | A, B | MECHANISM_DIRECT -> TRANSFERABLE only after validation | reversible/irreversible dry-spot and crisis-state labels may improve laboratory ground truth and falsify a phone-UTVC state model | HFE/Novec open-boiling sapphire rig differs from sealed copper-water UTVC; public run-level data, phone-observable proxy and incremental decision value remain unverified |
| DIR-HEALTH-AWARE-UTVC / P2 MPEI | D, long-term reliability | ADJACENT / CONDITIONAL_RESERVE | 42-month operation and post-run capillary-state change may reveal a long-calendar degradation mode | R410A stainless thermosyphon and hierarchical surface differ from copper-water phone VC; no verified precursor timeline, repeated sample or product life model |
| DIR-FOUNDATIONAL-MODELING-ENABLER / ICM, TSU | A, B, C | FOUNDATIONAL | exact/stability methods or transient models may constrain a specific instability boundary or experiment design | no matched phone-relevant subproblem has shown an advantage over China/global UTVC models or internal models |
| DIR-EXTREME-FILM-RESERVE / Lab6.6 | A, G | FOUNDATIONAL / HIGH-RISK | gas-shear film rupture/instability could inform a future active or extreme-confinement route | closed-loop pump/blower power, acoustic, pressure-drop, separator/condenser volume and sealing are not solved |
| DIR-LHP-KNOWLEDGE-RESERVE / ITP-Ural | C, F | ADJACENT / WATCH | startup, fluid/wick compatibility, orientation and working-limit knowledge | China has more direct 0.7 mm mobile/flexible LHP prototype evidence; no Russia sub-mm handset result |
| DIR-AEROACOUSTIC-METHOD-RESERVE / TsAGI/PNRPU | G | ADJACENT / WATCH | measurement and noise diagnosis may be useful if a phone-class microfan route is selected | no same-phone fan/duct matched study or complete system benefit demonstrated |
| DIR-MPEI-ORDERED-WICK-HOLD / MPEI | A | NOT_SUPPORTED for differentiated phone transfer | retain the analytical model as a research record | MPEI model is pre-device; 2026 China ordered-wick and UTVC comparators are more direct |
| DIR-SURFACE-PROCESS-CHALLENGER / TPU | A | NOT_SUPPORTED for differentiated phone transfer | process know-how could matter if it yields unique durability, yield or sealed-device compatibility | China has demonstrated wettability-patterned and micromembrane UTVC structures; no TPU-specific phone advantage shown |

No direction is upgraded, and no new partner contact, experiment or data request is authorized by this report.

## 7. S5 engineering constraint matrix to complete in WP2

For each scenario, WP2 must record:

1. Source: component, source footprint, location and single/multiple source state.
2. Time: sustained/burst/repeated burst/charge/idle recovery; waveform and duration only if public or authorized.
3. Heat path: die/package -> TIM -> local spreader -> VC/LHP/graphite -> chassis/display/frame -> environment/hand.
4. Package: total thickness, usable area, mass, bend radius/hinge keep-out, assembly and stack interfaces. Unknown values remain UNKNOWN.
5. Two-phase limits: capillary pressure margin, liquid-return resistance, vapor pressure drop, filling ratio, orientation, startup, dryout and rewet.
6. Active overhead: TEC/fan/pump electrical input, hot-side rejection, pressure drop, acoustics, radiator/separator, coolant and volume.
7. Reliability: fluid/material compatibility, corrosion, non-condensable gas, outgassing, sealing, shock, bend cycles, thermal cycles and production variation.
8. Observability: product-accessible temperatures/power/surface sensors vs lab-only pressure, wick saturation, meniscus and high-speed optical states.
9. Outcome: junction temperature, sustained performance, user-contact surface temperature, recovery, battery health and system overhead.
10. Baseline: strongest Chinese/global device or method, plus internal baseline if supplied/authorized.

Do not compare Qmax, heat flux, effective thermal conductivity, thermal resistance or temperature delta across papers unless source area, geometry, heat source, orientation, fluid, boundary and measurement method are normalized. Mark comparisons DIRECT / APPROXIMATE / NON-COMPARABLE.

## 8. S5 remaining work and acceptance

| Work package | Status | Required output / acceptance |
|---|---|---|
| WP1 Phone system problem map | FIRST PASS COMPLETE | heat-source inventory, time profiles, outcomes and seven scenarios; source/claim links |
| WP2 Architecture and constraint matrix | NEXT | per-scenario heat path, package/physics limits, system overhead and observable states; unknowns explicit |
| WP3 Russian mechanism mapping | STARTED / INCOMPLETE | P1/P2/ICM/LHP/Lab6.6/TsAGI evidence mapped to specific failure/control variables |
| WP4 China/global/internal strongest alternative | STARTED / INCOMPLETE | matched directness table; distinguish phone stack, device prototype, lab mechanism and adjacent evidence |
| WP5 transfer decision gates | NOT_STARTED | each surviving direction gets a falsifiable phone-relevant test, kill criterion and investment-lane consequence |

S5 is complete only when each surviving Russian direction answers:
- which exact phone scenario and source/time profile it addresses;
- which physical/control variable it can change;
- what original evidence supports the mechanism;
- what is the strongest China/global alternative;
- what can be measured in the phone and what is lab-only;
- what package, power, acoustic, reliability and manufacturing costs are introduced;
- what smallest matched evidence would promote or kill the transfer claim.

## 9. Anti-drift review

- We are still answering Q06 and Q08 of the approved final-insight contract, not writing a generic smartphone thermal textbook.
- No one attractive mechanism (dryout, wick, PCM, LHP or TEC) is allowed to swallow the whole system map.
- Heat sources, package, user comfort, battery and active-system overhead are retained.
- Public evidence gaps are not treated as proof that a company or university lacks the capability.
- No confidential internal values are guessed.
- Existing frozen platform taxonomy and transfer page are reused, not duplicated.
- New facts live in canonical SOURCE/CLAIM records; this report is the bounded S5 synthesis view.

## 10. Next smallest useful step

Proceed to WP2: build the normalized **phone thermal architecture and constraint matrix** around three primary scenarios:
1. sustained localized SoC hotspot;
2. repeated burst / recovery / dryout-rewet hysteresis;
3. concurrent SoC + PMIC/RF or charging source coupling.

Keep battery aging, user-contact comfort, foldable deformation and active cooling as explicit boundary/secondary scenarios. After WP2, conduct targeted source expansion only for gaps that can change P1/P2/Watch decisions. Do not start broad institution discovery or contact researchers.

