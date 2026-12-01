# S5-WP2｜P1 Lab-truth → Phone-observable bridge & falsification contract v0.1（2026-12-01）

status: CONTRACT_DESIGNED / NOT_EMPIRICALLY_VALIDATED / NO_PORTFOLIO_TRANSITION
mode: PUBLIC_EVIDENCE_AND_TEST_DESIGN_ONLY
authority: DERIVED_VALIDATION_CONTRACT
direction: DIR-FAILURE-AWARE-UTVC
priority: PRI-01-KUT-LAB13
capability: CAP-KUT-L13-DRYOUT-DIAGNOSTICS
parent:
- s5-phone-baseline-normalization-matrix-2026-12-01.md
- s5-phone-thermal-system-problem-map-2026-12-01.md
- ../academic-team-mapping/kutateladze-p1-incremental-value-batch-b-2026-10-08.md

## 0. Decision question

Does a Russian-informed spatial boiling-crisis taxonomy reveal repeatable failure-state information that:
1. is not already represented by internal pressure/temperature ground truth and a spatiotemporal wick-saturation / boiling-aware transient model;
2. can be predicted from signals realistically available to a phone thermal-management stack, without optical/IR images or embedded laboratory sensors at inference time; and
3. changes a phone-relevant design, validation, or protection decision?

This is a falsification contract, not a claim that the information gain exists. No physical test, partner contact, product parameter, data access, or collaboration willingness is assumed.

## 1. The three-layer information boundary

| Layer | Role | Candidate signals / labels | Availability |
|---|---|---|---|
| L0 — laboratory truth | Resolve physical mechanisms and create labels | synchronized high-speed optical/LED, IR thermography, internal pressure, distributed internal temperature, heater power, external wall temperatures | Lab-only; may be destructive / invasive |
| L1 — explanatory state model | Explain latent two-phase dynamics | estimated local wick saturation, vapor superheat, capillary margin, dryout-front position/speed, time-to-dryout, time-to-rewet, thermal hysteresis | Model-derived; internal T/P can calibrate but are not assumed product signals |
| L2 — phone-observable input | Inputs available to an eventual product observer | workload / activity class, SoC and PMIC power estimates, available on-die or board temperature sensors, skin/frame temperatures if present, fan/pump state if any, DVFS/throttle state, charging/RF state, time history and known control actions | Exact handset sensors and sampling rates are UNKNOWN; do not assume all signals exist |

Critical separation: L0 signals can supervise and falsify a model offline. They must not leak into L2 inference features. A model that only succeeds when given IR images, optical dry-spot masks, internal pressure, or embedded thermocouples does not establish phone-observable transfer.

## 2. Proposed label ontology (candidate, not yet validated)

Labels must be operationally defined by repeatable criteria and independent annotator agreement. Do not treat Russian paper terminology as automatically transferable to a sealed UTVC.

| Label | Candidate operational meaning | Required evidence | Key ambiguity |
|---|---|---|---|
| L0: stable / wetted | No persistent dry region; thermal response follows baseline envelope | optical/IR plus stable internal T/P and thermal response | sensor resolution may miss microscopic dry patches |
| L1: local reversible dry spot | Local dry region appears but collapses after load reduction / recovery without persistent penalty | time-aligned dry-area mask and recovery test | transient nucleation/reflectance artefacts |
| L2: propagating / topology-guided front | Spatial front has persistent direction, velocity or channel/topology dependence | registered image sequence, geometry map, repeatability | observed anisotropy may be rig/heater artefact |
| L3: crisis transition / irreversible growth | Dry region expands or persists after prescribed recovery and leaves residual transport/thermal penalty | optical/IR persistence plus post-recovery resistance/temperature criterion | irreversible must be defined over a stated observation horizon |
| L4: system-level thermal limit | Device reaches a predefined thermal/control limit, whether or not a particular microscopic crisis mode is present | independent thermal and control criteria | not equivalent to L3; a phone can throttle before physical dryout |

L1/L2/L3 may overlap in time; the ontology should therefore support multi-label events and temporal transitions, not force every frame into one exclusive class. The project must distinguish a *physical label* from an *engineering action label*.

## 3. Model ladder — mandatory baselines

