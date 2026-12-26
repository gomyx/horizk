#!/usr/bin/env python3
"""horizk: distance to the sea horizon from eye height."""
import sys
from math import sqrt


def calc(eye_m, refraction):
    """horizk takes eye_m, refraction."""
    return round(sqrt(2*6371000*eye_m*refraction)/1000, 1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: horizk.py eye_m refraction")
    horizk_in = [float(x) for x in sys.argv[1:]]
    print(calc(*horizk_in), "km to the horizon")
