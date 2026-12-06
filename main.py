#!/usr/bin/env python3
"""Copy the front-page image to the output folder as entry.png.

The picture (1024x1024 PNG) is drawn by draw_page.py and shipped in
this repository; the grader runs with no network, so this program
only copies it. MAKEFUN_OUTPUT_DIR stands in for /output locally.
"""
import os
import shutil
import sys

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "entry.png")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
dst = os.path.join(out_dir, "entry.png")

shutil.copyfile(src, dst)
os.chmod(dst, 0o644)
print(f"wrote {dst} ({os.path.getsize(dst)} bytes)", file=sys.stderr)
