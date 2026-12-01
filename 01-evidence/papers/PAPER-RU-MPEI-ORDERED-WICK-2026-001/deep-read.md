# PAPER-RU-MPEI-ORDERED-WICK-2026-001 — Deep Read

paper_id: PAPER-RU-MPEI-ORDERED-WICK-2026-001
deep_read_level: TIER_A
review_status: PRIMARY_PDF_READ / EQUATION_AND_GEOMETRY_REPRODUCIBILITY_FLAGS
reviewed_at: 2026-12-01
why_it_matters: This is a current MPEI paper directly relevant to the existing ordered-wick capability and HOLD direction; it must be compared against the same-date Chinese ordered copper-fiber wick paper.
decision_use: MPEI_ORDERED_WICK_HOLD / CLAIM_SCOPE_AND_MODEL_QUALITY

## Q1 — Problem and target mapping
The paper seeks design-stage estimates for capillary return and hydraulic limits of an ordered porous heat-pipe wick, with spacecraft thermal-control applications. It is not a phone or sealed UTVC experiment.

## Q2 — Novelty / new-regime relevance
The claimed increment is a parametric unit-cell geometry and analytical relationship between hydraulic diameter, permeability, capillary pressure and maximum pipe length. It is not a new capillary-transport principle; it is a proposed geometry-specific design model.

## Q3 — Falsifiable hypothesis
A geometrically ordered pore topology can yield predictable capillary and hydraulic characteristics and allow early estimates of maximum pipe length without prototype tests. Falsifier: a geometry-resolved CFD/experiment or corrected volume accounting materially changes the predicted capillary-pressure / length frontier.

## Q4 — Research lineage / strongest alternative
The paper cites its 2024 MPEI precursor and 2025 IEEE ordered-porous structure work. Strong China alternative includes PAPER-CN-WUT-CIO-2024-001 and PAPER-CN-WUT-ORDERED-WICK-2026-001, which add experimental/model validation elements. Generic capillary pressure/permeability optimization is not a Russia-only contribution.

## Q5 — Mechanism / model
The unit cell is described as a cube of edge H=0.1–1.4 mm with six through cylindrical channels of diameter H/2, ten connector channels of diameter H/10, and eight spherical cavities of radius H/4. The paper uses CAD geometry, additive permeability estimates, three hydraulic-diameter methods, Jurin capillary pressure and Darcy-type pressure balance. It reduces the transport to one direction and assumes water at 50°C.

## Q6 — Experiment / method design
No wick prototype or capillary-rise experiment is reported in this paper. The paper explicitly states that future work should experimentally validate prototype designs.

## Q7 — Quantitative evidence
Authors report porosity approximately 0.63, Re approximately 89, and maximum pipe lengths from 4.6 mm to 640 mm across their hydraulic-diameter range. These are model outputs under stated assumptions, not measured operating limits.

## Q8 — What it proves / does not prove
It supports that MPEI has an active ordered-porous wick analytical-modeling line. It does not prove a validated ordered wick, phone-scale manufacturability, sub-0.5 mm device benefit, actual heat-pipe performance, or superiority over China.

### Reproducibility flags from literal reading of the published equations
1. The text describes porosity as pore volume divided by total cell volume, but Eq. (5) defines Vp as H^3 minus the listed channel/cavity volumes and Eq. (6) divides Vp by H^3. As printed, this is the solid remainder, not the pore volume.
2. The listed six main cylinders each have volume πH^3/16 under the stated diameter and length. Their sum is 6πH^3/16 ≈ 1.178H^3, already larger than the unit-cell volume before connector channels and cavities are included. The geometry/volume expression therefore appears to need overlap correction or clarification; the reported porosity cannot be independently reproduced from the literal printed description.
3. The text initially assumes ideal wetting cosθ=1, while a later passage introduces cosθ_min=0.0071 (θ≈89.59°). The transition between these conditions is not sufficiently explained.
4. The authors themselves note that the model omits evaporation/condensation effects on pore pressure and saturation distribution, and that actual contact angle and working fluid can materially change capillary pressure.

These are publication-level reproducibility/consistency questions, not proof that the underlying research is invalid. They should be resolved before using the reported numerical frontier in a design decision.

## Q9 — Decision contribution
The paper strengthens the existence of MPEI's modeling activity, but the direct Chinese comparator has a more developed evidence chain (CFD-derived resistance, transient model, VOF and visualization benchmark). The MPEI direction remains HOLD; broad ordered-wick differentiation is narrowed.

## Q10 — Next action
No collaboration reopening. Reopen only after authors clarify geometry/overlap, pore-volume calculation and wetting assumptions, and a reproducible model or prototype result demonstrates a nonredundant frontier against the Chinese comparator and OEM prior art.

## Evidence boundary

### Source facts

- The paper is by three MPEI-affiliated authors and concerns a CAD-parameterized ordered porous wick for spacecraft heat pipes.
- It reports analytical/Darcy calculations, water at 50°C, H=0.1–1.4 mm, porosity approximately 0.63, Re approximately 89, and modeled maximum pipe length 4.6–640 mm.
- The paper states prototype experimental validation remains future work.
- The printed cell geometry lists six main cylindrical channels, ten connector channels and eight spherical cavities; the printed wetting assumptions include cosθ=1 and later cosθ=0.0071.

### Analyst inference

- This source confirms an active MPEI ordered-wick analytical modeling line, not a validated device capability.
- Literal reading of the printed geometry/volume equations does not permit independent reproduction of the reported porosity without overlap correction or clarification.
- The MPEI model currently has a weaker validation chain than the Chinese ordered copper-fiber comparator.

### Unknown / request

- Author clarification of pore/solid volume definitions and overlapping-channel geometry.
- Reproducible derivation of permeability and hydraulic diameter, including empirical constants.
- Reconciliation of ideal wetting and later contact-angle assumptions.
- Prototype capillary-rise and heat-pipe measurements under relevant fluid, orientation and geometry.
- Any sealed sub-0.5 mm electronics device result.

## 10Q footer
Evidence maturity: STRUCTURAL_SIGNAL
Decision impact: HOLD_REINFORCED / NO_PORTFOLIO_TRANSITION
Open questions: unit-cell geometry consistency, parameter provenance, experimental validation, sub-0.5 mm device relevance
Primary source: DOI:10.30724/1998-9903-2026-28-4-193-205
