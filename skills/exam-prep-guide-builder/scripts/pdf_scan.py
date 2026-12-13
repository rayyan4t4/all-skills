#!/usr/bin/env python3
"""
pdf_scan.py — Locate the content worth reading inside exam/lecture PDFs *without*
burning tokens rendering every page as an image.

The expensive mistake when building a study guide is to read all 300+ slide/exam
pages as images. Text extraction is ~100x cheaper and tells you exactly which
pages hold questions, worked examples, figures, or answer keys. Read images only
for those pages.

Subcommands
-----------
list   <dir|pdf...>                 page count + size for each PDF
locate <pdf> [--keywords a,b,c]     pages whose text matches question/example cues
text   <pdf> --pages 1,3,5-8        dump full extracted text of those pages
figpages <pdf> [--min-area N]       pages that contain a sizable embedded raster
                                    image (likely a diagram worth extracting)

All output is UTF-8 (works on Windows cp950 consoles too). Requires PyMuPDF:
    pip install pymupdf
"""
import argparse
import glob
import os
import re
import sys

try:
    import fitz  # PyMuPDF
except ImportError:
    sys.exit("PyMuPDF is required: pip install pymupdf")

# Force UTF-8 stdout so CJK output never crashes on Windows cp950 consoles.
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# Cues that a slide/page holds a problem worth capturing. Includes English +
# CJK so the script works for Chinese-language courses too. Extend with
# --keywords for domain-specific terms.
DEFAULT_KEYWORDS = [
    "example", "exercise", "problem", "question", "consider the", "suppose",
    "compute", "calculate", "solution", "answer", "prove", "derive",
    "範例", "練習", "習題", "計算", "求", "解", "證明", "考慮",
]


def _expand_pages(spec, n):
    """'1,3,5-8' -> [1,3,5,6,7,8], clamped to [1,n]."""
    out = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-")
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return [p for p in out if 1 <= p <= n]


def _pdfs(paths):
    """Accept dirs and/or files; return a sorted list of pdf paths."""
    files = []
    for p in paths:
        if os.path.isdir(p):
            files.extend(glob.glob(os.path.join(p, "*.pdf")))
        elif p.lower().endswith(".pdf"):
            files.append(p)
    return sorted(set(files))


def cmd_list(args):
    for pdf in _pdfs(args.paths):
        try:
            doc = fitz.open(pdf)
            kb = os.path.getsize(pdf) // 1024
            print(f"{len(doc):>4} pages  {kb:>6} KB  {os.path.basename(pdf)}")
        except Exception as e:
            print(f"  !! could not open {pdf}: {e}")


def cmd_locate(args):
    keywords = (args.keywords.split(",") if args.keywords else DEFAULT_KEYWORDS)
    keywords = [k.strip().lower() for k in keywords if k.strip()]
    doc = fitz.open(args.pdf)
    print(f"# {os.path.basename(args.pdf)} — {len(doc)} pages; "
          f"pages matching question/example cues:")
    for pno in range(len(doc)):
        t = doc[pno].get_text()
        low = t.lower()
        if any(k in low for k in keywords):
            first = next((l.strip() for l in t.splitlines() if l.strip()), "")
            print(f"  p{pno + 1}: {first[:80]}")


def cmd_text(args):
    doc = fitz.open(args.pdf)
    for p in _expand_pages(args.pages, len(doc)):
        print(f"\n===== {os.path.basename(args.pdf)} p{p} =====")
        print(doc[p - 1].get_text().strip())


def cmd_figpages(args):
    doc = fitz.open(args.pdf)
    print(f"# {os.path.basename(args.pdf)} — pages with embedded image "
          f">= {args.min_area}px area:")
    for pno in range(len(doc)):
        for im in doc[pno].get_images(full=True):
            try:
                d = doc.extract_image(im[0])
                if d["width"] * d["height"] >= args.min_area:
                    print(f"  p{pno + 1}: {d['width']}x{d['height']} .{d['ext']}")
                    break
            except Exception:
                pass


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("list", help="page count for each PDF")
    p.add_argument("paths", nargs="+")
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("locate", help="find question/example pages by text")
    p.add_argument("pdf")
    p.add_argument("--keywords", help="comma-separated; overrides defaults")
    p.set_defaults(func=cmd_locate)

    p = sub.add_parser("text", help="dump full text of pages")
    p.add_argument("pdf")
    p.add_argument("--pages", required=True, help="e.g. 1,3,5-8")
    p.set_defaults(func=cmd_text)

    p = sub.add_parser("figpages", help="pages containing a sizable image")
    p.add_argument("pdf")
    p.add_argument("--min-area", type=int, default=60000)
    p.set_defaults(func=cmd_figpages)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
