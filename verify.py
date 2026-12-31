#!/usr/bin/env python3
"""Verify packing-530.csv. Python 3.9+ standard library. No rounding or tolerances.
Run: python3 verify.py
Coordinates are centred at the origin, all lengths in units of the small side.
The csv starts with L, X, T. Box side = L/X. For each x,y,u:
centre = (x/X, y/X); tan(angle/2) = u/T. Touching is allowed.
"""
import csv
import sys
from itertools import combinations
from pathlib import Path
from fractions import Fraction

def check(ok, reason):
    if not ok:
        raise ValueError(reason)

def read(path):
    with path.open(encoding="ascii", newline="") as f:
        data = list(csv.reader(f))
    check(data[0] == ["L","X","T"] and data[2] == ["x","y","u"],"Unexpected header")
    L,X,T = map(int,data[1])
    rows = [tuple(map(int,r)) for r in data[3:]]
    check(min(L,X,T)>0 and len(rows)==530, "Invalid scale or count")
    return L,X,T,rows

def rectangle(x,y,u,X,T):
    # Pythagorean parametrization, no calls to trigonometric functions.
    c, s, d = T*T-u*u, 2*u*T, T*T+u*u
    check(c*c+s*s==d*d and d>0, "Non-unit rotation")
    # Points are counterclockwise. Common denominator 2*X*d per polygon.
    pts=[(2*x*d+X*(a*c-b*s),2*y*d+X*(a*s+b*c))
         for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]
    den=2*X*d
    lines=[]
    for (p,q),(r,t) in zip(pts,pts[1:]+pts[:1]):
        a,b=q-t,r-p
        check(a*a+b*b==den*den,"Edge length differs from 1")
        lines.append((a*den,b*den,-a*p-b*q))
    return pts,den,lines

def outside(A,B):
    # Is all of polygon B on or to the right of some directed edge of A?
    pts,den,_=B
    for a,b,c in A[2]:
        rhs=-c*den
        if all(a*x+b*y<=rhs for x,y in pts):
            return True
    return False

def verify(L,X,T,rows):
    n=len(rows)
    check(n==530,"Wrong count")
    ps=[rectangle(x,y,u,X,T) for x,y,u in rows]
    for i,(pts,den,_) in enumerate(ps):
        check(all(2*X*max(abs(x),abs(y))<=L*den for x,y in pts),
              f"Box violation at square {i+1}")
    pairs=0
    for (i,A),(j,B) in combinations(enumerate(ps),2):
        check(outside(A,B) or outside(B,A),f"Overlap at {i+1} and {j+1}")
        pairs+=1
    check(pairs==140185,"Pair count")
    side=Fraction(L,X)
    check(side<Fraction(2352533881,100000000),"Does not beat 23.52533881")
    check(2*(side-20)**2 < 25,"Does not beat 20+5/sqrt(2)")
    return side,pairs

if __name__=="__main__":
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("packing-530.csv")
    side,pairs=verify(*read(path))
    print(f"PASS | 530 unit squares | 2120 vertices in bounds | {pairs} pairs")
    print("Exact side =",side)
    print("Exact comparison: side < 23.52533881 and side < 20 + 5/sqrt(2).")
