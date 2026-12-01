# S5-WP3｜P1 capability-to-decision audit v0.1（2026-12-01）

status: DECISION_PATH_DEFINED / VALUE_NOT_DEMONSTRATED / NO_PORTFOLIO_PROMOTION
mode: PUBLIC_EVIDENCE_SYNTHESIS_AND_FALSIFIABLE_DECISION_ANALYSIS
direction: DIR-FAILURE-AWARE-UTVC
priority: PRI-01-KUT-LAB13
capability: CAP-KUT-L13-DRYOUT-DIAGNOSTICS
parents:
- s5-wp2-public-evidence-closure-audit-2026-12-01.md
- s5-p1-lab-truth-phone-observability-bridge-2026-12-01.md
- s5-phone-architecture-constraint-matrix-2026-12-01.md
- ../academic-team-mapping/kutateladze-p1-incremental-value-batch-b-2026-10-08.md

## 0. Executive decision

**P1 can only plausibly change the design of the validation programme and the interpretation of transient UTVC failure—not currently the phone hardware design or online controller.**

The concrete decision under test is:

> Should a phone-UTVC qualification plan add a distinct *mechanism-resolved repeated-burst / recovery test* with a spatially resolved irreversible-dryout endpoint, beyond conventional peak-temperature, thermal-resistance, time-to-dryout/time-to-rewet and hysteresis checks?

This is a real engineering decision because it changes test coverage, pass/fail criteria and potentially the confidence assigned to a wick/fill/orientation design. It does **not** yet justify a geometry change, a firmware threshold change, a new sensor, or a Russian-derived observer.

Current recommendation: **retain as a conditional validation-method hypothesis only. Do not promote as a product technology or control feature.**

## 1. The exact decision and counterfactual

### Decision owner (generic engineering role)
Phone thermal architecture / UTVC validation owner. No specific internal owner or product programme is inferred.

### Decision alternatives

- **D0 — conventional qualification:** use product-relevant temperature, thermal resistance, transient response, time-to-recovery and repeat-cycle drift; use the strongest available saturation-aware / boiling-aware model to select stress conditions.
- **D1 — mechanism-enriched qualification:** add one or more test conditions and acceptance observations specifically designed to distinguish reversible local dry spots, topology-guided propagation and persistent irreversible growth, while retaining all D0 measures.

### What P1 would have to change
P1 only has decision value if D1 detects a repeatable failure mode or precursor that D0 misses, and that missed state changes at least one of:
1. which wick/fill/orientation/geometry candidate is selected;
2. which transient load/recovery corner is included in qualification;
3. where the validation pass/fail guard-band is placed;
4. whether a design is accepted, rejected or sent for a targeted redesign.

A new label without a different engineering action is not incremental value.

### Counterfactual test
For the same held-out specimens and excitation sequences, compare the decision made using D0 information against the decision made using D1. Record cases where:
- D0 passes but D1 identifies persistent failure with independent evidence;
- D0 fails conservatively but D1 shows a reversible event and supports a justified recovery/guard-band refinement;
- both methods make the same decision.

Only the first two can create potential decision value; both must be repeatable and safe. Do not optimize away a genuine safety margin merely to improve apparent performance.

## 2. Strongest alternative routes

| Alternative | What it already covers | Why it is a serious competitor | Residual P1 question |
|---|---|---|---|
| M0 conventional telemetry / RC | workload and power history, available temperatures, thermal response and control state | low cost, closest to product implementation | Are there reproducible failures with indistinguishable M0 traces but different future outcomes? |
| M1 transient saturation-aware model | latent wick saturation, time-to-dryout, time-to-rewet, recovery and hysteresis | already models state history and transient recovery | Does Russian spatial taxonomy explain a residual after saturation-state prediction? |
| M2 boiling-aware / topology-aware model | local two-phase transport, wick topology and dryout-related hydrodynamics where validated | can explain spatial or topology-driven effects without importing a new taxonomy | Are Russian labels independent of known topology/boiling physics? |
| Direct internal T/P instrumentation | laboratory hidden-state observation | provides physical truth more directly than external temperature alone | Does optical morphology add decision-relevant information beyond internal T/P on the same run? |
| Chinese UTVC / wick engineering | phone-proximate sub-0.5 mm devices, composite wick, patterned wettability and capillary structures | strongest direct hardware route for changing device performance | Is P1 needed to diagnose a failure mode those engineering tests and models do not already expose? |

