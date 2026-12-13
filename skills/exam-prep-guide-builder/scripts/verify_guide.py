#!/usr/bin/env python3
"""
verify_guide.py — Catch the two failure modes that quietly ruin a study guide:
broken figure embeds, and questions that silently got dropped.

A guide with `![](images/foo.png)` pointing at a file that doesn't exist renders
as a broken image — embarrassing and easy to miss. And when you reorganize 60
exam questions by topic, it's easy to lose one. This script makes both checkable.

Subcommands
-----------
images <md...> [--base DIR]
    Verify every  ![alt](path)  image embed resolves to a real file. Paths are
    resolved relative to --base (default: the markdown file's own directory).

coverage <md...> --expect ID1,ID2,...
    Verify each expected token (e.g. exam question IDs like 2022Q4) appears
    somewhere in the guide text. Prints anything missing. Build the --expect
    list from your source exams so nothing is dropped.

links <md...> [--base DIR]
    Verify intra-guide markdown links to other local files (e.g. cross-links to
    a lecture-notes .md) point at files that exist.

Exit code is non-zero if any check fails, so it can gate a "done" decision.
"""
import argparse
import os
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

IMG_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
LINK_RE = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)]+)\)")


def _read(md):
    with open(md, encoding="utf-8") as f:
        return f.read()


def _is_local(path):
    return not re.match(r"^[a-zA-Z]+://", path) and not path.startswith("#")


def cmd_images(args):
    bad = 0
    total = 0
    for md in args.md:
        base = args.base or os.path.dirname(os.path.abspath(md))
        for ref in IMG_RE.findall(_read(md)):
            ref_clean = ref.split(" ")[0].strip()
            if not _is_local(ref_clean):
                continue
            total += 1
            target = ref_clean if os.path.isabs(ref_clean) else os.path.join(base, ref_clean)
            if not os.path.isfile(target):
                print(f"  MISSING  {md}: {ref_clean}")
                bad += 1
    print(f"# images: {total} embeds checked, {bad} missing")
    return bad


def cmd_coverage(args):
    expect = [e.strip() for e in args.expect.split(",") if e.strip()]
    text = "\n".join(_read(md) for md in args.md)
    # normalize whitespace so "2022 Q4" matches "2022Q4"
    norm = re.sub(r"\s+", "", text)
    missing = [e for e in expect if re.sub(r"\s+", "", e) not in norm]
    for m in missing:
        print(f"  MISSING  expected token not found: {m}")
    print(f"# coverage: {len(expect)} expected, {len(missing)} missing")
    return len(missing)


def cmd_links(args):
    bad = 0
    total = 0
    for md in args.md:
        base = args.base or os.path.dirname(os.path.abspath(md))
        for ref in LINK_RE.findall(_read(md)):
            ref_clean = ref.split(" ")[0].split("#")[0].strip()
            if not ref_clean or not _is_local(ref_clean):
                continue
            if not ref_clean.lower().endswith((".md", ".pdf", ".html", ".txt", ".csv")):
                continue
            total += 1
            target = ref_clean if os.path.isabs(ref_clean) else os.path.join(base, ref_clean)
            if not os.path.isfile(target):
                print(f"  MISSING  {md}: {ref_clean}")
                bad += 1
    print(f"# links: {total} local file links checked, {bad} missing")
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("images", help="check image embeds resolve")
    p.add_argument("md", nargs="+")
    p.add_argument("--base")
    p.set_defaults(func=cmd_images)

    p = sub.add_parser("coverage", help="check expected tokens all present")
    p.add_argument("md", nargs="+")
    p.add_argument("--expect", required=True)
    p.set_defaults(func=cmd_coverage)

    p = sub.add_parser("links", help="check local file links resolve")
    p.add_argument("md", nargs="+")
    p.add_argument("--base")
    p.set_defaults(func=cmd_links)

    args = ap.parse_args()
    failures = args.func(args)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
