# S5-WP2｜手机热管理公开基线归一化矩阵 v0.1（2026-12-01）

status: FIRST_NORMALIZATION_PASS_COMPLETE / MATCHED_COMPARISON_OPEN
mode: PUBLIC_ONLY
authority: DERIVED_COMPARATOR_MATRIX / NO_PORTFOLIO_TRANSITION
parent:
- s5-phone-architecture-constraint-matrix-2026-12-01.md
- s5-phone-thermal-system-problem-map-2026-12-01.md

## 0. Purpose and interpretation

This document performs the first source-level normalization pass for the three WP2 priority scenarios:
A. sustained localized SoC hotspot / ultra-thin spreader;
B. repeated burst, dryout, rewet and recovery;
C. concurrent heat sources / multi-evaporator LHP.

It is not a universal performance ranking. The sources use different devices, fluids, heat sources, boundaries and outcome metrics. Every numeric result below remains attached to its own apparatus. DIRECT / APPROXIMATE / NON-COMPARABLE describes comparison relevance, not source quality.

No internal phone geometry, workload, sensor, power, surface-temperature or reliability value is inferred. Such fields remain UNKNOWN.

## 1. Normalization rules

A fair comparison requires the following fields. Missing fields are recorded as UNKNOWN, not estimated.

| Field | Required normalization |
|---|---|
| Device / package | complete handset, representative stack, sealed device prototype, or laboratory rig |
| Geometry | total thickness, footprint, vapor-core / wick dimensions, mass |
| Heat input | total power, heat flux, heater footprint, location, spatial uniformity |
| Time profile | steady duration, pulse amplitude/duration/duty, recovery interval, repeat count |
| Boundary | ambient, sink, orientation/gravity, external cooling, contact pressure |
| Working medium | fluid, wick/material, fill ratio, compatibility and sealing |
| Measurements | junction/wall/vapor temperature, pressure, optical/IR state, sensor position and bandwidth |
| Outcome | thermal resistance, temperature delta, max power, time-to-dryout, time-to-rewet, hysteresis, source cross-coupling |
| Uncertainty | sample count, repeatability, calibration, error bars, independent validation |
| Product relevance | assembly, workload realism, reliability, yield, user-contact surface and observability |

A number may be compared quantitatively only when the relevant fields are matched. Otherwise use it to establish feasibility or a mechanism, not superiority.

## 2. Scenario A — sustained localized hotspot / UTVC

### 2.1 Source-level baseline

| Source ID | Device / geometry | Heat input and boundary | Reported outcome | Evidence class | Comparison limit |
|---|---|---|---|---|---|
| PAPER-CN-UTVC-GEOM-001 | Sealed UTVC, 82 × 58 × 0.39 mm; two copper-mesh layers plus spiral-woven meshes | Filling ratio, support-column diameter and mesh count varied; detailed matched heater boundary must be read from full paper when ranking | 3-SWM configuration: reported ultimate transfer power 26 W; ETC 3837 W/(m·K) at 30% fill; another configuration reports ETC 3473 W/(m·K) | DEVICE_PROTOTYPE / PRIMARY | Strong geometry/manufacturing baseline; ETC and maximum power are not interchangeable with phone-stack Tj |
| PAPER-CN-UTVC-WP-001 | Five sealed 0.4 mm SWM-based UTVC variants; bare, composite and wettability-patterned branches | Orientation and wick architecture varied; detailed heat-source matrix not normalized in current summary | Demonstrates wettability-patterned architecture inside a sealed sub-0.4 mm UTVC | DEVICE_PROTOTYPE / PRIMARY | Strong process/architecture comparator; no full phone integration or durability equivalence |
| PAPER-CN-UTVC-MICROMEMBRANE-2026-001 | Sealed 0.31 and 0.41 mm UTVC prototypes with micromembrane quasi-enclosed capillary architecture | Anti-gravity; sealed-device result reported at 7 W/cm². Separate 1 × 1 cm² coupon test reports CHF change | Spreading ΔT below 1.2°C (0.31 mm) and 0.9°C (0.41 mm); coupon CHF 7→13 W/cm²; open-channel counterpart overheats at 3 W under the stated condition | DEVICE_PROTOTYPE + MECHANISM_DIRECT | Strongest current sub-0.5 mm capillary-return comparator; coupon CHF must not be conflated with sealed UTVC result |
| PAPER-GLOBAL-SMARTPHONE-UTVC-DISPLAY-2026-001 | UTVC and graphite stacks on a smartphone-display stack | Laser heater; constant and transient heating; source footprint and complete numeric matrix unavailable in publisher abstract | UTVC lower Tj than graphite in tested stack; UTVC plus two graphite layers improves further vs UTVC alone | DEVICE_DIRECT (representative phone stack) | Closest phone-stack evidence; not native SoC/PMIC/RF workload and numeric layer/pressure/uncertainty fields remain UNKNOWN |