P1 must beat the *best combined alternative*, not a weak temperature-only baseline. In the proposed M0–M3 experiment, M3 has no additional inference sensors; its increment is only the Russian-informed lab labels / supervision.

## 3. Decision chain and weakest link

| Chain step | Required proposition | Current evidence status | Assessment |
|---|---|---|---|
| A. Lab capability | Lab 1.3 can resolve dry-spot morphology and crisis evolution in its experimental systems | SUPPORTED in HFE-7100 / Novec 649 and open thin-layer studies | credible lab capability |
| B. Distinct labels | Reversible/irreversible and spatial-front labels are operational, reproducible and outcome-independent | PARTIALLY SUPPORTED at paper-description level; reusable run-level label protocol not publicly verified | insufficiently operationalized |
| C. Residual physics | Labels explain repeatable failure variation not captured by internal T/P and M1/M2 | NOT MEASURED | central scientific unknown |
| D. Phone transfer | Residual survives sealed sub-mm copper-water UTVC confinement, fill, orientation and topology | NOT DEMONSTRATED | major transfer gap |
| E. Product observability | residual maps to realistic L2 phone telemetry without lab-only sensors | NOT DEMONSTRATED | major deployment gap |
| F. Decision utility | extra information changes qualification or design decision and reduces a material miss without unsafe false reassurance | NOT MEASURED | no product value claim possible |

The weakest links are C through F. Better optical segmentation or more dry-spot images alone do not close them.

## 4. Minimum evidence ladder

### Gate 1 — label reproducibility (laboratory, no phone transfer claim)
Required:
- stable operational definitions for reversible, propagating and irreversible events;
- synchronized optical/IR, power, external temperatures and internal T/P where instrumentable;
- at least two independent annotators or an auditable adjudication protocol;
- independent specimens and repeated cycles;
- explicit recovery horizon and residual thermal/transport penalty;
- uncertainty and segmentation failure accounting.

Fail if labels depend on one apparatus/operator, leak future outcomes into the label definition, or cannot be repeated across specimens.

### Gate 2 — incremental mechanism information (strong-baseline comparison)
Required:
- same-run comparison of M0, M1, M2 and M3;
- identical inference inputs, data partitions and tuning budget;
- specimen- and batch-held-out evaluation;
- at least one held-out excitation family;
- event-level metrics, calibration, L3 false-negative risk and uncertainty;
- demonstrate M3 adds information beyond internal T/P and saturation/boiling-aware baselines.

Fail if improvement disappears under specimen-held-out testing, requires optical/IR or internal pressure at runtime, or is already explained by M1/M2.

### Gate 3 — sealed phone-relevant transfer
Required:
- a separately characterized sealed sub-mm copper-water UTVC or a justified intermediate surrogate;
- controlled orientation, fill ratio, wick topology, source footprint, pulse waveform and recovery;
- evidence that the mechanism class exists under this confinement, not an assumption that HFE/open-layer thresholds transfer;
- independent specimen/process replication.

Fail if the Russian taxonomy remains fluid- or open-layer-specific, or if the same state cannot be defined in the sealed device.

### Gate 4 — phone-observable decision value
Required:
- L2-only inference at runtime; lab L0 remains offline truth/supervision;
- realistic sensor availability, bandwidth, latency, quantization and missingness;
- predeclared counterfactual D0 vs D1 decisions;
- a repeatable change to qualification coverage, guard-band or candidate selection;
- no increase in unacceptable false-negative risk.

