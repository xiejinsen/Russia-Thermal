# S5-WP3｜P2 MPEI capability-to-decision audit v0.1（2026-12-01）

status: DECISION_PATH_DEFINED / INCREMENTAL_VALUE_NOT_DEMONSTRATED / RESERVE_UNCHANGED
mode: PUBLIC_EVIDENCE_SYNTHESIS_AND_FALSIFIABLE_DECISION_ANALYSIS
direction: DIR-HEALTH-AWARE-UTVC
priority: PRI-02-MPEI
capability: CAP-MPEI-LONGTERM-CAPILLARY-AGING
parents:
- s5-wp2-public-evidence-closure-audit-2026-12-01.md
- ../academic-team-mapping/mpei-team-reliability-pilot-2026-10-08.md
- ../academic-team-mapping/mpei-representative-contributions-2026-10-08.md

## 0. Executive decision

**MPEI can only plausibly change the long-life reliability qualification / production-screening plan, not current phone geometry, materials, firmware or lifetime prediction.**

Concrete decision under test:

> Should a phone copper-water UTVC reliability programme add a non-oxidation capillary-state measurement and/or long-duration calendar-aging corner because capillary imbibition can deteriorate while integral thermal resistance remains comparatively stable?

This could add a health-state metric, a stress condition or a production/qualification acceptance criterion. But the public MPEI evidence does not currently establish an early predictor, a time trajectory or a repeatable phone-relevant failure mode.

Current recommendation: **KEEP P2 as conditional reserve; no promotion and no new external engagement.** The 42-month observation is rare, but rarity is not proof of decision value.

## 1. What is actually observed

The MPEI / Ivanov 2026 paper reports:
- one stainless-steel R410A thermosyphon with microgroove + Al2O3 hierarchical evaporator surface;
- 42 months of periodic real-calendar operation;
- integral thermal resistance around 0.015 K/W and approximately threefold lower than the smoother comparison under the reported conditions; the full-text figure shows monthly averaged steady-state measurements over the 42-month period (each point averages a series of tests in that calendar month);
- reduced capillary imbibition rate after operation;
- SEM/EDX did not show pronounced coating erosion / contamination.

Important limitations:
- the paper has a monthly/periodic integral thermal-resistance record, but this is not a continuous sensor stream and is not a time-resolved capillary-state trajectory;
- capillary imbibition was assessed post-operation; the record does not establish when the change began;
- independent specimen count / repeatability and intermediate capillary measurements are not verified in the project record;
- no proven predictive lead time exists;
- no direct phone-scale sealed copper-water UTVC experiment is reported;
- a post-operation endpoint is not an early-warning marker.

The 2025 MPEI coating paper demonstrates heat-transfer enhancement under its tested thermosyphon conditions, not 42-month aging prediction. The 2026 long-duration paper is single-authored by N. S. Ivanov; do not attribute coauthorship to other researchers or infer data ownership.

## 2. The exact decision and counterfactual

### Decision alternatives

- **D0 — current reliability route:** use copper-water oxidation chemistry / oxygen-footprint life estimation, production oxidation grading, standard thermal resistance and accelerated aging / qualification.
- **D1 — health-aware extension:** add capillary imbibition / permeability / wetting-state measurement and a long-duration or repeated-cycle condition only if it detects a non-oxidation degradation mode that predicts later transport-margin loss.

### What P2 would have to change

D1 has value only if it changes at least one:
1. whether a wick/process lot is accepted or held for additional qualification;
2. which aging stress or inspection interval is included;
3. the reliability guard-band for capillary transport margin;
4. whether a design/process is accepted, rejected or targeted for redesign.

A lower post-operation imbibition rate with no time trajectory and no relation to future failure does not change any decision.

### Counterfactual
For the same samples/lots, compare D0 and D1:
- cases where oxygen/process/standard thermal metrics pass but capillary health identifies a repeatable later failure risk;
- cases where D1 flags drift but the device retains margin and D0 remains adequate;
- cases where both methods make the same disposition.

Only a reproducible and actionable difference supports incremental value.

## 3. Strongest alternative routes

| Alternative | Existing evidence / capability | Consequence for P2 |
|---|---|---|
| China copper-water oxidation failure physics | links oxygen chemistry to hydrophilicity, capillary-pressure reversal and VC thermal degradation | non-oxidation residual must be isolated from oxidation |
| China oxygen-footprint life prediction | reports R² = 0.98 and approximately 8% prediction error within its tested production context | MPEI cannot claim generic lifetime prediction |
| China wick oxidation QA | combined color/image grading reports >92% overall and >95% highest testing accuracy in the reviewed paper | generic wick-state inspection is already covered |
| China mobile-scale mLHP aging | 0.7 mm, 3.95 g device reports stable performance after 30 days at 90°C | weakens argument that China lacks mobile-form-factor aging |
| China repeated dryout / rewet and wetting-degradation evidence | provides history-dependent capillary/wettability and CHF degradation comparator | P2 must isolate calendar-time degradation not explained by operational cycling |
| Standard accelerated aging / qualification | direct test route for reliability screening | P2 must show why a new metric catches something the existing screen misses |

