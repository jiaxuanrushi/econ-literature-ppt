#!/usr/bin/env python
"""Extract text and selected page images from a paper PDF using Poppler tools."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path


def require_tool(name: str) -> str:
    path = shutil.which(name)
    if not path:
        raise SystemExit(f"Required tool not found on PATH: {name}")
    return path


def run(command: list[str]) -> None:
    result = subprocess.run(command, check=False, capture_output=True, text=True)
    if result.returncode != 0:
        raise SystemExit(result.stderr.strip() or f"Command failed: {' '.join(command)}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--out", type=Path, default=Path("paper_assets"))
    parser.add_argument("--pages", default="", help="Comma-separated 1-based pages to render as PNG.")
    parser.add_argument("--dpi", type=int, default=180)
    args = parser.parse_args()

    if not args.pdf.exists():
        raise SystemExit(f"PDF not found: {args.pdf}")

    pdftotext = require_tool("pdftotext")
    pdftoppm = require_tool("pdftoppm")
    args.out.mkdir(parents=True, exist_ok=True)

    text_path = args.out / "paper_text.txt"
    run([pdftotext, "-layout", "-enc", "UTF-8", str(args.pdf), str(text_path)])

    rendered = []
    pages = [int(p.strip()) for p in args.pages.split(",") if p.strip()]
    for page_num in pages:
        prefix = args.out / f"page_{page_num:03d}"
        run([pdftoppm, "-f", str(page_num), "-l", str(page_num), "-r", str(args.dpi), "-png", str(args.pdf), str(prefix)])
        matches = sorted(args.out.glob(f"page_{page_num:03d}-*.png"))
        rendered.extend(str(path) for path in matches)

    print(json.dumps({"pdf": str(args.pdf), "text": str(text_path), "rendered": rendered}, indent=2))


if __name__ == "__main__":
    main()
