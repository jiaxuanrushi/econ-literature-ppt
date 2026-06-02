# Structured Word Brief Workflow

Use this workflow for version0.2-style requests: generate the PPT source content as a Word document from the PDF.

## Output File

Create a `.docx` Word document. Use clear heading levels following the paper's structure. Prefer bullet points with explicit hierarchy, concise academic Chinese, and English originals preserved for technical terms.

## Required Content

Include:

- 文献信息:
  - 文章中文名称.
  - English title.
  - Authors.
  - Publication year.
  - Journal or working-paper series.
  - Keywords in English.
  - Full Chinese translation of the abstract.
- 引言部分:
  - Research background.
  - Literature review.
  - Core research question.
  - Contribution.
- 理论部分, if present:
  - Theory model.
  - Assumptions.
  - All mathematical formulas and derivations that matter to the paper.
  - Economic intuition.
- 实验部分设计方案及结果, if present:
  - Experimental design.
  - Treatment/control, sample, procedure, outcomes.
  - Results and interpretation.
- 实证部分及结果, if present:
  - Data.
  - Variables.
  - Empirical strategy.
  - Identification assumptions.
  - Main results.
  - Robustness, mechanisms, heterogeneity.
- 结论与讨论:
  - Main conclusions.
  - Policy or welfare implications.
  - Limitations.
  - Seminar discussion questions.
- Additional sections:
  - If the paper has important sections not listed above, add them according to the original title structure.

## Terms and Concepts

For all core concepts, methods, variables, model names, and proper nouns, use:

`中文翻译（English original）`

Examples:

- 双重差分法（difference-in-differences）
- 工具变量（instrumental variable）
- 全要素生产率（total factor productivity）

## Formulas

- Convert formulas into native Word equation structures when possible, preferably OMML/Office equations.
- Keep a LaTeX source representation in the workflow if needed, but the visible Word output should show structured equations, not plain raw LaTeX text.
- Explain each formula's economic meaning, variables, parameters, and derivation steps when the paper relies on the formula.
- Do not skip derivations requested by the user. If a proof is too long for the main text, place the detailed derivation in a clearly labeled subsection.

## Figure and Table Integration

- Do not collect all figures/tables at the end.
- Insert each figure/table crop near the related section.
- For every figure/table, add a detailed bullet-point interpretation:
  - What the figure/table reports.
  - How to read the axes, rows, columns, coefficients, estimates, or panels.
  - The key empirical or theoretical takeaway.
  - How it supports, weakens, or qualifies the paper's argument.

## Style

- Use concise academic Chinese.
- Prefer layered bullets over long paragraphs.
- Preserve all information needed to make the final PPT.
- Do not shrink the brief into a generic summary; this Word file is the source for slide production.
