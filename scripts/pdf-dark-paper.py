#!/usr/bin/env python3
"""Fill the transparent areas of a Merino Prose dark-profile PDF."""

import argparse
import os
from pathlib import Path
import tempfile

import pymupdf

PAPER = tuple(channel / 255 for channel in (13, 17, 23))


def add_paper(source, output):
    if output.exists():
        raise FileExistsError(f"{output.name} already exists")
    with tempfile.TemporaryDirectory(dir=output.parent) as working_dir:
        staged = Path(working_dir) / "dark.pdf"
        with pymupdf.open(source) as document:
            if not document.is_pdf or document.needs_pass or not len(document):
                raise ValueError("expected an unencrypted PDF with at least one page")
            for page in document:
                page.draw_rect(page.rect * page.derotation_matrix, fill=PAPER, color=None, overlay=False)
            document.save(staged, garbage=3, deflate=True)
        os.link(staged, output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, help="PDF exported with the Merino Dark profile")
    parser.add_argument("-o", "--output", type=Path, help="new PDF path, defaults to INPUT-dark.pdf")
    args = parser.parse_args()
    output = args.output or args.pdf.with_name(f"{args.pdf.stem}-dark.pdf")
    try:
        add_paper(args.pdf, output)
    except (OSError, RuntimeError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(output)


if __name__ == "__main__":
    main()
