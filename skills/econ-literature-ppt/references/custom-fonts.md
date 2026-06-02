# Custom Font Rules

Use this reference whenever the user requests non-default fonts, font sizes, colors, or a personalized Word/PPT style.

## Precedence

Apply font settings in this order:

1. Explicit font instructions in the current user request.
2. A user-provided font profile file, if present.
3. A named profile in `assets/font_profiles.json`.
4. The skill default profile.
5. The original PPT template fonts if a requested font is unavailable.

Do not hardcode Microsoft YaHei and Times New Roman when the user asks for a different style.

## Font Profile Fields

A font profile may define:

- `title_zh_font`
- `title_en_font`
- `body_zh_font`
- `body_en_font`
- `caption_zh_font`
- `caption_en_font`
- `formula_font`
- `title_size`
- `body_size`
- `caption_size`
- `footnote_size`
- `title_color`
- `body_color`
- `accent_color`
- `fallback_zh_font`
- `fallback_en_font`

Treat missing fields as inherited from the default profile.

## Mixed Chinese and English Text

- Apply the Chinese font to Chinese characters and punctuation adjacent to Chinese text.
- Apply the English font to Latin text, numbers, variable names, journal names, author names, and English keywords.
- Preserve English originals in `中文翻译（English original）`; do not convert English originals into Chinese font if the document tool supports run-level fonts.
- If the tool cannot apply run-level fonts, choose the body Chinese font for mixed Chinese paragraphs and use English font for standalone English titles, keywords, references, and equations.

## Common User Requests

Support requests such as:

- `中文全部用宋体，英文全部用 Times New Roman`
- `标题用黑体，正文用微软雅黑，英文用 Arial`
- `使用思源黑体作为中文字体，字号 20`
- `正文 16 号，标题 24 号，绿色标题改为蓝色`
- `公式用 Cambria Math`
- `按这个 font_profile.json 的配置做`

## Font Availability

- On Windows, installed fonts can often be checked under `C:\Windows\Fonts`.
- If a requested font is unavailable, use the profile fallback and report the substitution.
- Do not download fonts unless the user explicitly asks and approves network or installation steps.
- For portable deliverables, prefer common Office fonts unless the user intentionally requests a special font.

## Word and PowerPoint Application

- For Word, set document styles for headings, body text, captions, tables, footnotes, and equations where tooling allows.
- For PowerPoint, apply fonts to slide masters/layouts when possible; otherwise apply them to each text run.
- Keep title placement and template geometry unchanged unless the font change creates overflow.
- Re-check overflow after changing fonts because different fonts occupy different widths.
