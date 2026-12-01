# S5-WP2｜手机热管理架构与约束矩阵 v0.1（2026-12-01）

status: FIRST_DRAFT / NORMALIZATION_AND_EVIDENCE_AUDIT_PENDING
mode: PUBLIC_ONLY
target: SMARTPHONE_PRIMARY / FOLDABLE_SECONDARY
parent: analysis/audits/s5-phone-thermal-system-problem-map-2026-12-01.md

## 1. Purpose

WP1 established seven use scenarios. WP2 converts the three highest-priority scenarios into a normalized engineering matrix so the project can test whether a Russian capability changes a phone design or validation decision.

This is a **problem/constraint map**, not a product specification. No company phone geometry, source power, skin-temperature limit, battery budget, acoustic limit or sensor list is inferred. Every internal field remains UNKNOWN until explicitly supplied.

## 2. Scenario A — sustained localized SoC hotspot

| Layer | Variables / questions | Why it binds the design | Current public evidence | Russian transfer question |
|---|---|---|---|---|
| Source | SoC/GPU/NPU source footprint, peak and sustained power, spatial nonuniformity | local heat flux and hotspot location determine spreading demand | smartphone-display UTVC/graphite stack study; sub-0.5 mm UTVC prototypes | can Lab1.3 crisis-state taxonomy explain a failure mode not captured by product T/P and saturation models? |
| Package | die/package, TIM, local contact pressure, spreader footprint, total stack thickness | interface and package resistance can dominate the apparent material benefit | smartphone-display stack is tested with controlled laser heater; exact stack values unavailable in abstract | no Russian package or handset integration evidence currently |
| Spreader | graphite, copper, UTVC, hybrid stack, vapor-core geometry | must spread heat laterally while respecting thickness and area | PAPER-CN-UTVC-GEOM-001; PAPER-CN-UTVC-WP-001; PAPER-CN-UTVC-MICROMEMBRANE-2026-001 | ICM exact/stability method only matters if it improves a matched UTVC design boundary |
| Wick / liquid return | capillary pressure margin, permeability, wick thickness, pore size, wetting, fill ratio, orientation | liquid starvation and flow resistance can trigger dryout | 0.31/0.41 mm micromembrane UTVC reports 7 W/cm² anti-gravity prototype operation | P1 offers laboratory crisis labels; current HFE/Novec open rig is not sealed copper-water phone UTVC |
| Vapor path | vapor-core thickness, vapor pressure drop, condensation area and return path | thinning the vapor core can make pressure drop more important | global UTVC models and Chinese prototype studies | generic analytical modeling is not enough; must improve prediction/decision against global and internal baselines |
| User/system outcome | max Tj, Tj distribution, sustained performance, max front/back/frame surface temperature | lower Tj alone may move heat to a hand-contact region or not improve sustained performance | smartphone-display study reports UTVC stack lower Tj than graphite in its setup; user-comfort study shows location/grip dependence | Russian research must connect internal mechanism to a system outcome, not only a rig metric |

**Required normalization before any ranking:** same source footprint and location, power and heating protocol, stack layers, TIM and contact pressure, device orientation, ambient and external cooling, fill ratio, fluid, thickness, temperature measurement locations and uncertainty.

**P1 promotion gate:** on a matched sealed UTVC or a well-justified surrogate, Russian mechanism labels must reveal a repeatable irreversible-crisis / dryout state that is not already inferred from (1) product-accessible T/P/power, (2) physics-informed transient saturation/time-to-dryout models and (3) the current China/global wick/UTVC baseline. The labels must map to a product-observable proxy or materially change validation guard-bands.

## 3. Scenario B — burst / repeated burst / recovery

| Layer | Variables / questions | Why it binds the design | Current public evidence | Russian transfer question |
|---|---|---|---|---|
| Input waveform | pulse amplitude, duration, duty cycle, idle gap, repeat count, transition sequence | equal average power can produce different peak and recovery states | 2026 smartphone-display stack study includes constant and transient heating; global pulsed heat-pipe study uses internal T/P measurements | does P1 identify a state transition or recovery class beyond the global transient baseline? |
| Thermal storage | heat capacity of package/spreader/chassis, PCM latent capacity and reset time | a buffer delays peaks but does not remove net heat; repeated bursts can exhaust storage | existing Q07 PCM trend evidence remains conditional | TSU PCM/CFD only matters if it improves repeated-burst recovery under phone mass/volume constraints |
| Two-phase state | wick saturation, meniscus recession, dryout onset, rewetting time, hysteresis | a previous pulse may change the response to the next pulse | PAPER-GLOBAL-INTERNAL-DRYOUT-001 reports internal temperature/pressure evidence of transient dryout/rewetting and post-transient hysteresis | P1 dry-spot state labels must be compared against these stronger global observables and models |
| Sensor / inference | product temperature sensors, power, throttling, external surface temperature; lab-only optical/pressure states | lab truth may not be observable in a sealed product | P1 public-data stop gate says reusable synchronized run-level data and phone-observable proxy are not verified | can labels be mapped to accessible sensors without optical access at inference? |
| Outcome | peak Tj, time-to-peak, time-to-recovery, residual thermal resistance, repeat-cycle drift | average power alone misses thermal history | no matched phone workload/recovery benchmark currently established | Russian residual survives only if it improves a real recovery or validation decision |

**Required normalization before any ranking:** identical pulse waveform, repeat interval, starting temperature, source footprint, fluid, fill ratio, orientation, package, sensor placement and boundary conditions. Record both transient and post-transient states.

