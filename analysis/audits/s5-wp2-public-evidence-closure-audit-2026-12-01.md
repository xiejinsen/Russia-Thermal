# S5-WP2｜Public evidence closure audit v0.1（2026-12-01）

status: PUBLIC_EVIDENCE_COMPARISON_CLOSED_WITH_NONCOMPARABILITY / PRODUCT_TRANSFER_OPEN
mode: PUBLIC_ONLY
authority: DERIVED_CLOSURE_AUDIT / NO_PORTFOLIO_TRANSITION
parents:
- s5-phone-baseline-normalization-matrix-2026-12-01.md
- s5-p1-lab-truth-phone-observability-bridge-2026-12-01.md
- s5-phone-architecture-constraint-matrix-2026-12-01.md

## 0. Closure decision

**WP2 public-evidence comparison is closed at the current corpus boundary.** Public sources establish several device, mechanism and model baselines, but do not provide a matched common test matrix across UTVC, transient dryout/rewet and multi-source LHP. Therefore no cross-paper normalized score or winner is defensible.

This is not a claim that the underlying technologies cannot be compared experimentally. It means the currently accessible public records do not align device geometry, heater footprint, excitation waveform, fluid/fill, orientation, sink/contact boundary, instrumentation, sample count and uncertainty sufficiently for a fair quantitative ranking.

Product transfer, internal product fit and P1 information gain remain OPEN / NOT MEASURED.

## 1. Disposition definitions

- **DIRECT** — directly addresses the named physical mechanism or an actual phone-representative stack/device. DIRECT does not automatically mean phone product qualification.
- **APPROXIMATE** — shares a relevant mechanism, architecture or workload pattern but differs materially in geometry, fluid, package, scale or boundary.
- **NON-COMPARABLE** — numeric outcome cannot be ranked against the other rows because the measured quantity or test boundary is materially different.
- **UNKNOWN** — source field was not available in the reviewed project record; no estimate is substituted.

## 2. Source-by-source closure matrix

| Source | Relevant scope | Product/phone relevance | Quantitative cross-source disposition | Key known fields | Decision-critical UNKNOWNs |
|---|---|---|---|---|---|
| PAPER-CN-UTVC-GEOM-001 | sealed 0.39 mm UTVC, composite mesh wick | DIRECT device-form mobile-electronics UTVC; not full handset validation | NON-COMPARABLE vs other devices | 82 × 58 × 0.39 mm; wick family; fill-ratio / support / mesh variations; reported 26 W ultimate transfer power and ETC values | matched heater footprint/waveform, complete sink/contact matrix, sample count and uncertainty |
| PAPER-CN-UTVC-WP-001 | five 0.4 mm sealed UTVC variants; SWM / composite / wettability-patterned branches | DIRECT device-form portable-electronics UTVC | NON-COMPARABLE | 0.4 mm; five variants; orientation and wick architecture compared | full run-level heat-input matrix, interface pressure, repeatability and uncertainty |
| PAPER-CN-UTVC-MICROMEMBRANE-2026-001 | sealed 0.31/0.41 mm UTVC and separate 1 × 1 cm² coupon | DIRECT sub-0.5 mm device prototype; not handset qualification | NON-COMPARABLE | anti-gravity; sealed-device 7 W/cm²; spreading ΔT <1.2°C / <0.9°C; separate coupon CHF 7→13 W/cm² | complete sealed-device footprint/power/time matrix, fill ratio, vapor-core geometry, independent specimens, error bars and aging |
| PAPER-GLOBAL-SMARTPHONE-UTVC-DISPLAY-2026-001 | UTVC / graphite in smartphone-display stack | DIRECT representative phone stack; not native SoC/PMIC/RF workload | NON-COMPARABLE | laser heater; IR thermometers; steady and transient heating; qualitative Tj ranking in abstract | full-text numeric deltas, stack dimensions, heater footprint, TIM/contact pressure, power waveform, repeats and uncertainty |
| PAPER-GLOBAL-INTERNAL-DRYOUT-001 | instrumented screen-wick heat pipe | DIRECT internal dryout/rewet measurement method; APPROXIMATE product platform | NON-COMPARABLE | water; screen wick; internal distributed vapor T + pressure; 50 W baseline; 710 W pulses; 2–10 min | phone-scale geometry, complete synchronized raw traces, sample count, sensor bandwidth/error budget in current record |
| PAPER-GLOBAL-DRY-TRANSIENT-001 | transient model with spatiotemporal wick saturation | DIRECT modeling comparator for dryout/rewet dynamics; APPROXIMATE phone physical platform | NON-COMPARABLE | predicts time-to-dryout, time-to-rewet and hysteresis; validated across multiple commercial heat-pipe sizes/wicks | per-sample error table, full parameter matrix and sub-mm UTVC validation |
| PAPER-GLOBAL-DRY-RECOVERY-001 | experimental throttling / recovery after dryout | DIRECT recovery-mechanism comparator; APPROXIMATE phone platform | NON-COMPARABLE | rewet time depends on throttling power; hysteresis reported | exact per-case waveform, geometry, fill, synchronized sensors, repeatability and uncertainty in current record |
| PAPER-RU-DRY-001 | HFE-7100 / Novec 649 dry-spot morphology and crisis dynamics | DIRECT laboratory mechanism-label evidence; NON-COMPARABLE to phone product | NON-COMPARABLE | high-speed IR + reflected-light optical diagnostics; CNN segmentation; dry-spot statistics; reversible/irreversible evolution; final-paper HTC ratio 1.47 and CHF ratio 1.56 in its own apparatus | reusable synchronized run-level data, independent label/recovery criteria, repeat-run matrix, pressure/T/P baseline on same runs, phone-proxy mapping |
| PAPER-RU-DRY-002 | HFE-7100 horizontal open liquid layer, 1.5–35 mm | DIRECT crisis-mode mechanism evidence; NON-COMPARABLE to sealed sub-mm phone UTVC | NON-COMPARABLE | 100 kPa; 120 mm heater; critical layer height 6 mm; open-layer crisis-mode transition; visual 30 fps in deep-read | transfer to sealed copper-water sub-mm geometry and phone telemetry |
| PAPER-RU-DRY-003 | HFE-7100 thin layer on structured capillary-porous coatings | DIRECT topology-linked drying-front mechanism evidence; NON-COMPARABLE to phone UTVC | NON-COMPARABLE | high-speed thermography; structured channel direction; reported along-channel front propagation about 2× transverse | full geometry, heat-input range, frame rate, uncertainty, sealed copper-water transfer |
| PAPER-CN-DRY-003 | 3D pore-scale wick / capillary dryout model | DIRECT mechanism-model baseline; APPROXIMATE device platform | NON-COMPARABLE | resolves meniscus recession, thin-film evaporation and capillary dryout boundary | matched experimental validation against phone UTVC and transient workload |
| PAPER-CN-DRY-004 | HFE-7100 pool boiling, 1–5 mm confinement and structured surfaces | DIRECT confined-boiling mechanism evidence; APPROXIMATE phone scale | NON-COMPARABLE | 1/3/5 mm gaps; reported peak HTC and CHF-retention comparisons in its own rig | sealed geometry, copper-water transfer, transient/recovery protocol and uncertainty details |
| PAPER-CN-LHP-001 | dual-evaporator ~1 mm LHP for laptop cooling | DIRECT multi-source electronics topology; APPROXIMATE handset relevance | NON-COMPARABLE | dual evaporator, ~1 mm class, laptop context | per-source heater map, total thickness/mass, full load waveform, branch temperatures and handset topology |
| PAPER-CN-LHP-002 | dual compensation chamber / multi-evaporator LHP | DIRECT multi-source startup/failure-boundary mechanism; APPROXIMATE handset relevance | NON-COMPARABLE | charge-ratio and startup strategy; reported ~75% optimum charge, ~8–10 min startup, ~270 W stable load and capillary/pressure-drop failure discussion | matched topology/geometry, per-source heat distribution, fluid and boundary details for phone-scale comparison |

