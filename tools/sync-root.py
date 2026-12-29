#!/usr/bin/env python3
"""Copy ja/index.html to the site root, adjusting relative paths.

The root shows the Japanese home page (canonical: /ja/). Run after editing
ja/index.html; `--check` only reports whether the two are in sync.
"""
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent.parent
page = (root / "ja/index.html").read_text(encoding="utf-8")
# Page-relative links first ("support/"), then "../" links.
page = re.sub(r'(href|src)="(?=(?:support|privacy|guide)/)', r'\1="ja/', page)
page = re.sub(r'(href|src)="\.\./', r'\1="', page)
target = root / "index.html"
if "--check" in sys.argv:
    sys.exit(0 if target.read_text(encoding="utf-8") == page else "index.html is out of date")
target.write_text(page, encoding="utf-8")
