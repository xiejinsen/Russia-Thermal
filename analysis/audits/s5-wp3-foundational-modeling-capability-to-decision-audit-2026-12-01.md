# S5-WP3 | Foundational modeling / TSU capability-to-decision audit v0.1 (2026-12-01)

status: DECISION_PATH_DEFINED / RESERVE_AND_WATCH_UNCHANGED
scope: EXISTING_PUBLIC_EVIDENCE_SYNTHESIS / NO_EXPERIMENT
direction: DIR-FOUNDATIONAL-MODELING-ENABLER
separate_supporting_capability: CAP-TSU-ELECTRONICS-COOLING-MODELING

## 1. Decision
Maintain foundational modeling RESERVE and TSU WATCH. The plausible engineering decision for ICM is which near-limit UTVC operating points require additional validation, not replacement of the product model. TSU is a separate PCM/transient CFD method lane, not a member of the ICM exact-solution network. NSU is an experimental diagnostic bridge; do not assign it others' mechanism IP.

## 2. Evidence and strongest alternatives
| Source | Actual contribution | Boundary |
|---|---|---|
| PAPER-RU-MODEL-001, DOI 10.1016/j.ijheatmasstransfer.2026.128594 | Exact bilayer evaporative convection solution, inverse operating parameter reasoning, qualitative experiment comparison | Open/bilayer boundary, not porous sealed UTVC |
| PAPER-RU-MODEL-002, DOI 10.3390/sym15071447 | Partially invariant solution and linear stability thresholds | Channel heated from above, not validated capillary-limit prediction |
| Lavrentyev model DOI 10.1134/S0015462825604279 | Sheared gas-liquid film, Marangoni, small-deflection analytical regime | No direct sealed device transfer |
| PAPER-CN-MODEL-001, DOI 10.3390/fluids9060143 | 3D nonlinear evaporating/condensing film instability | Refutes broad national uniqueness, not identical exact solution |
| PAPER-GLOBAL-UTVC-MODEL-001, DOI 10.1016/j.applthermaleng.2026.130498 | Mobile-relevant semi-analytical model, pressure drops, variable vapor density, permeability/pore radius separation, Qmax | Reported computational cost 4–5 orders lower than CFD; complete validation error and crisis coverage unknown |
| TSU PCM DOI 10.1016/j.applthermaleng.2022.118695; 10.1016/j.energy.2024.131123 | Numerical PCM fin/foam design | No matched phone mass/volume, recovery, lifetime demonstration |
| TSU channel DOI 10.1016/j.icheatmasstransfer.2024.108552 | Conjugate 3D periodic localized heating | No phone packaging or pump overhead validation |

All source facts inherited from existing canonical records, not a fresh full-text review. In global UTVC model's reported cases, vapor-density variation changes predicted pressure drop by >10% below 150 um core; 50 to 90 um core gives ~5.3x Qmax for the analyzed mesh-wick hotspot case. Neither is a universal rule or measured Russian comparison.

## 3. ICM counterfactual and benchmark contract
D0: strongest existing semi-analytical UTVC model plus converged numerical model and measured reference data, where available.
D1: same stack augmented by exact/neutral-stability benchmark or inverse closure.
A. Mathematical verification: reproduce exact solution within its own governing equations and boundary assumptions; grid/time convergence and conservation residual. This verifies solver implementation, not phone physics.
B. Regime transfer: identify dimensionless groups and interface/porous-medium boundary assumptions, justify mapping to sealed copper-water geometry. An open free-surface instability is not automatically a wick dryout transition.
C. Predictive comparison: same geometry, material properties, source, fill, orientation, sink, uncertainty, calibration data and held-out cases; compare boundary prediction errors, unsafe false-pass rates, interval coverage and computational cost. Internal model/data availability UNKNOWN.
D. Experiment-selection comparison: choose test points with D0 versus D1 under same uncertainty and error target; compare independently validated number of required points, missed boundary and engineering decision. No synthetic ground truth presented as experimental evidence.

Candidate decision: select additional pulse/load/orientation corners near predicted transport limit; change geometry only after a real validated boundary difference. Use capillary budget (available capillary pressure minus liquid/vapor/gravity losses) as a common engineering check, not as a proof that free-film spectral thresholds predict dryout. A neutral eigenvalue boundary and capillary failure are different outcomes.

## 4. TSU separate decision
Passive PCM: select whether adding a finite latent buffer improves burst/recovery at equal total volume/mass and boundary. Compare existing graphite/VC stack, sensible heat and conventional enthalpy/RC or CFD model. Include full repeated duty cycle, melting/solidification, accumulated energy, reset time and surface temperature; a single pulse delay is insufficient. Check latent energy budget m*L and net heat rejection; no assumption of full reset.
Active channel: compare net system benefit including pumping power, heat rejection, packaging, leakage and acoustics; no promotion from idealized channel simulation.
Require held-out physical reference and decision change beyond standard PCM/CFD methods. Maintain WATCH.

## 5. Promotion / stop rules
- Promote only if a phone-relevant mapped model delivers reproducible incremental accuracy or lower validated test count/cost at equal risk, changing a specific validation/design decision.
- Keep RESERVE if useful as verification benchmark but transfer unmeasured.
- Downgrade to WATCH/background if regime cannot map or strong D0 captures all material effects.
- TSU remains WATCH absent matched net system gain.
- No numerical acceptance thresholds, internal product parameters, experimental outcomes, data rights or partner commitments inferred. No outreach or experiment authorized.

## 6. Next
Audit ITP-Ural LHP / NovSU active-capillary knowledge against multi-source and flexible LHP alternatives, then ordered wick, extreme film and aeroacoustic method coverage before WP3 closure.
