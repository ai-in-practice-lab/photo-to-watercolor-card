#!/usr/bin/env python3
"""Build a print-ready folded A5 outer spread from an approved A6 cover."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageFilter, ImageStat
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("cover", type=Path)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--basename", default="folded-card-print")
    parser.add_argument("--bleed-mm", type=float, default=0.0)
    parser.add_argument("--pixels-per-mm", type=int, default=20)
    return parser.parse_args()


def sample_paper(image: Image.Image) -> tuple[int, int, int]:
    rgb = image.convert("RGB")
    w, h = rgb.size
    size = max(12, min(w, h) // 30)
    boxes = ((0, 0, size, size), (w-size, 0, w, size),
             (0, h-size, size, h), (w-size, h-size, w, h))
    means = [ImageStat.Stat(rgb.crop(box)).mean[:3] for box in boxes]
    return tuple(round(sum(m[i] for m in means) / len(means)) for i in range(3))


def cover_resize(image: Image.Image, width: int, height: int) -> Image.Image:
    scale = max(width / image.width, height / image.height)
    resized = image.resize(
        (round(image.width * scale), round(image.height * scale)),
        Image.Resampling.LANCZOS,
    )
    left = (resized.width - width) // 2
    top = (resized.height - height) // 2
    cropped = resized.crop((left, top, left + width, top + height))
    return cropped.filter(ImageFilter.UnsharpMask(radius=0.8, percent=35, threshold=3))


def main() -> None:
    args = parse_args()
    if args.bleed_mm < 0:
        raise ValueError("--bleed-mm must be non-negative")
    source = Image.open(args.cover).convert("RGB")
    args.output_dir.mkdir(parents=True, exist_ok=True)

    width_mm = 210 + 2 * args.bleed_mm
    height_mm = 148 + 2 * args.bleed_mm
    width_px = round(width_mm * args.pixels_per_mm)
    height_px = round(height_mm * args.pixels_per_mm)
    fold_x = round((105 + args.bleed_mm) * args.pixels_per_mm)

    spread = Image.new("RGB", (width_px, height_px), sample_paper(source))
    front = cover_resize(source, width_px - fold_x, height_px)
    spread.paste(front, (fold_x, 0))

    png_path = args.output_dir / f"{args.basename}-4k.png"
    pdf_path = args.output_dir / f"{args.basename}.pdf"
    dpi = args.pixels_per_mm * 25.4
    spread.save(png_path, "PNG", dpi=(dpi, dpi), optimize=False)

    pdf = canvas.Canvas(str(pdf_path), pagesize=(width_mm * mm, height_mm * mm))
    pdf.drawImage(str(png_path), 0, 0, width_mm * mm, height_mm * mm,
                  preserveAspectRatio=False, mask=None)
    pdf.showPage()
    pdf.save()

    print(f"PNG: {png_path}")
    print(f"PDF: {pdf_path}")
    print(f"Pixels: {width_px}x{height_px}; physical: {width_mm}x{height_mm} mm")


if __name__ == "__main__":
    main()
