# DIR-FAILURE-AWARE-UTVC

record_state: CURRENT
role: PRIMARY_COLLABORATION_DIRECTION
investment_lane: STRATEGIC_CANDIDATE
evidence_maturity: MULTISOURCE_SUPPORT
differentiation_confidence: MEDIUM
phone_transfer_maturity: LOW_MEDIUM

Problem:
Ultra-thin phone two-phase systems can approach abrupt dryout/capillary failure. China/global baselines now span generic external observability, treated-wick / surface engineering, architecture-level downstream-dryout mitigation, transient dryout/rewet state-history models, internal temperature/pressure ground truth and boiling-aware vapor-chamber hydrodynamics. The unresolved question is whether a richer crisis-mechanism taxonomy adds decision value beyond all of them.

Strategic hypothesis:
Use selected Kutateladze Lab 1.3 reversible-to-irreversible crisis, confinement-dependent crisis-mode and spatial drying-front knowledge as a laboratory ground-truth / model-falsification layer for an internally controlled phone-UTVC state model, rather than importing a generic dryout observer or dryout model.

related_claims:
- CLM-PAV-003
- CLM-PAV-004
- CLM-PAV-005
- CLM-PAV-007
- CLM-PAV-008
- CLM-PAV-009
- CLM-PRESSURE-001
- CLM-PRESSURE-002
- CLM-PRESSURE-004
- CLM-PRESSURE-005
- CLM-PRESSURE-007
- CLM-OBS-001
- CLM-OBS-002
- CLM-OBS-003
- CLM-OBS-004
- CLM-OBS-007
- CLM-OBS-008
- CLM-CN-SJTU-003
- CLM-CN-BIT-001
- CLM-CN-UTVC-MICROMEMBRANE-001
- CLM-GLOBAL-SMARTPHONE-UTVC-STACK-001

candidate_capabilities:
- CAP-KUT-L13-DRYOUT-DIAGNOSTICS

strongest_baseline:
External temperature-difference + power dryout characterization/control prior art; physics-informed transient time-to-dryout/time-to-rewet/hysteresis models with spatiotemporal wick saturation; internal vapor temperature/pressure ground-truth experiments; boiling-aware vapor-chamber dryout models with two-phase relative permeability; China capillary-fed dryout/rewetting and modified-mesh engineering; China 3D pore-scale wick dryout modeling; independent HFE-7100 confinement experiments down to 1 mm; SJTU short-flow counter-flow microchannels explicitly targeting premature downstream dryout with large CHF/HTC gains and lower pressure-drop/pumping-power; BIT ultra-thin VC / capillary-porous / microchannel-boiling capability; Tsinghua-linked 0.31/0.41 mm micromembrane UTVC prototypes with 7 W/cm² anti-gravity operation; 2026 smartphone-display stack comparison of UTVC versus graphite under steady and transient heating; strong domestic UTVC controls.

Residual differentiation:
Mechanism-resolved laboratory ground truth only; reversible/irreversible crisis classes, confinement-dependent crisis-mode transitions and topology-linked drying-front behavior. Generic mesh/surface treatment and dryout-mitigation hardware are explicitly excluded from the differentiation thesis. The residual survives only if these mechanism labels expose repeatable state information beyond strong internal-sensing, saturation-state, boiling-aware vapor-chamber and China engineering baselines.

Internal control boundary:
phone package, UTVC geometry, product fluid, manufacturing, final controller/data model and final product foreground IP remain internally owned.

Next question:
Can Russia-informed laboratory mechanism labels explain a repeatable failure-state residual that is not already captured by internal temperature/pressure ground truth, saturation-state dynamics or boiling-aware VC hydrodynamics, and can that residual be mapped to Tier A/B phone observables?

Promotion gate:
a minimum falsifying dataset shows Russia-informed mechanism features classify reversible / irreversible crisis state materially better than both (1) a generic anomaly / RC baseline and (2) a physics-informed transient baseline using excitation history, time-to-dryout, throttling level, time-to-rewet and post-dryout hysteresis.

Kill / downgrade gate:
downgrade if the residual mechanism labels collapse to states already explained by internal pressure/temperature or saturation/boiling-aware models, remain HFE/mm-scale specific under phone-relevant confinement, or fail to change a phone design/validation decision. Generic mesh/capillary treatment is already excluded as a strategic residual.

## WP3 capability-to-decision audit — 2026-12-01

See [S5-WP3 P1 capability-to-decision audit v0.1](../../analysis/audits/s5-wp3-p1-capability-to-decision-audit-2026-12-01.md).

Current decision boundary:
- The only plausible decision P1 could change is **validation-program design**: whether to add a mechanism-resolved repeated-burst/recovery test and persistent spatial-failure endpoint beyond conventional thermal response, time-to-recovery, hysteresis and saturation-aware modeling.
- P1 does not currently justify changing phone hardware, wick/fill/geometry, fluid, sensors or firmware throttling.
- Strongest alternatives are conventional product telemetry/RC, transient saturation-aware models, boiling/topology-aware models, internal T/P ground truth and Chinese sub-0.5 mm UTVC engineering.
- Promotion requires reproducible lab labels, same-run M0/M1/M2/M3 incremental information, sealed phone-relevant transfer, L2-only phone observability and a predeclared counterfactual engineering decision change.
- Current state remains P1_KEEP_NARROW / VALUE_NOT_DEMONSTRATED / NO_PORTFOLIO_PROMOTION.

This is a decision-path definition, not evidence that the residual exists. No outreach or experiment is authorized.