Fail if the signal is not observable from the available product telemetry, or if the added labels do not change an engineering action.

## 5. Candidate phone validation case (hypothesis, not specification)

A plausible test case is a repeated burst sequence that starts from controlled initial thermal states, uses a fixed source footprint and power waveform, includes defined idle/recovery intervals, and repeats across orientation/fill/topology variants.

The candidate P1 contribution is not a numeric threshold from the Russian apparatus. It is the possibility that two specimens with similar external thermal trajectories and similar M1/M2 predicted saturation history may exhibit different spatial crisis progression and different residual recovery penalty.

If that pattern is demonstrated in sealed phone-relevant hardware, the validation plan may need:
- a separate persistent-spatial-failure endpoint;
- an additional repeated-burst/recovery corner;
- a stricter acceptance guard-band for a topology/orientation combination.

Until then, these remain candidate test design ideas. No internal power, thickness, temperature, pulse, fill or pass/fail value is supplied or inferred here.

## 6. What P1 cannot currently justify

- importing Russian porous coatings, fluid choice or open-layer thresholds into phone hardware;
- changing copper-water UTVC geometry, wick or fill ratio;
- changing firmware throttling policy or adding a new online observer;
- claiming longer battery life, lower SoC temperature, improved sustained performance or reliability;
- claiming unique Russian dryout detection, AI segmentation or hidden-state sensing;
- claiming that a Russian collaboration is necessary to execute the test.

These decisions have stronger existing domestic/global routes or lack the transfer evidence required.

## 7. Keep / downgrade / kill rule

| Outcome | Decision |
|---|---|
| Gates 1–4 pass; M3 provides reproducible L2-observable increment and changes a predefined validation/design decision | KEEP and consider promotion to a targeted mechanism-ground-truth collaboration |
| Gates 1–2 pass but sealed-device transfer or L2 mapping remains unknown | KEEP_NARROW as a lab research asset only; no product integration claim |
| M1/M2 explain the residual, or M3 gain disappears on specimen/batch holdout | DOWNGRADE to mechanism background |
| Labels are not reproducible, are apparatus/fluid-specific, or add no decision utility after a properly powered test | KILL the P1 differentiation thesis |
| Data rights, access or cooperation cannot be established | no collaboration execution; retain public evidence as background only |

No numerical metric threshold is newly invented in this decision audit. The candidate statistical/materiality thresholds in the companion falsification contract must be pre-registered by the eventual engineering owner before data collection.

## 8. Current judgement

- **Scientific relevance:** HIGH for laboratory phase-change failure diagnosis.
- **Phone hardware transfer:** LOW / NOT DEMONSTRATED.
- **Incremental value over strongest alternatives:** UNKNOWN / NOT MEASURED.
- **Potential decision changed:** validation coverage and failure acceptance criteria, conditionally.
- **Product design or firmware decision changed now:** NONE.
- **Portfolio status:** P1_KEEP_NARROW; no promotion.

The correct present-day action is to preserve this as a falsifiable validation-method hypothesis and move to the next retained Russian capability only after recording this decision boundary. Do not repeat generic P1 literature search absent new run-level data or a decision-changing comparator.

## 9. Next WP3 sequence

1. P2 MPEI: test whether long-term capillary aging can change a phone lifetime/qualification decision beyond existing accelerated-aging and wick durability routes.
2. TPU: test whether any surface/process capability survives direct comparison with existing Chinese patterned-wettability UTVC and manufacturing routes.
3. ICM / TSU: test whether exact/stability modeling changes a geometry or operating-envelope decision beyond established CFD / reduced-order models.
4. ITP-Ural LHP: test whether multi-source capillary/pressure-drop knowledge changes a phone topology decision, not merely a laptop LHP design.

No outreach, experiment, partner data request or portfolio upgrade is authorized by this audit.
