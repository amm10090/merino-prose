#!/usr/bin/env python3
"""Check the appearance, page geometry, and content of a generated A4 PDF."""

import argparse
from collections import Counter
from pathlib import Path
import re
import sys
import unicodedata

import pymupdf
from PIL import Image, ImageChops, ImageDraw

MM_PER_PT = 25.4 / 72
SCALE = 2


def normalize(text):
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", text))


def hex_color(rgb):
    return "#%02x%02x%02x" % rgb


def appearance(rgb):
    red, green, blue = rgb
    luminance = 0.2126 * red + 0.7152 * green + 0.0722 * blue
    if luminance < 96:
        return "dark"
    if luminance > 192:
        return "light"
    return "mid-tone"


def margins(rect, width, height):
    left, top, right, bottom = rect
    return tuple(value * MM_PER_PT for value in (left, top, width - right, height - bottom))


def format_margins(values):
    if values is None:
        return "—"
    return "/".join(f"{value:.1f}" for value in values)


def page_measurements(page, exclude):
    pixmap = page.get_pixmap(matrix=pymupdf.Matrix(SCALE, SCALE), alpha=False)
    image = Image.frombytes("RGB", (pixmap.width, pixmap.height), pixmap.samples)
    coarse = image.resize((100, 140), Image.Resampling.NEAREST)
    paper = Counter(coarse.get_flattened_data()).most_common(1)[0][0]
    left, right = 2, image.width - 3
    top, bottom = 2, image.height - 3
    mid_x, mid_y = image.width // 2, image.height // 2
    points = ((left, top), (mid_x, top), (right, top), (left, mid_y),
              (right, mid_y), (left, bottom), (mid_x, bottom), (right, bottom))
    edge = [image.getpixel(point) for point in points]
    foregrounds = Counter()
    body_boxes = []
    excluded_boxes = []
    for block in page.get_text("dict", flags=pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES)["blocks"]:
        for line in block["lines"]:
            text = "".join(span["text"] for span in line["spans"]).strip()
            if not text:
                continue
            box = pymupdf.Rect(line["bbox"])
            if any(pattern.search(text) for pattern in exclude):
                excluded_boxes.append(box)
                continue
            body_boxes.append(box)
            for span in line["spans"]:
                foregrounds[span["color"]] += len(span["text"].strip())
    if body_boxes:
        body = body_boxes[0]
        for box in body_boxes[1:]:
            body |= box
        body_edges = margins(body, page.rect.width, page.rect.height)
    else:
        body_edges = None

    difference = ImageChops.difference(image, Image.new("RGB", image.size, paper))
    red, green, blue = difference.split()
    mask = ImageChops.lighter(ImageChops.lighter(red, green), blue).point(
        lambda value: 255 if value >= 18 else 0
    )
    draw = ImageDraw.Draw(mask)
    for box in excluded_boxes:
        draw.rectangle(tuple((box * SCALE).irect), fill=0)
    visible = mask.getbbox()
    ink_edges = margins(tuple(value / SCALE for value in visible), page.rect.width, page.rect.height) if visible else None
    foreground = f"#{foregrounds.most_common(1)[0][0]:06x}" if foregrounds else "—"
    return paper, edge, foreground, body_edges, ink_edges, len(excluded_boxes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--paper", choices=("light", "dark"))
    parser.add_argument("--min-margin", type=float, default=0, metavar="MM")
    parser.add_argument("--min-pages", type=int, default=1)
    parser.add_argument("--exclude-line", action="append", type=re.compile, default=[], metavar="REGEX",
                        help="exclude known header/footer text from body and ink measurements")
    parser.add_argument("--require", action="append", default=[], metavar="TEXT",
                        help="require text anywhere in the PDF, ignoring whitespace")
    args = parser.parse_args()

    errors = []
    with pymupdf.open(args.pdf) as document:
        print(f"{args.pdf.name}: {len(document)} page(s); creator: {document.metadata.get('creator', '')}")
        if len(document) < args.min_pages:
            errors.append(f"expected at least {args.min_pages} pages")
        text = normalize("".join(page.get_text() for page in document))
        for marker in args.require:
            if normalize(marker) not in text:
                errors.append(f"missing text {marker!r}")
        for number, page in enumerate(document, start=1):
            paper, edge, foreground, body, ink, excluded = page_measurements(page, args.exclude_line)
            edge_colors = ",".join(sorted({hex_color(rgb) for rgb in edge}))
            print(f"p{number} paper={hex_color(paper)} edge={edge_colors} text={foreground} "
                  f"L/T/R/B mm: text={format_margins(body)} ink={format_margins(ink)} excluded={excluded}")
            width, height = page.rect.width * MM_PER_PT, page.rect.height * MM_PER_PT
            if abs(width - 210) > 1 or abs(height - 297) > 1:
                errors.append(f"page {number}: expected A4, got {width:.1f} × {height:.1f} mm")
            if args.paper and (appearance(paper) != args.paper or any(appearance(rgb) != args.paper for rgb in edge)):
                errors.append(f"page {number}: expected {args.paper} paper through the edges")
            for kind, values in (("body text", body), ("visible ink", ink)):
                if values is not None and min(values) < args.min_margin:
                    errors.append(f"page {number}: {kind} gets within {min(values):.1f} mm of an edge "
                                  f"(expected ≥ {args.min_margin:g} mm)")
    for error in errors:
        print(f"FAIL: {error}", file=sys.stderr)
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
