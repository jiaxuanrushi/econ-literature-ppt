#!/usr/bin/env python
"""Build a simple seminar PPTX from a JSON outline using only Python stdlib."""

from __future__ import annotations

import argparse
import html
import json
import zipfile
from pathlib import Path


EMU_W = 12192000
EMU_H = 6858000


def esc(text: object) -> str:
    return html.escape(str(text or ""), quote=True)


def text_box(x: int, y: int, cx: int, cy: int, text: str, size: int, bold: bool = False, color: str = "1F2937", idx: int = 2) -> str:
    bold_xml = "<a:b/>" if bold else ""
    lines = str(text or "").splitlines() or [""]
    paragraphs = []
    for line in lines:
        paragraphs.append(
            f'<a:p><a:r><a:rPr lang="en-US" sz="{size * 100}">{bold_xml}<a:solidFill><a:srgbClr val="{color}"/></a:solidFill></a:rPr><a:t>{esc(line)}</a:t></a:r><a:endParaRPr lang="en-US" sz="{size * 100}"/></a:p>'
        )
    body = "".join(paragraphs)
    return f"""
    <p:sp>
      <p:nvSpPr><p:cNvPr id="{idx}" name="TextBox {idx}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
      <p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>
      <p:txBody><a:bodyPr wrap="square" rtlCol="0"/><a:lstStyle/>{body}</p:txBody>
    </p:sp>"""


def slide_xml(title: str, bullets: list[str], notes: str = "", slide_no: int = 1) -> str:
    shapes = [
        text_box(550000, 320000, 11100000, 650000, title, 30, True, "1F2937", 2),
        text_box(650000, 1120000, 11200000, 4200000, "\n".join(f"- {b}" for b in bullets[:6]), 21, False, "1F2937", 3),
        text_box(650000, 6240000, 11200000, 250000, notes, 8, False, "6B7280", 4) if notes else "",
    ]
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld><p:spTree>
    <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
    <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
    {''.join(shapes)}
  </p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>"""


def write_pptx(data: dict, out: Path) -> None:
    slides = [{"title": data.get("title", "Economics Paper Presentation"), "bullets": [data.get("subtitle", ""), data.get("footer", "")], "notes": ""}]
    slides.extend(data.get("slides", []))
    slide_count = len(slides)

    content_types = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">',
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
        '<Default Extension="xml" ContentType="application/xml"/>',
        '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
    ]
    for i in range(1, slide_count + 1):
        content_types.append(f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>')
    content_types.append("</Types>")

    sld_ids = "".join(f'<p:sldId id="{255 + i}" r:id="rId{i}"/>' for i in range(1, slide_count + 1))
    presentation = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:sldSz cx="{EMU_W}" cy="{EMU_H}" type="screen16x9"/>
  <p:notesSz cx="{6858000}" cy="{9144000}"/>
  <p:sldIdLst>{sld_ids}</p:sldIdLst>
</p:presentation>"""

    rels = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>', '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">']
    for i in range(1, slide_count + 1):
        rels.append(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>')
    rels.append("</Relationships>")

    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", "\n".join(content_types))
        zf.writestr("_rels/.rels", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>
</Relationships>""")
        zf.writestr("ppt/presentation.xml", presentation)
        zf.writestr("ppt/_rels/presentation.xml.rels", "\n".join(rels))
        for i, slide in enumerate(slides, start=1):
            zf.writestr(f"ppt/slides/slide{i}.xml", slide_xml(slide.get("title", "Slide"), slide.get("bullets", []), slide.get("notes", ""), i))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("outline", type=Path, help="JSON with title, subtitle, slides[]")
    parser.add_argument("--out", type=Path, default=Path("econ_literature_presentation.pptx"))
    args = parser.parse_args()

    data = json.loads(args.outline.read_text(encoding="utf-8"))
    write_pptx(data, args.out)
    print(args.out)


if __name__ == "__main__":
    main()
