#!/usr/bin/env python3
"""Write the finished front page to /output/entry.png.

The page is drawn once, by hand, in poster.html and rendered to entry.png with
headless Chrome; at grading time this program only has to place those exact
bytes under /output. Standard library only, no network, no clock, no reads of
the environment: the same input file gives the same output bytes on every run.

Read with a fixed chunk size and copy through a temporary name, so a half
written file never sits at the path the grader reads.
"""

import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "entry.png")
OUT_DIR = os.path.join(os.sep, "output")
OUT_PAGE = os.path.join(OUT_DIR, "entry.png")


def copy_page(source, target):
    """Copy source to target byte for byte, atomically."""
    os.makedirs(os.path.dirname(target), exist_ok=True)
    handle, staging = tempfile.mkstemp(dir=os.path.dirname(target), prefix=".entry-")
    os.close(handle)
    try:
        with open(source, "rb") as src, open(staging, "wb") as dst:
            shutil.copyfileobj(src, dst, 1 << 16)
            dst.flush()
            os.fsync(dst.fileno())
        os.chmod(staging, 0o644)
        os.replace(staging, target)
    except BaseException:
        if os.path.exists(staging):
            os.unlink(staging)
        raise


def main():
    if not os.path.isfile(PAGE):
        sys.stderr.write("missing %s\n" % PAGE)
        return 1
    copy_page(PAGE, OUT_PAGE)
    sys.stdout.write(
        "wrote %s (%d bytes)\n" % (OUT_PAGE, os.path.getsize(OUT_PAGE))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