**P1 minimum falsification contract:** compare a simple RC/thermal telemetry baseline, a physics-informed transient dryout/rewet baseline, and a model with Russian mechanism labels. Measure false-negative risk for irreversible failure, time-to-dryout/recovery error, repeat-run stability and whether the result changes a design/validation decision. Numeric pass thresholds require a later authorized product/test contract.

## 4. Scenario C — concurrent SoC + PMIC/RF / charging source coupling

| Layer | Variables / questions | Why it binds the design | Current public evidence | Russian transfer question |
|---|---|---|---|---|
| Source map | source count, location, footprint, simultaneous vs alternating load, heat split | multiple sources may compete for a shared spreader or condenser | China dual-evaporator LHP and multi-evaporator capillary/pressure-drop studies are existing adjacent baselines | can ICM/ITP-Ural expertise predict a phone-relevant shared capillary or pressure-drop limit? |
| Heat network | per-source junction -> package -> TIM -> shared spreader -> chassis/display/frame | cross-coupling may move a hotspot or consume another source's headroom | laptop dual-source VC studies are adjacent, not phone qualification | no Russia phone multi-source topology result currently demonstrated |
| Two-phase topology | common vs separate evaporator, shared compensation volume, vapor/liquid path, cumulative pressure drop | source imbalance may starve one branch or destabilize startup | PAPER-CN-LHP-001 / PAPER-CN-LHP-002 provide China dual/multi-evaporator LHP counterexamples | Russia LHP reserve remains knowledge-level until a matched sub-mm topology advantage is shown |
| System outcome | per-source Tj, cross-coupling matrix, total thermal headroom, total resistance and sustained performance | one source can appear improved while another degrades | no direct phone simultaneous-source benchmark in current evidence set | internal source map and package remain internally owned |
| Boundary | charging state, battery thermal isolation, RF duty, case and ambient | battery and PMIC heat should not be silently merged into SoC load | smartphone battery calorimetry confirms separate reversible/irreversible heat and rate/aging dependencies | MPEI thermosyphon aging is not a smartphone battery model |

**Required normalization before any ranking:** same number/location/area of heaters, same simultaneous and alternating waveforms, same sink and boundary, same geometry and fill, per-source rather than aggregate temperatures, and total system power.

## 5. Cross-cutting engineering constraints

| Constraint class | Must capture | Failure if omitted |
|---|---|---|
| Thickness / area / mass | total stack thickness, local keep-out, spreader footprint, mass, usable condenser area | a high-performance device may not fit or may displace other components |
| Fluid / materials | working fluid, compatibility, corrosion, outgassing, non-condensable gas, seal and fill process | a lab wick result may fail in a sealed product |
| Capillary / vapor transport | capillary pressure, permeability, liquid-return resistance, vapor pressure drop, orientation, startup and recovery | steady-state conductivity can hide transient or orientation failure |
| Mechanical | bend radius, hinge strain, shock, vibration, compression and assembly tolerances | static bend or bench tests do not prove fold-cycle durability |
| Active overhead | TEC/fan/pump input, hot-side rejection, flow rate, pressure drop, noise, coolant/radiator/separator, ingress protection | local temperature reduction may be outweighed by system cost |
| User contact | surface peak and distribution at front/back/frame, grip landmarks and exposure duration | lower junction temperature may not improve comfort |
| Reliability / manufacturing | thermal cycles, calendar aging, process variation, yield, contamination, leak rate and repairability | a single prototype cannot establish product readiness |
| Observability | product-accessible sensors vs laboratory optical/IR/high-speed/internal-pressure truth | a mechanism may be scientifically real but unusable for product monitoring |
| Software/system interaction | workload waveform, power control, thermal throttling and recovery policy | hardware comparisons may not reflect end-to-end sustained performance |

## 6. Evidence normalization rules

Do not compare these metrics as if they were interchangeable:
- heat flux (W/cm²);
- total heat load (W);
- thermal resistance (K/W);
- effective thermal conductivity (W/m·K);
- junction-temperature delta;
- surface-temperature delta;
- maximum operating power or time-to-failure.

A comparison is:
- DIRECT only when source, geometry, fluid, boundary, orientation, method and outcome are matched;
- APPROXIMATE when target is close but one or more important dimensions differ;
- NON-COMPARABLE when different devices/metrics/boundaries prevent ranking.

The 0.31 mm UTVC 7 W/cm² result, 0.7 mm flexible LHP bend result and externally water-cooled TEC smartphone temperature delta are different experiments and must not be placed on one performance leaderboard.

## 7. Product-input fields deliberately left UNKNOWN

No values are inferred for:
- phone model / package generation;
- SoC, PMIC, RF and battery source power or footprint;
- sustained / burst workload waveform;
- maximum junction or user-surface limits;
- VC/graphite geometry, thickness and fill ratio;
- working fluid, sealing and manufacturing process;
- available sensors and sampling rate;
- allowed pump/fan/TEC power, acoustic limits, mass and volume;
- shock, bend, thermal-cycle and lifetime requirements;
- internal model accuracy, test budget, schedule or team resources.

These fields may be populated only from authorized internal material.

## 8. WP2 next work

1. Complete per-scenario variable definitions and evidence directness for A/B/C.
2. Build a source-by-source normalization sheet for the strongest UTVC, transient dryout, multi-source LHP and phone-stack baselines.
3. Map each surviving Russian capability to one measurable control variable and one phone-observable proxy; if none exists, retain lab-only / foundational classification.
4. Add secondary scenarios (battery/charging, user-contact comfort, foldable, active cooling) only where they can alter a Russian transfer decision.
5. Decide whether P1 or P2 needs one targeted source refresh; do not widen the institution list.

WP2 remains IN_PROGRESS until the matched baseline and observability matrix is populated. No direction or collaboration priority changes in v0.1.
