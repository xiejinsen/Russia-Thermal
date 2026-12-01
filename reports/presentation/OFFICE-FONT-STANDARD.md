# Office Document Font Standard — Russia-Thermal

**Status:** mandatory project-wide production rule  
**Effective:** 2026-12-01  
**Required font family:** `Microsoft YaHei` (微软雅黑)

This rule applies to every Word and PowerPoint deliverable, generated or manually edited. It supersedes any template, theme, library, operating-system or authoring-tool default.

## 1. Non-negotiable font rule

Every visible text object in DOCX and PPTX must explicitly specify **Microsoft YaHei**. Do not leave text on theme defaults or automatic font substitution.

The rule covers, without exception:

- Titles, subtitles, body paragraphs, section headings and captions.
- Headers, footers, page numbers, table of contents and cross-reference fields.
- Table cells, notes, footnotes, endnotes, hyperlinks, code snippets and labels.
- Chart titles, axis titles, tick labels, legends, data labels and annotations.
- Diagram text, process boxes, callouts, arrows with labels, SmartArt and text inside grouped shapes.
- Slide numbers, source notes, references, speaker notes and all master/layout placeholders.
- Text inside editable SVGs or other vector assets placed into Office documents.

## 2. DOCX implementation

- Set `w:rFonts` attributes `ascii`, `hAnsi`, `eastAsia` and `cs` to `Microsoft YaHei`.
- Remove theme-font overrides (`asciiTheme`, `hAnsiTheme`, `eastAsiaTheme`, `cstheme`) from runs and styles.
- Set document defaults, every named paragraph/character style, numbering properties, and every explicit run.
- Apply the font after the full document has been assembled so hyperlinks, table cells, field results, headers and footers cannot escape the rule.
- For charts, use editable SVG as the primary Office image. The DOCX may retain a PNG compatibility fallback for older Office readers; modern Office should use the SVG layer.

## 3. PPTX implementation

- Set both theme major and minor Latin/East Asian/complex-script font slots to `Microsoft YaHei`.
- Also set the font explicitly on every text run; theme settings alone are insufficient.
- Set chart text properties explicitly, including chart XML text runs and data labels. Do not assume charts inherit the slide theme.
- Apply the font to slide masters, layouts, placeholders, notes, tables, grouped shapes and imported diagrams.
- For editable chart assets, insert the SVG source from `reports/figures/russia-thermal-v1.1/`; do not substitute the PNG preview as the final chart asset.
- After import, inspect the PPTX for residual fonts such as Aptos, Arial, Calibri, Consolas, DejaVu Sans, Noto Sans CJK or WenQuanYi.

## 4. Chart and SVG source rule

- Every SVG text element must declare `font-family: 'Microsoft YaHei'`.
- Keep SVG text editable; do not convert text to paths merely to conceal a font mismatch.
- PNG files are compatibility previews/raster fallbacks, not the editable source for Office charts.
- If an authoring environment does not have Microsoft YaHei installed, do not silently treat its substitute as compliant. Build the editable SVG with the required family declaration and perform final visual review in an Office environment where Microsoft YaHei is installed.

## 5. Build-time QA

A generated deliverable is not accepted until automated checks confirm:

1. DOCX run-level font slots and style/default font slots are Microsoft YaHei.
2. All embedded SVG figures declare Microsoft YaHei and contain no fallback family declaration.
3. PPTX theme fonts and every text run are Microsoft YaHei, including chart and notes content.
4. No unexpected font families remain in the package XML.
5. The file has been opened or rendered in Microsoft Office on a machine with Microsoft YaHei installed, and representative pages/slides have been visually checked for clipping, wrapping and line-break changes.

## 6. Ownership

This is a project-level hard constraint, not a visual preference. Any future report, brief, chart pack, presentation, handoff deck or revision must inherit this standard. If a tool cannot preserve it, change the generation path rather than relaxing the font requirement.
