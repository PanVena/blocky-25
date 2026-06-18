"""Demo for the blocky_25 font.

Usage:
    python demo.py             # standard word
    python demo.py "Hello!"    # custom text
"""

from __future__ import annotations

import os
import sys

import pyfiglet


FONT_FILENAME = "blocky_25.flf"
FONT_NAME = "blocky_25"


def main() -> None:
    text = sys.argv[1] if len(sys.argv) > 1 else "Blocky 2.5 Font!"
    here = os.path.dirname(os.path.abspath(__file__))
    flf_path = os.path.join(here, FONT_FILENAME)

    if not os.path.isfile(flf_path):
        sys.exit(f"Font file not found: {flf_path}")

    # Install temporarily to pyfiglet
    pyfiglet.FigletFont.installFonts(flf_path)
    
    fig = pyfiglet.Figlet(font=FONT_NAME, width=200)
    print(fig.renderText(text))


if __name__ == "__main__":
    main()
