#!/usr/bin/env python3
"""
pdf_figures.py — Pull figures out of PDFs so the study guide can be 圖文並茂
(rich with the actual diagrams), instead of describing pictures in prose.

Two kinds of source PDF behave differently, so there are two extraction modes:

  * Typed/vector PDFs (clean lecture slides, typed exam papers) embed each
    figure as its own raster image -> use `embedded` to pull clean figures.
  * Scanned PDFs (photographed exams, handwritten solutions) are one big image
    per page -> use `render` for whole pages, or `crop` for a sub-region.

Subcommands
-----------
embedded <pdf> --out DIR [--min-area N] [--tag NAME]
    Extract every embedded raster image above --min-area (skips tiny logos/
    bullets). Good first pass on typed papers; review the output and keep the
    real diagrams.

render <pdf> --pages 1,3,5 --out DIR [--scale 2.0] [--tag NAME]
    Render whole pages to PNG. Use for scanned pages, or when you want the
    figure together with its surrounding question text.

crop <pdf> --page N --out FILE --rect x0,y0,x1,y1 [--scale 3.0]
    Render a sub-region of one page. --rect values are FRACTIONS of the page
    (0..1): e.g. 0,0.2,1,0.55 = full width, vertical 20%-55%. Ideal for lifting
    one diagram out of a scanned page. Bump --scale for legibility.

Tips
----
* Filenames are kept ASCII-safe-ish but may contain unicode; that's fine for
  markdown embeds. Use --tag to prefix a course/lecture label.
* After extracting, READ the saved PNGs to confirm what they are before
  embedding — embedded-mode often yields text blocks alongside real diagrams.

Requires PyMuPDF: pip install pymupdf
"""
import argparse
import os
import sys

try:
    import fitz  # PyMuPDF
except ImportError:
    sys.exit("PyMuPDF is required: pip install pymupdf")

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def _expand_pages(spec, n):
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


def cmd_embedded(args):
    os.makedirs(args.out, exist_ok=True)
    doc = fitz.open(args.pdf)
    tag = args.tag or os.path.splitext(os.path.basename(args.pdf))[0]
    tag = tag.replace(" ", "_")
    saved = 0
    for pno in range(len(doc)):
        for i, im in enumerate(doc[pno].get_images(full=True)):
            try:
                d = doc.extract_image(im[0])
            except Exception:
                continue
            w, h = d["width"], d["height"]
            if w * h < args.min_area:
                continue
            fn = os.path.join(args.out, f"{tag}_p{pno+1}_{i}_{w}x{h}.{d['ext']}")
            with open(fn, "wb") as f:
                f.write(d["image"])
            print(fn)
            saved += 1
    print(f"# {saved} images extracted (min-area {args.min_area})")


def cmd_render(args):
    os.makedirs(args.out, exist_ok=True)
    doc = fitz.open(args.pdf)
    tag = args.tag or os.path.splitext(os.path.basename(args.pdf))[0]
    tag = tag.replace(" ", "_")
    mat = fitz.Matrix(args.scale, args.scale)
    for p in _expand_pages(args.pages, len(doc)):
        pix = doc[p - 1].get_pixmap(matrix=mat)
        fn = os.path.join(args.out, f"{tag}_p{p}.png")
        pix.save(fn)
        print(fn)


def cmd_crop(args):
    doc = fitz.open(args.pdf)
    pg = doc[args.page - 1]
    r = pg.rect
    try:
        fx0, fy0, fx1, fy1 = [float(x) for x in args.rect.split(",")]
    except ValueError:
        sys.exit("--rect must be four fractions: x0,y0,x1,y1 (each 0..1)")
    clip = fitz.Rect(r.x0 + r.width * fx0, r.y0 + r.height * fy0,
                     r.x0 + r.width * fx1, r.y0 + r.height * fy1)
    pix = pg.get_pixmap(matrix=fitz.Matrix(args.scale, args.scale), clip=clip)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    pix.save(args.out)
    print(f"{args.out}  ({pix.width}x{pix.height})")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("embedded", help="extract embedded raster images")
    p.add_argument("pdf")
    p.add_argument("--out", required=True)
    p.add_argument("--min-area", type=int, default=60000)
    p.add_argument("--tag")
    p.set_defaults(func=cmd_embedded)

    p = sub.add_parser("render", help="render whole pages to PNG")
    p.add_argument("pdf")
    p.add_argument("--pages", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--scale", type=float, default=2.0)
    p.add_argument("--tag")
    p.set_defaults(func=cmd_render)

    p = sub.add_parser("crop", help="render a sub-region of one page")
    p.add_argument("pdf")
    p.add_argument("--page", type=int, required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--rect", required=True, help="x0,y0,x1,y1 as fractions 0..1")
    p.add_argument("--scale", type=float, default=3.0)
    p.set_defaults(func=cmd_crop)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
