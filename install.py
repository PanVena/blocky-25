"""Copies blocky_25.flf into the installed pyfiglet fonts directory.

Usage:
    python install.py            # install
    python install.py --uninstall # remove from pyfiglet
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys


FONT_FILENAME = "blocky_25.flf"
FONT_NAME = "blocky_25"


def _pyfiglet_fonts_dir() -> str:
    try:
        import pyfiglet  # noqa: F401
    except ImportError:
        sys.exit("pyfiglet is not installed. First run: pip install pyfiglet")

    try:
        from importlib.resources import files
        return str(files("pyfiglet.fonts"))
    except Exception:
        import pyfiglet
        return os.path.join(os.path.dirname(pyfiglet.__file__), "fonts")


def install() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), FONT_FILENAME)
    if not os.path.isfile(src):
        sys.exit(f"Font not found: {src}")
    dst_dir = _pyfiglet_fonts_dir()
    dst = os.path.join(dst_dir, FONT_FILENAME)
    shutil.copy2(src, dst)
    print(f"Installed: {dst}")
    print(f'Test: pyfiglet -f {FONT_NAME} "Test"')


def uninstall() -> None:
    dst = os.path.join(_pyfiglet_fonts_dir(), FONT_FILENAME)
    if os.path.isfile(dst):
        os.remove(dst)
        print(f"Removed: {dst}")
    else:
        print(f"File not found: {dst}")


def main() -> None:
    p = argparse.ArgumentParser(description=f"Install/uninstall {FONT_NAME} font for pyfiglet.")
    p.add_argument("--uninstall", action="store_true", help="Remove the font from pyfiglet.")
    args = p.parse_args()
    (uninstall if args.uninstall else install)()


if __name__ == "__main__":
    main()