### 2.2 Normalized judgment

- Strongest *device-form* baseline: Chinese 0.31/0.41 mm micromembrane UTVC and 0.39/0.4 mm sealed UTVC structures.
- Strongest *phone-stack* baseline: smartphone-display UTVC/graphite comparison under steady and transient laser heating.
- The results cannot be placed on one leaderboard: 26 W total transfer, 7 W/cm² heat flux, effective conductivity and junction-temperature delta are different metrics under different setups.
- The next useful normalization is not another thickness headline. It is a matched stack record containing footprint, heater footprint/location, power waveform, orientation, fluid/fill, layer stack, contact pressure, Tj and surface-temperature locations, uncertainty and repeated-run drift.

### 2.3 P1 consequence

The China baseline already demonstrates thin sealed UTVC architecture and capillary-return design at device-prototype level. Therefore P1 cannot be justified as generic wick optimization, generic dryout detection, or proof of a superior Russian UTVC.

The only residual question is whether ITP Lab1.3's spatial crisis taxonomy (dry-spot morphology, drying-front evolution, reversible/irreversible transition) supplies independent information beyond:
1. the device design variables and in-situ observations in the China UTVC work;
2. internal pressure / temperature ground truth;
3. saturation-aware transient models;
4. product-accessible telemetry proxies.

## 3. Scenario B — repeated burst / dryout / rewet / recovery

### 3.1 Source-level baseline

| Source ID | System and instrumentation | Excitation | Reported outcome | Evidence class | Comparison limit |
|---|---|---|---|---|---|
| PAPER-GLOBAL-INTERNAL-DRYOUT-001 | Water-filled stainless-steel screen-wick heat pipe; distributed internal vapor temperature via optical fiber + miniature pressure sensor | 50 W baseline; 710 W pulses (~150% reported capillary limit), 2–10 min | Internal superheat/local dryout, resistance increase and post-transient hysteresis; rewetting sensitive to fill ratio and inactive-region design | MECHANISM_DIRECT / PRIMARY | Strong internal-state ground truth; high-temperature heat pipe, not phone UTVC |
| PAPER-GLOBAL-DRY-TRANSIENT-001 | Transient heat-pipe model with spatial/temporal wick saturation; validation across commercial heat pipes, multiple sizes/wick types | Transient electronic-load motivation; exact per-case waveform requires full paper | Predicts time-to-dryout, time-to-rewet and dryout-induced thermal hysteresis | MODEL_METHOD / PRIMARY | Strong global modeling baseline; internal saturation is not a product-observable sensor |
| PAPER-GLOBAL-DRY-RECOVERY-001 | Experimental heat-pipe recovery study | Power throttling after dryout; exact per-case waveform not normalized here | Rewet time depends on throttling power; post-dryout hysteresis is externally observable | MECHANISM_DIRECT / PRIMARY | Establishes generic control/recovery signature, not phone-scale or Russian-specific mechanism labels |
| PAPER-CN-DRY-003 | 3D pore-scale micro-pillar wick model | Thin-film evaporation; geometry and wettability varied | Resolves meniscus recession, thin-film evaporation and capillary dryout boundary | MODEL_METHOD / PRIMARY | China mechanism-model counterexample; not transient handset validation |
| PAPER-CN-DRY-004 | HFE-7100 pool boiling under 5/3/1 mm confinement; smooth, microchannel and hierarchical surfaces | Confinement and surface structure varied | At 1 mm, hierarchical surface reports ~26.62 kW/(m²·K) peak HTC and ~71% CHF retention vs ~56–57% for simpler surfaces | MECHANISM_DIRECT / PRIMARY | Gap remains larger than phone UTVC core; not same crisis taxonomy or sealed architecture |

### 3.2 Normalized judgment

- The most decision-relevant observability baseline is internal vapor temperature + pressure, because it shows that external wall temperature alone can lag or hide internal dryout/superheat state.
- The strongest model baseline is saturation-aware transient modeling that predicts time-to-dryout, time-to-rewet and hysteresis across more than one heat-pipe configuration.
- China has independent pore-scale capillary-dryout modeling and confined-boiling mechanism evidence. Thus broad dryout physics or generic dryout suppression is not a Russian-only capability.
- The remaining P1 candidate is narrower: whether Russian optical/thermographic crisis labels classify spatial morphology or irreversible transitions in a way that improves prediction or validation beyond internal T/P + saturation models.

