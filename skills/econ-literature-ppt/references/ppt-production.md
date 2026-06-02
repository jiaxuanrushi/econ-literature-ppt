# PPT Production Workflow

Use this workflow when creating the final PPTX from:

1. The structured Word literature brief.
2. The original paper PDF.
3. The user's PPT template, especially `模板2.0.pptx`.

## Source Priority

- Use the Word brief as the main body-content source.
- Use the original PDF as the authoritative source for figure/table crops and to verify claims.
- Use the template PPTX for layout, theme, masters, page size, and visual identity.
- If the user provides no template, choose a bundled default template from `assets/templates/template_manifest.json`, preferring blue-green academic templates for ordinary economics group meetings.
- Do not arbitrarily reduce content from the Word brief. Split dense material across additional slides.

## Required First Slide

The first slide title must be:

`文献信息`

Include:

- Literature title.
- Authors.
- Year.
- Journal or working-paper series.
- Keywords in English.
- Chinese translation of the abstract.

If the abstract is long, reduce font size moderately or split into a second `摘要` slide if necessary to avoid overflow.

## Slide Structure

Follow the Word brief and paper structure. Typical order:

1. 文献信息
2. 研究背景
3. 文献综述
4. 核心问题与研究贡献
5. 理论模型 or 机制框架
6. 数据与变量
7. 实验设计, if present
8. 实证策略 or 模型设定
9. 识别假设 or 模型识别
10. 主要结果
11. 图表解读 slides inserted near related results
12. 稳健性检验
13. 机制分析 / 异质性分析
14. 结论与讨论

Add sections not listed here when they appear in the paper or Word brief.

## Layout and Typography

- Use the provided template's masters/layouts when possible.
- Apply custom fonts using `references/custom-fonts.md` and `assets/font_profiles.json`.
- Place slide titles at the upper left on or near the green thick horizontal rule.
- Default title Chinese font: Microsoft YaHei, 22 pt, green.
- Default title English font: Times New Roman, 22 pt, green.
- Default body Chinese font: Microsoft YaHei, 18 pt.
- Default body English font: Times New Roman, 18 pt.
- Override these defaults when the user specifies different fonts, sizes, colors, or a font profile.
- Keep formulas, tables, and figures legible.
- If content cannot fit, create another slide rather than deleting material.

## Figures and Tables

- Crop the corresponding figure/table from the PDF and insert it into the relevant slide.
- Do not gather all figures/tables into one appendix unless the Word brief explicitly treats them as appendix material.
- Pair each crop with concise bullet interpretation.
- For dense tables, crop the full table if needed but visually highlight or verbally isolate the key rows/columns/coefficient.

## Formulas

- Convert LaTeX formulas from the Word brief into native Office equation structures when tooling supports it.
- In PowerPoint, prefer native equation objects or Office-compatible equation XML. If the environment cannot create native equations, use high-resolution equation images only as a fallback and report that limitation.
- Use the configured formula font when possible; otherwise use the Office equation default, usually Cambria Math, and keep the equation visually consistent with the deck.
- Do not leave formulas as raw LaTeX strings in the final visible slide body unless explicitly requested.

## Content Fidelity

- PPT正文内容和 Word 文档保持一致.
- Preserve all core analytical points, formulas, and figure/table interpretations.
- Condense phrasing only for slide readability; do not remove substantive content.
- Keep all core concepts, methods, variables, model names, and proper nouns as `中文翻译（English original）`.

## Verification

Before delivery:

- Open or render the deck when possible.
- Check that no text runs outside slide boundaries.
- Check that all title and body fonts follow the requested Chinese/English rules where tooling allows.
- Check that custom fonts were applied or unavailable fonts were replaced by the declared fallback.
- Check that figure/table crops are readable.
- Check that formulas are visible and not raw broken code.
- Run `scripts/inspect_pptx.py` for a structural text-density pass.
