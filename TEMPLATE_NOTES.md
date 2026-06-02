# Template Notes

The package includes three editable blue-green PPTX templates:

- `blue-green-academic.pptx`
- `deep-teal-seminar.pptx`
- `clean-blue-green.pptx`

Each template contains 7 starter slides:

1. Cover
2. Literature information
3. Section divider
4. Background / research question with figure placeholder
5. Theory model / identification strategy
6. Main results and figure/table interpretation
7. Conclusion and discussion

Validation performed:

- PPTX zip structure generated successfully.
- Skill `inspect_pptx.py` can read all three templates.
- Each template reports 7 slides and readable text runs.

Known limitation:

- LibreOffice headless PDF conversion timed out in this environment with a `libpng error: Write Error`, so visual PDF rendering was not completed here.
