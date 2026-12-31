#!/usr/bin/env python3
"""Exact support-function check for the 530-square certificate. Python 3.9+."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys


def verify(path):
    lines = path.read_text(encoding="ascii").splitlines()
    if len(lines) != 533 or lines[0] != "L,X,T" or lines[2] != "x,y,u":
        raise ValueError("Expected the two CSV headers, scale row and 530 squares")
    L, X, T = map(int, lines[1].split(","))
    if min(L, X, T) <= 0 or Fraction(L, X) != Fraction(117597323387, 5000000000):
        raise ValueError("Unexpected box side or scale")
    data = []
    for i, line in enumerate(lines[3:], 1):
        x, y, u = map(int, line.split(","))
        c, s, d = T*T-u*u, 2*T*u, T*T+u*u
        if c*c+s*s != d*d:
            raise ValueError(f"Square {i} has an invalid rotation")
        # Half-width and half-height both equal (|c|+|s|)/(2d).
        if 2*max(abs(x), abs(y))*d + X*(abs(c)+abs(s)) > L*d:
            raise ValueError(f"Square {i} is outside the box")
        data.append((i, x, y, c, s, d))

    count = 0
    for A, B in combinations(data, 2):
        i, x, y, c, s, d = A
        j, a, b, f, g, h = B
        dx, dy = x-a, y-b
        # Largest centre distance projected onto either square's two axes.
        # Clear the common denominator X*d*h before comparing distances.
        sep_a = h*max(abs(c*dx+s*dy), abs(c*dy-s*dx))
        sep_b = d*max(abs(f*dx+g*dy), abs(f*dy-g*dx))
        diam = X*(d*h + abs(c*f+s*g) + abs(c*g-s*f))
        if 2*max(sep_a, sep_b) < diam:
            raise ValueError(f"Overlap between squares {i} and {j}")
        count += 1
    if count != 140185:
        raise ValueError("Wrong pair count")
    print(f"PASS | {len(data)} squares inside | {count} pairs | side {Fraction(L, X)}")


if __name__ == "__main__":
    verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("packing-530.csv"))