## 3. What can and cannot be concluded

### Supported
1. China has direct sub-0.5 mm sealed UTVC device-prototype evidence, including micromembrane capillary architecture and composite/wettability-patterned wick variants.
2. A smartphone-display stack study provides a more phone-representative stack comparator, but its accessible abstract does not supply a complete numeric test matrix.
3. Global work establishes internal pressure/temperature measurement and spatiotemporal wick-saturation modeling as strong dryout/rewet baselines.
4. Russian Lab 1.3 has a coherent mechanism-resolved dry-spot/crisis research line, including fluid- and geometry-dependent crisis morphology and topology-linked drying fronts.
5. China multi-evaporator LHP evidence establishes relevant multi-source operating-limit physics, but not a phone-qualified topology.

### Not supported
- a quantitative winner across UTVC, heat-pipe dryout rigs and LHP systems;
- Russian superiority in generic dryout detection, internal-state observation, AI segmentation, wick/surface engineering or phone UTVC;
- phone-scale transfer of Russian HFE-7100 open-layer crisis thresholds or drying-front speeds;
- P1 information gain over M0/M1/M2;
- any phone product performance, reliability, cost, manufacturing yield or collaboration benefit.

## 4. P1 closure and continuation rule

The 2026-10-08 public-data stop gate remains controlling. It records that independently reusable synchronized run-level optical/IR + power + temperature + pressure data, stable outcome-independent reversible/irreversible label definitions, repeated-run matrix and same-input hidden-saturation head-to-head comparison were not publicly verified.

The new P1 bridge contract defines the required test but does not fill these missing observations. Therefore:
- P1 remains **KEEP_NARROW / INFORMATION_GAIN_NOT_MEASURED**;
- no further broad public search of the same dataset question is warranted;
- reopen only on a new source that supplies the missing run-level evidence, a new matched peer-reviewed comparator, or separate management authorization for a scoped feasibility inquiry;
- no external contact is authorized by this audit.

## 5. WP2 closure state

**WP2_PUBLIC_EVIDENCE_CLOSED_WITH_NONCOMPARABILITY.**

The public-evidence phase has answered what the current corpus can answer. Remaining unknowns are product-specific or require run-level datasets / controlled validation that are not present in the accessible corpus. These are carried forward as WP3 decision questions, not disguised as missing literature volume.

Next: WP3 capability-to-decision audit. For each retained Russian direction, identify one concrete phone design/validation decision it could change, the strongest alternative route, the minimum evidence needed, and the kill condition. Start with P1; do not reopen generic literature discovery.
