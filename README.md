# A rational packing of 530 unit squares

**Keita Yamakawa (山川恵太)** · 31 December 2026

I report a packing of 530 closed unit squares with pairwise disjoint interiors in a square of side

$$s(530) \leq \frac{117597323387}{5000000000} = 23.5194646774.$$

The exhibited side is exact. This gives an upper bound on the minimum. It makes no claim of optimality.

![The 530 squares, drawn from the certificate. Teal marks the 208 squares of the tilted band.](packing-530.svg)

## Comparison

At the time of checking, [The Squares Project](https://squaremath.org/cases/530.html) listed a verified packing by Sergio Fernández Rubio (GeiserX) at 23.52533881512718. The present certificate improves that displayed side by about 0.00587414.

The [Kaggle per-puzzle leaderboard](https://www.kaggle.com/code/inversion/squares-in-squares-per-puzzle-leaderboard) showed a smaller value of 23.516087886262 for 530 in version 114. That leaderboard entry gives a score without coordinates. This certificate does **not** beat that score. The comparison here concerns the cited public packing.

## Verify

Run both commands from this directory with Python 3.9 or newer. Only the standard library is needed.

```sh
python3 verify.py
python3 verify_support.py
```

The input is [packing-530.csv](packing-530.csv). Each script accepts an optional path to a CSV file. The first verifier checks all 2,120 vertices for containment, checks each edge length, and looks for a separating edge using exact half-plane tests. The second compares projected centre distances against the two support widths and checks containment with the support function. Each tests all 140,185 unordered pairs using integer arithmetic. Boundary contact is allowed. Both reject test inputs in which square 2 duplicates square 1 or square 1 lies outside the box.

The two scripts share the certificate, rotation convention, and the separating-axis criterion. They use separate parsing and geometry code and were produced in the same AI-assisted project. Neither constitutes external peer review. The SVG is for illustration only.

## Certificate format

The first two lines give integer scales `L,X,T`. The box is centred at the origin with side `L/X`. After the `x,y,u` header, each row encodes one square centred at $(x/X,y/X)$, with $u/T=\tan(\theta/2)$. Positive angles are counterclockwise from the horizontal. The orthonormal edge directions are $(c,s)$ and $(-s,c)$, where

$$c=\frac{T^2-u^2}{T^2+u^2},\qquad s=\frac{2Tu}{T^2+u^2}.$$

The SHA-256 digest of the CSV as distributed with LF line endings is `eb7d8ce66417daa313c1c92b4ba3180eb11589137003aac4f429c24189785296`.

## Search and credit

The starting question was whether a smaller instance could benefit from the tilted-block idea in [David Ellsworth's 626-square construction](https://kingbird.myphotos.cc/packing/squares_in_squares.html). No previous record coordinates were used to initialize this search. A dynamic program chose the lengths and positions of tilted rows, accounting for shared displaced grid sites in adjacent rows. The selected seed removed 207 squares from a 23-by-23 grid and inserted 208 squares in 23 rows at an initial angle of $\arctan(5/12)$. The row counts were

```text
2 5 8 9 11 11 10 10 11 11 11 10 11 11 11 10 10 11 11 9 8 5 2
```

Successive linear programs adjusted positions and orientations, eventually allowing every square to rotate. The final centres and half-angle tangents were rationalized and checked. This repository provides the resulting witness and the verification code. It does not include the exploratory search software.

Keita Yamakawa directed the research, selected the objective and set the search constraints. OpenAI Codex designed and ran the computational search, generated the coordinates, wrote and ran both verifiers, and prepared the publication materials under his direction. Credit for the earlier constructions remains with their respective authors.

