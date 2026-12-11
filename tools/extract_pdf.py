#!/usr/bin/env python3
"""Extract bilingual Yukon PDF pages into auditable, position-preserving text.

This is the first stage only. It does not infer legal sections or references.
Poppler's bbox layout is retained so English and French columns can be split
without flattening page order or losing the source coordinates.
"""

from __future__ import annotations

import argparse
import html.parser
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


class BBoxParser(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.pages: list[dict[str, Any]] = []
        self.page: dict[str, Any] | None = None
        self.line: dict[str, Any] | None = None
        self.word: dict[str, Any] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        # HTMLParser normalizes attribute names to lowercase.
        attrs_map = {key.lower(): value for key, value in attrs}
        if tag == "page":
            self.page = {
                "width": float(attrs_map.get("width") or 0),
                "height": float(attrs_map.get("height") or 0),
                "lines": [],
            }
            self.pages.append(self.page)
        elif tag == "line" and self.page is not None:
            self.line = {
                "xMin": float(attrs_map.get("xmin") or 0),
                "yMin": float(attrs_map.get("ymin") or 0),
                "xMax": float(attrs_map.get("xmax") or 0),
                "yMax": float(attrs_map.get("ymax") or 0),
                "words": [],
            }
        elif tag == "word" and self.line is not None:
            self.word = {
                "xMin": float(attrs_map.get("xmin") or 0),
                "yMin": float(attrs_map.get("ymin") or 0),
                "xMax": float(attrs_map.get("xmax") or 0),
                "yMax": float(attrs_map.get("ymax") or 0),
                "text": "",
            }

    def handle_data(self, data: str) -> None:
        if self.word is not None:
            self.word["text"] += data

    def handle_endtag(self, tag: str) -> None:
        if tag == "word" and self.word is not None and self.line is not None:
            text = self.word["text"].strip()
            if text:
                self.line["words"].append({**self.word, "text": text})
            self.word = None
        elif tag == "line" and self.line is not None and self.page is not None:
            if self.line["words"]:
                self.page["lines"].append(self.line)
            self.line = None
        elif tag == "page":
            self.page = None


def poppler_lines(pdf: Path) -> list[dict[str, Any]]:
    proc = subprocess.run(
        ["pdftotext", "-bbox-layout", str(pdf), "-"],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode != 0:
        raise RuntimeError(f"pdftotext failed ({proc.returncode}): {proc.stderr.strip()}")
    parser = BBoxParser()
    parser.feed(proc.stdout)
    if not parser.pages:
        raise RuntimeError("pdftotext returned no page geometry")

    result: list[dict[str, Any]] = []
    for page_no, page in enumerate(parser.pages, start=1):
        # The two language columns are not always symmetric about the page
        # midpoint (e.g. a French title can begin left of centre). Find the
        # largest whitespace gap near the centre of all word centres.
        centres = sorted(
            (word["xMin"] + word["xMax"]) / 2
            for line in page["lines"]
            for word in line["words"]
        )
        candidates = [
            (right - left, (left + right) / 2)
            for left, right in zip(centres, centres[1:])
            if page["width"] * 0.35 <= (left + right) / 2 <= page["width"] * 0.65
        ]
        if candidates:
            _, midpoint = max(candidates)
        else:
            midpoint = page["width"] / 2
        for line_no, line in enumerate(page["lines"], start=1):
            columns: dict[str, list[dict[str, Any]]] = {"en": [], "fr": []}
            for word in line["words"]:
                center = (word["xMin"] + word["xMax"]) / 2
                columns["en" if center < midpoint else "fr"].append(word)
            split_across_columns = bool(columns["en"] and columns["fr"])
            for language, words in columns.items():
                if not words:
                    continue
                text = " ".join(word["text"] for word in words)
                result.append(
                    {
                        "page": page_no,
                        "source_line": line_no,
                        "language": language,
                        "page_width": page["width"],
                        "page_height": page["height"],
                        "column_boundary": midpoint,
                        "xMin": min(word["xMin"] for word in words),
                        "yMin": line["yMin"],
                        "xMax": max(word["xMax"] for word in words),
                        "yMax": line["yMax"],
                        "text": text,
                        "split_source_line": split_across_columns,
                    }
                )
    result.sort(key=lambda item: (item["page"], item["yMin"], item["xMin"], item["source_line"]))
    return result


def extract(pdf: Path) -> dict[str, Any]:
    lines = poppler_lines(pdf)
    outputs: dict[str, list[dict[str, Any]]] = {"en": [], "fr": []}
    for language in outputs:
        outputs[language] = [line for line in lines if line["language"] == language]
    return {
        "source_file": pdf.name,
        "extractor": "pdftotext -bbox-layout",
        "column_rule": "per-page largest whitespace gap near centre; words left are English and right French",
        "page_count": max((line["page"] for line in lines), default=0),
        "language_line_counts": {lang: len(items) for lang, items in outputs.items()},
        "paired_source_line_count": sum(
            1 for line in lines if line["split_source_line"]
        ),
        "languages": outputs,
        "warnings": [
            "OCR is not run. A language with no extracted text remains an explicit source gap.",
            "A source line with words in both language columns is marked as paired; column boundaries are inferred per page and still require visual audit.",
            "Words are grouped by column and lines sorted by page coordinates; legal structure is inferred later.",
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--output", type=Path, help="Output JSON path; defaults to stdout")
    args = ap.parse_args()
    if not args.pdf.is_file():
        ap.error(f"PDF does not exist: {args.pdf}")
    try:
        result = extract(args.pdf)
    except (RuntimeError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    encoded = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
    else:
        sys.stdout.write(encoded)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
