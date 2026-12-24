#!/usr/bin/env python3
"""screen: pixels per inch of a display."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: width_px, height_px, diagonal_in."""
    return round((a*a+b*b)**0.5/c,1)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: screen.py width_px height_px diagonal_in")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "ppi")
