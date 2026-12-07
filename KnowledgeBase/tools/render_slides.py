#!/usr/bin/env python3
"""Render every page of a slide deck and build 2x2 contact sheets.

Usage:
    python3 render_slides.py DECK.pdf [OUTDIR] [DPI]

Outputs:
    OUTDIR/pages/slide-001.png ...   full-resolution page renders
    OUTDIR/sheets/sheet-001.jpg ...  2x2 overview sheets with page numbers
    OUTDIR/slides_text.txt           pdftotext -layout dump (reference only)
    OUTDIR/README.txt                inventory and instructions

The auditor MUST look at the PNG/JPG images. The text dump is only a helper:
many formulas, diagrams, arrows and labels exist only in the rendered slide.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def page_number(path: Path) -> int:
    match = re.search(r"(\d+)$", path.stem)
    return int(match.group(1)) if match else 0


def load_font(size: int) -> ImageFont.ImageFont:
    for candidate in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/dejavu/DejaVuSans.ttf",
    ):
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def fit(image: Image.Image, width: int, height: int) -> Image.Image:
    image = image.convert("RGB")
    scale = min(width / image.width, height / image.height)
    new_size = (max(1, int(image.width * scale)), max(1, int(image.height * scale)))
    return image.resize(new_size, Image.LANCZOS)


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2

    pdf = Path(sys.argv[1]).expanduser().resolve()
    if not pdf.exists():
        print(f"PDF not found: {pdf}", file=sys.stderr)
        return 1

    outdir = Path(sys.argv[2]).expanduser().resolve() if len(sys.argv) > 2 else Path("/tmp/slide-audit") / pdf.stem
    dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 140

    if outdir.exists():
        shutil.rmtree(outdir)
    pages_dir = outdir / "pages"
    sheets_dir = outdir / "sheets"
    pages_dir.mkdir(parents=True, exist_ok=True)
    sheets_dir.mkdir(parents=True, exist_ok=True)

    subprocess.run(
        ["pdftoppm", "-r", str(dpi), "-png", str(pdf), str(pages_dir / "slide")],
        check=True,
    )
    pages = sorted(pages_dir.glob("slide-*.png"), key=page_number)
    if not pages:
        print("No pages rendered", file=sys.stderr)
        return 1

    text = subprocess.run(
        ["pdftotext", "-layout", str(pdf), "-"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    (outdir / "slides_text.txt").write_text(text, encoding="utf-8")

    cell_w, cell_h = 1200, 900
    margin, label_h = 30, 34
    font = load_font(22)
    sheet_w = cell_w * 2 + margin * 3
    sheet_h = (cell_h + label_h) * 2 + margin * 3

    for sheet_index, start in enumerate(range(0, len(pages), 4), start=1):
        batch = pages[start : start + 4]
        canvas = Image.new("RGB", (sheet_w, sheet_h), "white")
        draw = ImageDraw.Draw(canvas)

        for slot, page in enumerate(batch):
            row, col = divmod(slot, 2)
            x = margin + col * (cell_w + margin)
            y = margin + row * (cell_h + label_h + margin)
            draw.text((x, y), f"page {page_number(page)}", fill="black", font=font)
            image = fit(Image.open(page), cell_w, cell_h)
            canvas.paste(image, (x, y + label_h))

        sheet_path = sheets_dir / f"sheet-{sheet_index:03d}.jpg"
        canvas.save(sheet_path, quality=90, optimize=True)

    readme = outdir / "README.txt"
    readme.write_text(
        "\n".join(
            [
                f"Deck: {pdf}",
                f"Pages: {len(pages)}",
                f"DPI: {dpi}",
                "",
                "pages/  full-resolution page images. Open these for dense diagrams and formulas.",
                "sheets/ 2x2 contact sheets with page labels. Use them to inspect every page quickly.",
                "slides_text.txt  pdftotext dump. Reference only; never use it as the sole source.",
                "",
                "Audit rule: inspect every sheet, and open the full page for every diagram, formula,",
                "table, arrow, legend, or low-text page. Do not infer visual content from the text dump.",
            ]
        ),
        encoding="utf-8",
    )

    print(f"outdir: {outdir}")
    print(f"pages: {len(pages)}")
    print(f"sheets: {(len(pages) + 3) // 4}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