These are not quantitatively interchangeable experiments. The 42-month R410A thermosyphon, copper-water VC oxidation studies and 0.7 mm mLHP aging differ in fluid, wick, geometry, temperature, load and metric. No acceleration-factor equivalence or cross-device life ranking is claimed.

## 4. Decision chain and weakest link

| Step | Required proposition | Current status |
|---|---|---|
| A. Long-calendar observation | MPEI demonstrated 42-month periodic operation and post-operation capillary change | SUPPORTED |
| B. Temporal precursor | capillary metric changed before integral thermal performance / margin degraded | NOT ESTABLISHED |
| C. Independent mechanism | change is not explained by oxidation, contamination, process variation or measurement drift | NOT ESTABLISHED |
| D. Prediction | capillary-state metric predicts later loss of capillary limit / dryout margin | NOT MEASURED |
| E. Phone transfer | effect persists in sealed sub-mm copper-water UTVC under relevant heat flux and geometry | NOT DEMONSTRATED |
| F. Decision utility | extra metric changes QA, qualification or design disposition with acceptable false alarms | NOT MEASURED |

The decisive gap is B–F. More detailed terminal SEM/EDX alone cannot prove early warning.

## 5. Minimum evidence ladder

### Gate 1 — recover longitudinal truth
Required:
- as-built geometry, surface/coating process and full operating history;
- fresh, intermediate and post-operation capillary imbibition / permeability / wetting measurements;
- time-aligned thermal resistance and load history;
- sample count, repeatability and uncertainty;
- shutdown, maintenance, refill, contamination and environmental-event records.

Fail if only a single fresh-vs-aged endpoint can be recovered.

### Gate 2 — isolate non-oxidation increment
Required:
- oxygen chemistry / oxidation grade and production process recorded for the same samples;
- standard thermal resistance and capillary metrics measured on the same specimens;
- compare D0 against D1 using specimen/lot-held-out evaluation;
- demonstrate capillary-state change explains residual degradation not captured by oxygen footprint and QA.

Fail if oxygen/process variables explain the drift equally well or the capillary metric is not repeatable.

### Gate 3 — predict a relevant reliability outcome
Required:
- predeclared future endpoint such as loss of capillary margin, dryout onset or repeat-cycle recovery degradation;
- demonstrate lead time and calibrated false-positive/false-negative rates;
- independent specimen and batch replication.

Fail if the metric is merely correlated with a terminal aged state or cannot predict a future outcome.

### Gate 4 — phone-relevant transfer and decision value
Required:
- sealed copper-water UTVC or justified sub-mm surrogate;
- realistic geometry, wick, fill, orientation and thermal load;
- demonstrate same non-oxidation state and measurable decision increment;
- define whether the metric is production QA, periodic qualification, or lab-only reliability characterization.

Fail if R410A meter-scale thermosyphon behavior does not transfer or if the measurement is too destructive/slow/costly for the intended decision.

## 6. What P2 cannot currently justify

- a phone health observer or remaining-useful-life estimator;
- a claim of earlier warning than oxygen-footprint prediction;
- a new production inspection metric;
- a phone wick/coating material change;
- equivalence between 42 calendar months and a shorter accelerated-aging test;
- an MPEI-specific phone reliability advantage;
- a collaboration or data-access assumption.

## 7. Keep / downgrade / kill rule

| Outcome | Decision |
|---|---|
| Time-resolved data show reproducible non-oxidation capillary precursor; predicts future margin loss beyond oxygen/process/thermal baselines; phone-relevant transfer confirmed | promote from reserve to a targeted reliability validation candidate |
| 42-month endpoint is real but no intermediate trajectory / precursor can be recovered | keep as long-calendar mechanism reference only |
| oxidation/process baseline explains the change, or capillary state has no predictive lead time | downgrade to WATCH / reference-only |
| no independent replication, no transfer, and no decision utility after a properly scoped test | close P2 differentiation thesis |

Current status remains **P2_RESERVE / INCREMENTAL_VALUE_NOT_DEMONSTRATED**. EXP-MPEI-DATA-001 and EXP-MPEI-POC-001 remain DEFERRED; this audit does not authorize either activity or external contact.

## 8. WP3 next sequence

Next audit: TPU surface/process capability against the actual Chinese 0.4 mm wettability-patterned UTVC comparator. The question is whether any process-level residual changes a phone manufacturing or qualification decision—not whether Russian surface science is academically interesting.