| Model | Inputs at inference | Purpose | Failure it tests |
|---|---|---|---|
| M0 — simple RC / telemetry baseline | L2 only: power/workload, available temperatures, control state, excitation history | Establish what conventional thermal dynamics and telemetry already explain | Whether richer physics is needed at all |
| M1 — saturation-aware transient baseline | L2 plus only physically legitimate known boundary/geometry inputs; latent saturation estimated by the model, not supplied as a leaked label | Strong global comparator for time-to-dryout, time-to-rewet and hysteresis | Whether low-dimensional hidden-saturation dynamics explain the event |
| M2 — boiling-aware / topology-aware baseline | M1 plus known wick/flow topology and validated hydrodynamic terms where available | Test whether spatially directed failure is already explained by topology and two-phase transport | Whether a crisis taxonomy adds beyond known architecture and physics |
| M3 — M1/M2 + Russian-informed mechanism supervision | Same L2 inference inputs as M1/M2; L0 labels available only during training/calibration | Test incremental value of the taxonomy as offline supervision | Whether the labels improve prediction, calibration, generalization or decision utility |

Fairness rule: M3 must not receive additional runtime sensors unavailable to M1/M2. The only intended increment is training/validation supervision or a justified mechanism constraint. Use identical train/test partitions and tuning budgets.

## 4. Synchronized data contract

Every run must share one clock and include:
- specimen identity, geometry revision, fluid, fill ratio, wick/topology, sealing and assembly metadata;
- orientation, ambient, sink/contact boundary, mounting pressure and initial thermal state;
- heater footprint/location, spatial uniformity, steady baseline, pulse amplitude/duration/duty, idle interval, throttling/recovery action and repeat count;
- L0 optical/IR images with calibration, pixel-to-geometry registration, frame rate and segmentation confidence;
- internal pressure and distributed temperature where instrumentable, sensor location, bandwidth and calibration;
- external wall temperatures and all candidate L2 signals, sampling rate, latency, missingness and quantization;
- event labels, annotator agreement, onset/end timestamps, recovery horizon and residual penalty;
- sample count, independent specimen count, repeatability, uncertainty and exclusions.

Do not mix values from different apparatus into one synthetic row. Each specimen/run is the unit of provenance. Frames from the same specimen/run must never be split across train and test.

## 5. Excitation and validation matrix

A future authorized validation campaign should vary factors systematically, rather than merely collecting more images.

| Factor | Required contrasts | Why it matters |
|---|---|---|
| Excitation | steady; short/long bursts; repeated bursts; controlled throttle and recovery | separates instantaneous response from state history |
| Initial condition | cold start; preheated; post-burst residual state | exposes hysteresis and memory |
| Orientation | gravity-favourable; anti-gravity; relevant intermediate orientations | stresses capillary return |
| Liquid inventory | controlled fill-ratio levels, if physically safe and measurable | tests inventory-dependent transitions |
| Topology | isotropic reference; deliberately anisotropic / patterned transport path | tests directional drying-front residual |
| Boundary | controlled sink/contact pressure/ambient changes | prevents interface drift being mislabelled as internal crisis |
| Replication | independent specimens and repeated cycles | separates specimen/process variation from a reproducible mechanism |

The original Russian HFE-7100 open-layer and structured-coating geometries are mechanism references only. Their critical heights, heat fluxes, front speeds and fluid-specific thresholds must not be copied as phone-UTVC acceptance limits. A phone-relevant sealed copper-water configuration is a separate transfer test.

## 6. Evaluation protocol and promotion gate

### 6.1 Split strategy
- Split by independent specimen and preferably by geometry/process batch, not by random frames.
- Hold out at least one excitation family and one specimen/batch for transfer testing.
- Keep all preprocessing, label definitions and thresholds fixed before opening the holdout set.
- Report confidence intervals and per-class performance; do not report only frame-level accuracy.

### 6.2 Required metrics
- event-level precision/recall and macro-F1 for L1/L2/L3;
- AUROC and AUPRC where class imbalance makes them appropriate;
- false-negative rate for L3 at a predeclared false-positive budget;
- calibration error / reliability curves for risk estimates;
- warning lead time before an independent thermal/control limit;
- time-to-dryout and time-to-rewet prediction error;
- robustness to sensor dropout, latency, quantization and device/batch shift;
- decision utility: whether the model changes a validation point, geometry choice, safe operating envelope or control action.

### 6.3 Proposed minimum evidence gate (pre-register before data collection)
M3 must:
1. improve at least one preselected event-level metric over the strongest of M0/M1/M2 on a specimen-held-out test, with uncertainty reported and no material regression in L3 false negatives;
2. retain useful performance when only L2 inputs are provided at inference;
3. reproduce the increment across independent specimens and at least one held-out excitation family;
4. demonstrate at least one concrete decision change that would not be made by M0/M1/M2;
5. show that the increment is attributable to mechanism labels, not data leakage, different sensor sets, tuning budget or sample imbalance.

