# econ-literature-ppt

Codex skill for economics literature reading workflows.

## Contents

- `skills/econ-literature-ppt/`: installable Codex skill folder.
- `templates/`: bundled blue-green PowerPoint templates for literature presentations.
- `TEMPLATE_NOTES.md`: template slide inventory and validation notes.

## Install

Copy `skills/econ-literature-ppt` into your Codex skills directory:

```powershell
Copy-Item -Recurse .\skills\econ-literature-ppt C:\Users\21162\.codex\skills\
```

Then start a new Codex thread and invoke:

```text
Use $econ-literature-ppt to create a Chinese Word literature brief and final PPT from this economics paper PDF.
```

## Default Templates

- `blue-green-academic.pptx`: default academic blue-green style.
- `deep-teal-seminar.pptx`: formal dark navy and teal seminar style.
- `clean-blue-green.pptx`: light, spacious blue-green style for long reading reports.
