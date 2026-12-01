# S5-WP3｜TPU 表面工艺能力到工程决策审计 v0.1（2026-12-01）

status: DECISION_PATH_DEFINED / HOLD_UNCHANGED / NO_MATCHED_PROCESS_ADVANTAGE
scope: EXISTING_PUBLIC_EVIDENCE_SYNTHESIS
direction: DIR-SURFACE-PROCESS-CHALLENGER
capability: CAP-TPU-LASER-WETTABILITY-PROCESS
priority: PRI-03-TPU

## 1. Decision
Maintain HOLD, no proactive engagement or Stage-0 allocation. The only remaining plausible decision is whether to qualify a different surface-processing route for a sealed phone UTVC with the same functional pattern and geometry. The existence of laser processing or spatial wettability contrast is not a reason to switch.

## 2. Evidence and competing routes

| Canonical source | Demonstrated | Boundary |
|---|---|---|
| PAPER-RU-TPU-001 | Laser-enabled biphilic droplet routing/evaporation | Open droplet, not VC |
| PAPER-RU-TPU-002 | Nanosecond laser + hydrocarbon-derived hydrophobic chemistry; chemical/abrasion retention on AlMg3 | No sealed copper-water outgassing or post-bake retention evidence |
| PAPER-RU-TPU-003 | ~60-day laser-textured steel boiler field test | Slag adhesion environment, not vacuum compatibility |
| PAPER-RU-TPU-004 | Laser-treated copper and other materials, degassed water pool boiling, prolonged heat-flux exposure | Closest mechanism bridge, but no sealed sub-mm device or matched rewetting proof |
| PAPER-CN-TPU-001 | Laser-modified wick and completed UTVC tests | Direct alternative for generic laser modification |
| PAPER-CN-TPU-002 | Comparison of oxidation, corrosion and laser etching; reported Qmax 8 W untreated, 10 W corrosion, 10.5 W oxidation and laser; oxidation judged most efficient overall | Same-study apparatus only; no TPU head-to-head |
| PAPER-CN-UTVC-WP-001 | Five 0.4 mm sealed UTVCs comparing SWM, SWM-WP and SWM-SM branches | Demonstrates patterned architecture, not universal process durability or yield |
| PAPER-CN-UTVC-GEOM-001 | 0.39 mm composite wick device | Device-form comparator, not matched process test |

Source facts inherited from canonical README/deep-read records, not newly verified publisher full text in this audit. Relevant DOI links: https://doi.org/10.1016/j.surfin.2026.109390 ; https://doi.org/10.1016/j.expthermflusci.2024.111366 ; https://doi.org/10.1016/j.icheatmasstransfer.2025.109958 ; https://doi.org/10.1016/j.ijheatfluidflow.2025.110148 . Patent references PATENT-CN116989603B and PATENT-CN118744276B are prior-art signals, not validated production evidence or FTO conclusions.

## 3. Counterfactual decision
D0: retain strongest qualified domestic/reference process selected from oxidation, etching, laser and patterned composite wick as appropriate; exact internal process UNKNOWN.
D1: qualify TPU-informed process only if it supplies a reproducible benefit with unchanged functional geometry or an explicitly isolated geometry effect.

Compare same copper stock, thickness, wick/topology, pattern, fluid, fill, package, cleaning, bake, sealing, heat input and orientation. Include untreated, conventional modification and patterned control; compare against best suitable control, not untreated alone. Distinguish process-only and architecture effects with matched geometry or factorial controls.

## 4. Evidence gates

| Gate | Measurements / minimum evidence | Failure condition |
|---|---|---|
| G1 dimensional/process feasibility | feature height, pattern fidelity, copper thickness, distortion, adhesion, lot variation, cycle time | cannot meet authorized thickness/tolerance window |
| G2 sealed compatibility | vacuum bake, evolved-gas species and rate, fluid contamination, noncondensable gas, wetting retention after sealing and thermal cycling | fails predeclared contamination/retention limits |
| G3 functional increment | capillary uptake/permeability, transient rewet time, dryout margin, thermal resistance and repeat-cycle drift under matched geometry | no meaningful improvement over strongest reference |
| G4 production decision | independent lots, yield, scrap, cycle time, cost and diagnostic false acceptance/rejection | no repeatable Pareto or decision benefit after process cost |

Hydrocarbon chemistry is a risk hypothesis, not proof of outgassing failure. Open abrasion, boiler exposure and pool boiling do not substitute for G2. Contact angle alone does not establish capillary transport. Measure independent lots and specimens; preregister primary metric, acceptable degradation and uncertainty before testing. No numeric internal acceptance threshold is invented.

## 5. Current disposition
G1 partial only for adjacent process execution; phone thickness/functional height UNKNOWN. G2 NOT DEMONSTRATED. G3 NOT MEASURED against matched strongest reference. G4 UNKNOWN. No evidence to change supplier/process, geometry or qualification today. Reopen only on new matched process-specific evidence that passes sealed compatibility and changes a concrete manufacturing/validation choice. If matched tests show no increment or unacceptable contamination, close the process-specific thesis; absent data retain HOLD rather than asserting failure.

## 6. Next
Proceed to foundational modeling ICM/TSU and LHP decision audits. Include remaining reserve/HOLD directions (ordered wick, extreme film, aeroacoustic method) in portfolio coverage before WP3 closure. No external contact, experiment, IP opinion or portfolio promotion authorized.
