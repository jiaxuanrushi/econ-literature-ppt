---
name: econ-literature-ppt
description: Create deep Chinese economics literature reading materials and usable group-meeting PPTX decks from paper PDFs. Use when Codex is asked to read an economics article PDF, generate paragraph-by-paragraph Chinese interpretation, produce a Word literature brief with formulas and figure/table explanations, customize Word/PPT fonts, or make a PPT/PPTX from the brief, original PDF figures/tables, and a PowerPoint template such as 模板2.0; supports applied micro, macro, finance, development, labor, public, IO, environmental, theory, structural, and quantitative papers.
---

# Econ Literature PPT

## Goal

Produce a complete graduate-level economics literature workflow from a paper PDF: first a faithful paragraph-level Chinese reading when requested, then a structured Chinese Word brief, then a presentation-ready PPTX using the Word brief as body content, the original PDF as the figure/table source, and the user's PPT template when provided.

## Required Workflow

1. Confirm inputs and deliverables.
   - Require the paper PDF. If no PDF is available, ask the user to provide it.
   - Ask for or locate the PPT template when the user requests final PPT production, especially files named like `模板2.0.pptx`. If no template is provided, select an appropriate default from `assets/templates/template_manifest.json`.
   - Confirm any user-specified font requirements. If none are specified, use the default profile in `assets/font_profiles.json`.
   - Infer defaults when unspecified: Chinese literature report, graduate economics group meeting, dense but readable slides, no arbitrary content deletion.
   - Preserve English names. Keep core concepts, methods, variables, model names, and proper nouns as `中文翻译（English original）`.

2. Extract and inspect the paper completely.
   - Read title, authors, abstract, introduction, literature review, model or empirical strategy, data, main tables/figures, robustness, mechanisms, conclusion, appendix sections that affect identification or interpretation.
   - Use `scripts/extract_pdf_assets.py` when page images, figure crops, or raw text extraction would help.
   - Do not rely only on the abstract or introduction.

3. Classify the paper type.
   - Use `references/paper-reading-framework.md` to classify the paper as empirical causal, measurement/facts, theory, structural/quantitative, macro, policy evaluation, or mixed.
   - Read `references/identification-checklist.md` for empirical, causal, event-study, IV, DID, RDD, structural, or model-based papers.

4. Choose the requested stage.
   - For full preliminary interpretation, follow `references/full-reading-word.md`.
   - For PPT content generation as a Word document, follow `references/content-brief-word.md`.
   - For final PPT production, follow `references/ppt-production.md` and use the content brief Word document as the main source.
   - For any non-default font request, follow `references/custom-fonts.md`.

5. Build and verify artifacts.
   - Create real `.docx` and `.pptx` files when requested, not only markdown outlines.
   - Convert formulas into native Word/PowerPoint equation structures when the available tooling supports OMML or Office equations. Do not leave formulas as raw plain text unless explicitly reporting a tooling limitation.
   - Insert PDF figure/table crops near the corresponding interpretation section, not as a separate bulk appendix.
   - Use `assets/templates/`, `assets/seminar_theme.json`, and `assets/font_profiles.json` for fallback styling when no template or custom font profile is provided.
   - If no richer deck-generation tool is available, prepare a JSON outline and run `scripts/build_pptx_from_outline.py` only as a fallback.

6. Verify the output.
   - Render or inspect the PPTX before delivery when possible.
   - Check slide count, title/body overflow, unreadable figures, citation details, Chinese/English font rules, formula rendering, and whether every central claim is grounded in the paper.
   - Check that custom font requirements were applied or clearly report any unavailable font fallback.
   - Run `scripts/inspect_pptx.py` for a quick structural check.

7. Deliver the final artifact.
   - Provide the `.docx` and/or `.pptx` paths and a concise summary of what was produced.
   - Mention any limitations, such as unreadable scanned pages, missing appendix access, unavailable fonts, or figures that could not be extracted cleanly.

## Output Standards

- Make the Word and PPT usable without extra rewriting.
- Do not omit or silently compress requested body content. Split across more pages/slides instead.
- Apply font customization consistently across titles, body text, captions, notes, tables, formulas, and English/Chinese mixed text when tooling allows.
- Explain identification assumptions and threats plainly.
- Distinguish the authors' claims from your interpretation.
- Include conclusion/discussion material and seminar questions when making PPT.
- Add complete literature information and citation details.
- Keep charts, tables, and equations legible at presentation scale.

## Resource Guide

- `references/paper-reading-framework.md`: paper-type routing and what to extract.
- `references/slide-deck-blueprint.md`: recommended deck structure and slide-level expectations.
- `references/identification-checklist.md`: method and credibility checks for economics papers.
- `references/presentation-style.md`: academic slide-writing and visual style rules.
- `references/full-reading-word.md`: version0.1 paragraph-level Chinese reading workflow.
- `references/content-brief-word.md`: version0.2 structured Word content-generation workflow.
- `references/ppt-production.md`: final PPT production rules using Word, PDF, and template 2.0.
- `references/custom-fonts.md`: font customization rules and precedence.
- `assets/seminar_theme.json`: default design tokens for generated decks.
- `assets/font_profiles.json`: default and example custom font profiles.
- `assets/templates/`: bundled editable PPTX templates and a `template_manifest.json` selector.
- `scripts/extract_pdf_assets.py`: extract PDF text and page PNGs.
- `scripts/build_pptx_from_outline.py`: fallback PPTX builder from a structured JSON outline.
- `scripts/inspect_pptx.py`: summarize a PPTX and flag dense slides.