For planning only, a candidate materiality target is either ≥0.05 absolute macro-AUROC improvement or ≥20% relative reduction in L3 false negatives at a fixed false-positive budget, with confidence intervals excluding no improvement. These are proposed thresholds, not results or universal acceptance standards; the engineering owner must pre-register the chosen primary metric and risk tolerance.

## 7. Explicit falsifiers / downgrade conditions

Downgrade or close the Russia-specific P1 thesis if any of the following holds:
- M1/M2 already explain the relevant events and M3 has no reproducible held-out increment;
- apparent gains disappear when train/test is split by specimen, batch or excitation family;
- gains require optical/IR or internal T/P at runtime rather than offline label supervision;
- labels cannot be annotated reproducibly or their definitions depend on one operator / one apparatus;
- the taxonomy is specific to HFE-7100/open-layer/mm-scale rigs and does not survive a separate sealed phone-relevant transfer test;
- the model improves classification scores but does not change any design, validation or protection decision;
- the same residual can be explained by interface resistance, sensor lag, heater nonuniformity, fluid/fill variation or manufacturing scatter.

## 8. Current evidence assessment

| Bridge element | Current status | Evidence basis | Remaining gap |
|---|---|---|---|
| L0 optical / IR crisis labels | DEMONSTRATED IN RUSSIAN LAB CONTEXT | 2025 high-speed visualization / neural-network dry-spot segmentation; 2026 HFE-7100 / Novec 649 crisis morphology and reversible/irreversible dry-region evolution | repeatability and transfer to sealed copper-water UTVC |
| Internal T/P ground truth | DEMONSTRATED GLOBALLY IN HEAT-PIPE CONTEXT | distributed internal vapor temperature plus pressure during transient dryout | phone UTVC transfer; not product sensor set |
| Hidden saturation dynamics | MODELED / MULTI-SAMPLE HEAT-PIPE VALIDATION | transient wick-saturation model predicts dryout, rewet and hysteresis | sub-mm UTVC validation and L2 observability |
| Phone stack thermal response | PARTIAL SYSTEM-STACK EVIDENCE | smartphone-display UTVC/graphite steady and transient comparison | native SoC/PMIC/RF workloads, telemetry and numeric full-text data |
| L0 → L2 mapping | UNKNOWN / NOT MEASURED | no matched public dataset found in current project corpus | same-run labels + L2-only inference test |
| Russia-specific information gain | UNKNOWN / NOT MEASURED | comparator review leaves only a narrow taxonomy residual | M0–M3 controlled comparison |
| Decision impact | UNKNOWN / NOT MEASURED | no product design/validation decision demonstrated | predeclared decision case and counterfactual |

## 9. Decision

Current classification: **P1_KEEP_NARROW / INFORMATION_GAIN_NOT_MEASURED / STAGE0_TEST_DESIGN_ONLY**.

The Russian asset is presently a plausible laboratory labeling and model-falsification resource, not a validated phone observer, device technology or product-performance advantage. No P1 promotion is justified by this document.

No experiments, external contact, partner willingness, data rights, internal product values or product integration are assumed or authorized.

## 10. Immediate next actions

1. Finish field-level extraction for the phone UTVC and transient dryout baselines; record inaccessible full-text fields as UNKNOWN.
2. Audit whether any existing Russian or global public dataset contains synchronized L0 labels and candidate L2 signals on the same runs. Do not infer synchronization from separate figures.
3. Convert the above contract into a minimal data schema and a run-level annotation template only if an authorized data source or experiment becomes available.
4. Close WP2 with explicit DIRECT / APPROXIMATE / NON-COMPARABLE dispositions. If no matched public dataset exists, close the public-evidence question as NOT MEASURABLE rather than extending the literature sweep without a decision-changing lead.

## 11. Canonical evidence pointers

- PAPER-RU-DRY-001 / 002 / 003 — Kutateladze Lab 1.3 dryout/crisis mechanism line.
- PAPER-GLOBAL-INTERNAL-DRYOUT-001 — internal vapor temperature + pressure ground truth.
- PAPER-GLOBAL-DRY-TRANSIENT-001 — spatiotemporal wick-saturation transient model.
- PAPER-CN-UTVC-MICROMEMBRANE-2026-001 — sub-0.5 mm Chinese UTVC device baseline.
- PAPER-GLOBAL-SMARTPHONE-UTVC-DISPLAY-2026-001 — smartphone-display stack and transient-heating comparator.
- DIR-FAILURE-AWARE-UTVC / PRI-01-KUT-LAB13 — current direction and priority records.
