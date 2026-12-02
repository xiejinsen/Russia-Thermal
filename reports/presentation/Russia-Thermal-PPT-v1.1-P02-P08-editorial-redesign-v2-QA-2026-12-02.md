# P02 / P08 Editorial Redesign v2｜视觉重设计与 QA

**Date:** 2026-12-02  
**Status:** USER_VISUAL_ACCEPTED / DESIGN_ANCHOR_LOCKED  
**Content baseline:** Final research report v1.1 (2026-12-01)  
**Design direction:** Editorial technical report; asymmetric page composition; no repeated card grid.

## 1. Why v1 was superseded

The user judged the first four-page card-grid pilot to have a strong AI-generated layout feel. That visual system is rejected as a production baseline. P04 and P17 from the first pilot were not reused.

## 2. Accepted page anatomies

### P02 — Editorial management brief
- Left: large thesis statement, concise explanation, and 28 / 25 Atlas scope counts.
- Right: ruled portfolio register with six research lines; statuses expressed by typography and restrained semantic color, not repeated cards or pseudo-score badges.
- Bottom: one recommendation ("P1 internal G0 preparation only") and a separate "not requested" line (external contact, data request, budget, phone hardware PoC).
- No rounded card grid, icon tiles, decorative header motif or colored conclusion banner.

### P08 — Scientific evidence page
- Top: experiment / working fluid / measurement / image-processing metadata.
- Main left: large native-editable conceptual cross-section of liquid coverage, local dry spot, heated surface and transparent sapphire substrate. It is explicitly labelled conceptual, not the original apparatus or paper figure.
- Right: typographic evidence hierarchy emphasizing the reported bimodal dry-spot area distribution near CHF, large/long-lived dry regions preceding irreversible dry spots in the reported setup, and measured propagation rate compared with physical models.
- No fabricated histogram, numerical axes, sample counts or thermal-field values.
- Wording and method details are aligned to the final article abstract and canonical project source record.

## 3. Structural QA
- 2 editable 16:9 slides (P02 and P08).
- Native PowerPoint shapes and text; no full-slide rasterization.
- 228 DrawingML font declarations; all explicitly set to Microsoft YaHei.
- Both slides contain Part I page walkthrough and Part II source-by-source Notes.
- No shapes outside the 13.333 × 7.5 inch canvas.
- LibreOffice PDF export and 160 dpi PNG rendering completed; both pages visually inspected after final edits.

## 4. Acceptance and remaining review gates
- The user explicitly accepted the P02/P08 layout on 2026-12-02; these two pages are locked as the editorial visual anchor.
- The first card-grid pilot remains rejected. P04 and P17 have since been redesigned as a matrix and a stage-gate flow respectively; see [four-page editorial pilot QA](./Russia-Thermal-PPT-v1.1-P02-P04-P08-P17-editorial-pilot-QA-2026-12-02.md).
- Linux renderer does not have Microsoft YaHei installed; Windows PowerPoint rendering with the font installed remains required.
- LibreOffice output is not equivalent to Microsoft PowerPoint validation.

## 5. Primary source
Surtaev, Malakhov, Perminov, Polovnikov & Pavlenko, "Investigation of heat transfer, critical heat flux and dry spots dynamics during boiling of dielectric fluids HFE-7100 and Novec 649," *International Journal of Heat and Mass Transfer* 255, Part 2 (2026), article 127855. DOI: https://doi.org/10.1016/j.ijheatmasstransfer.2025.127855. The paper reports high-speed IR thermography, LED reflection from the bottom side of a transparent sapphire heated substrate, CNN-based dry-spot quantification, a bimodal dry-spot area distribution at CHF, and measurement of irreversible dry-spot propagation rate.

Canonical repository records: `01-evidence/papers/PAPER-RU-DRY-001/README.md`; `02-claims/CLM-PAV-002.md`.