### 3.3 Required same-condition comparison protocol

For any future comparison, align:
- identical heater footprint and source location;
- pulse amplitude, duration, duty, idle interval, initial temperature and repeat count;
- fluid, wick, fill ratio, orientation, package and sink;
- internal pressure and distributed temperature, external wall temperature and optical/IR dry-spot labels on a common timebase;
- time-to-dryout, time-to-rewet, residual thermal resistance, hysteresis and false-negative rate for irreversible failure.

The model comparison must include a simple RC/telemetry baseline, a physics-informed saturation/dryout model, and the model with Russian mechanism labels. Promotion requires information gain and a changed validation/design decision, not merely visually richer labels.

## 4. Scenario C — concurrent heat sources / multi-evaporator LHP

### 4.1 Source-level baseline

| Source ID | Device / topology | Operating conditions | Reported outcome | Evidence class | Comparison limit |
|---|---|---|---|---|---|
| PAPER-CN-LHP-001 | Dual-evaporator ultra-thin LHP for laptop cooling; ~1 mm class | Distributed electronic heat sources; detailed matched source map not present in current summary | Demonstrates dual-evaporator LHP heat-transfer characteristics for electronics | DEVICE_PROTOTYPE / PRIMARY | Laptop, not smartphone; geometry is thicker than sub-mm UTVC |
| PAPER-CN-LHP-002 | Dual compensation chamber, multi-evaporator LHP | Charge ratio and startup strategy varied | ~75% optimum charge ratio; ~8–10 min startup interval; ~270 W stable total load; ~70 W stage-level failure threshold in legacy review; failure linked to cumulative pressure drop exceeding capillary driving force | MECHANISM/DEVICE DIRECT / PRIMARY | Strong multi-source failure-boundary comparator, but not phone-scale |
| PAPER-RU-LHP-001 | Russian LHP work / serviceability framework | Larger evaporator and long-loop contexts in current project records | Supports expert knowledge in startup, fluid/wick compatibility and operating boundaries | ADJACENT / PRIMARY | Not sub-mm handset multi-source evidence; do not compare absolute power/resistance directly |

### 4.2 Normalized judgment

- China has direct public evidence for dual/multi-evaporator routing, startup strategy and capillary-pressure versus cumulative-pressure-drop failure.
- These sources are not phone-qualified; they establish that multi-source LHP physics and operating-limit research are not uniquely Russian.
- Russian LHP expertise retains expert-review / knowledge-reserve value, not a differentiated phone-device opportunity on current evidence.
- A phone-relevant comparison would require the same number and location of heaters, same simultaneous/alternating load waveforms, matched evaporator/condenser topology, total thickness/mass, fluid/fill, sink, per-source temperatures and total system power.

## 5. Cross-scenario comparability matrix

| Question | UTVC / hotspot | Dryout / rewet | Multi-source LHP |
|---|---|---|---|
| Best current device evidence | 0.31/0.41 mm micromembrane UTVC; 0.39/0.4 mm sealed UTVC | Instrumented heat-pipe dryout rig; no phone-scale matched device in current corpus | ~1 mm laptop dual-evaporator LHP; multi-evaporator LHP rig |
| Closest phone relevance | Smartphone-display stack | Electronic transient workload model; phone mapping not validated | Laptop electronics, adjacent |
| Strongest observability | Tj / spreader temperature, in-situ meniscus/flow observation | Internal vapor T + pressure + external wall T + optical/IR | Per-evaporator temperatures, charge ratio, startup and pressure-loss state |
| Critical hidden state | capillary margin, meniscus recession, liquid saturation, vapor pressure drop | saturation, vapor superheat, dryout front, rewet hysteresis | branch starvation, cumulative pressure drop, compensation chamber state |
| Most important missing comparison | matched phone stack and repeatability | synchronized same-rig observables and sparse telemetry mapping | handset-scale topology and per-source coupling |
| Russian residual | P1 only as mechanism taxonomy / labels, not generic UTVC design | P1 label information gain beyond T/P + saturation model | ITP-Ural knowledge review only; no demonstrated device increment |

## 6. What this first normalization pass establishes

1. The three scenario baselines are now source-linked and metric-bounded; the headline values are no longer treated as directly comparable.
2. The China UTVC baseline is stronger and more phone-proximate than any Russian public device result in the current corpus.
3. Global internal T/P instrumentation and saturation-aware transient modeling already cover important dryout/rewet ground truth and prediction functions.
4. China multi-evaporator LHP work refutes broad Russian uniqueness in multi-source LHP failure-boundary physics, while remaining non-phone-scale.
5. No evidence justifies changing P1/P2/TPU/HOLD/WATCH lanes. P1 remains a narrow strategic candidate pending information-gain proof; P2 remains conditional; Russian LHP remains WATCH.

