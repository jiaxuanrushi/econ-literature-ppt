#!/usr/bin/env python
"""Inspect a PPTX for slide count and dense text using only Python stdlib."""

from __future__ import annotations

import argparse
import json
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}


def extract_text(xml: bytes) -> list[str]:
    root = ET.fromstring(xml)
    return [node.text or "" for node in root.findall(".//a:t", NS)]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("pptx", type=Path)
    parser.add_argument("--dense-word-threshold", type=int, default=95)
    args = parser.parse_args()

    with zipfile.ZipFile(args.pptx) as zf:
        names = sorted(
            [name for name in zf.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", name)],
            key=lambda x: int(re.search(r"slide(\d+)\.xml", x).group(1)),
        )
        slides = []
        warnings = []
        for idx, name in enumerate(names, start=1):
            texts = [t.strip() for t in extract_text(zf.read(name)) if t.strip()]
            words = sum(len(t.split()) for t in texts)
            title = texts[0] if texts else ""
            slides.append({"slide": idx, "title": title, "text_runs": len(texts), "words": words})
            if words > args.dense_word_threshold:
                warnings.append(f"Slide {idx} may be dense: {words} words")

    print(json.dumps({"file": str(args.pptx), "slide_count": len(slides), "slides": slides, "warnings": warnings}, indent=2))


if __name__ == "__main__":
    main()
