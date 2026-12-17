#!/usr/bin/env python3
"""Fill the transparent areas of a Merino Prose dark-profile PDF."""

import argparse
from itertools import count
import os
from pathlib import Path
from shlex import quote
import sys
import tempfile

import pymupdf

PAPER = tuple(channel / 255 for channel in (13, 17, 23))


def add_paper(source, output, *, unique=False):
    if not unique and os.path.lexists(output):
        raise FileExistsError(f"{output.name} already exists")
    with tempfile.TemporaryDirectory(dir=output.parent) as working_dir:
        staged = Path(working_dir) / "dark.pdf"
        with pymupdf.open(source) as document:
            if not document.is_pdf or document.needs_pass or not len(document):
                raise ValueError("expected an unencrypted PDF with at least one page")
            for page in document:
                page.draw_rect(page.rect * page.derotation_matrix, fill=PAPER, color=None, overlay=False)
            document.save(staged, garbage=3, deflate=True)
        candidate = output
        for number in count(2):
            try:
                os.link(staged, candidate)
            except FileExistsError:
                if not unique:
                    raise FileExistsError(f"{candidate.name} already exists") from None
                candidate = output.with_name(f"{output.stem}-{number}{output.suffix}")
            else:
                return candidate


def typora_command():
    # Keep literal dollar signs in setup paths separate from Typora placeholders.
    paths = (sys.executable, str(Path(__file__).resolve()))
    python, script = ("'$'".join(quote(part) for part in path.split("$")) for path in paths)
    return f'{python} {script} --unique -- "${{outputPath}}"'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("pdf", nargs="?", type=Path, help="PDF exported with the Merino Dark profile")
    mode.add_argument("--typora-command", action="store_true", help="print the Typora after-export command")
    parser.add_argument("-o", "--output", type=Path, help="new PDF path, defaults to INPUT-dark.pdf")
    parser.add_argument("--unique", action="store_true", help="use a numbered name if the output already exists")
    args = parser.parse_args()
    if args.typora_command:
        if args.output or args.unique:
            parser.error("--typora-command cannot be combined with --output or --unique")
        print(typora_command())
        return

    output = args.output or args.pdf.with_name(f"{args.pdf.stem}-dark.pdf")
    try:
        written = add_paper(args.pdf, output, unique=args.unique)
    except (OSError, RuntimeError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(written)


if __name__ == "__main__":
    main()