## 7. Remaining WP2 gaps and next actions

| Priority | Gap | Action | Closure condition |
|---|---|---|---|
| P0 | UTVC sources lack one matched common test matrix | Extract source-specific dimensions, heater footprint/power, orientation, fill, sink, temperature positions, sample count and uncertainty from full papers / figures where accessible | Each source row has field-level values or explicit UNKNOWN and directness label |
| P0 | P1 lab-truth to phone-observable bridge remains open | Map optical/IR labels to internal T/P, saturation-model states, and external Tj/surface/power/throttle signals; specify information-gain test | Define measurable target labels, input signals, baseline models and falsification metrics |
| P1 | LHP multi-source evidence is laptop/bench scale | Keep as adjacent comparator; only refresh if a phone-scale topology or internal target design question appears | No new broad literature sweep absent a decision-changing lead |
| P1 | Product constraints are intentionally unknown | Maintain UNKNOWN; request authorized values only if user explicitly supplies them | No inferred internal spec |
| P1 | Full-text gaps | Seek readable full text for 2026 micromembrane UTVC and smartphone-stack study if numeric comparison becomes decision-critical | No abstract-only numbers promoted to full-text evidence |

## 8. Decision and scope boundary

Classification: WP2_FIRST_NORMALIZATION_PASS_COMPLETE / MATCHED_COMPARISON_OPEN.

No Russian direction is upgraded. No collaboration priority, partner willingness, data rights, experiment, product validation or internal product parameter is inferred. This matrix does not authorize external outreach.

The next step is WP2 closure audit: complete field-level source extraction where primary texts are available, record remaining UNKNOWNs, and decide whether a genuinely matched comparison is possible from public evidence. If not, close with explicit non-comparability rather than inventing a normalized score.

## 9. Canonical sources

- PAPER-CN-UTVC-GEOM-001 — https://doi.org/10.3390/mi15050627
- PAPER-CN-UTVC-WP-001 — https://doi.org/10.1016/j.ijheatfluidflow.2025.110148
- PAPER-CN-UTVC-MICROMEMBRANE-2026-001 — https://doi.org/10.1016/j.applthermaleng.2026.133601
- PAPER-GLOBAL-SMARTPHONE-UTVC-DISPLAY-2026-001 — https://doi.org/10.23919/SEMI-THERM71268.2026.11573026
- PAPER-GLOBAL-INTERNAL-DRYOUT-001 — https://doi.org/10.1016/j.ijheatmasstransfer.2025.127222
- PAPER-GLOBAL-DRY-TRANSIENT-001 — https://doi.org/10.1016/j.ijheatmasstransfer.2025.126837
- PAPER-GLOBAL-DRY-RECOVERY-001 — https://doi.org/10.1016/j.ijheatmasstransfer.2023.125104
- PAPER-CN-DRY-003 — https://doi.org/10.1063/5.0271431
- PAPER-CN-DRY-004 — https://doi.org/10.1016/j.applthermaleng.2026.133219
- PAPER-CN-LHP-001 — https://doi.org/10.1016/j.applthermaleng.2024.122395
- PAPER-CN-LHP-002 — https://doi.org/10.3390/eng7020084
- PAPER-RU-LHP-001 — canonical project record

## 10. P1 observability bridge — companion contract

The detailed falsification design is maintained separately in [S5 P1 Lab-truth → Phone-observable bridge & falsification contract v0.1](s5-p1-lab-truth-phone-observability-bridge-2026-12-01.md).

Key boundary:
- L0 laboratory optical/IR + internal T/P are labels and physical truth, not phone inference inputs.
- L1 saturation-aware / boiling-aware models are mandatory strong baselines.
- L2 phone inference is restricted to actually available workload/power, temperature and control telemetry; exact handset sensor availability remains UNKNOWN.
- M3 (same L2 inputs as M0–M2, with Russian-informed labels only as offline supervision) must show held-out information gain and change a concrete design/validation decision.

The earlier public-data stop gate remains controlling: synchronized run-level Russian optical/IR + power + temperature + pressure data, stable independent label criteria and head-to-head hidden-saturation comparisons are NOT VERIFIED publicly. Do not repeat the same broad public search absent a new decision-changing lead. Current classification remains P1_KEEP_NARROW / INFORMATION_GAIN_NOT_MEASURED.

