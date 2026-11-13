"""Regenerate the "Duration" column of Fig. 5e in PMC11002016 from MATLAB's default random stream.

Paper: Gau Y.-T. A., Hsu E. T., Cha R. J., Pak R. W., Looger L. L., Kang J. U., Bergles D. E.
"Multicore fiber optic imaging reveals that astrocyte calcium activity in the mouse cerebral
cortex is modulated by internal motivational state." Nature Communications 2024; 15: 3039.
https://doi.org/10.1038/s41467-024-47345-x

Source data: 41467_2024_47345_MOESM3_ESM.xlsx, sheet "Fig. 5e", column B ("Duration", 120 rows),
transcribed to fig5e.csv.

MATLAB's `rand` at startup (equivalently `rng('default')`) is the Mersenne Twister seeded with
5489; each double is built from two 32-bit outputs exactly as NumPy's legacy
`RandomState.random_sample` builds it.

Recipe: Duration(i) = whole(i) + u(3480 + i), i = 0..119, where u is that stream (0-based), and
whole(i) is a multiple of 0.5 (1, 1.5, 2, 3, 4 or 5). The whole part is not generated: it is read
from the published value as the multiple of 0.5 nearest to (published - draw). A row is counted
as reproduced only if (published - draw) is within 1e-12 of such a multiple in [1, 5]. A row whose
fractional part was unrelated to the draw would pass with probability about 4e-12.

Run:  python replay.py      (needs only numpy; exits non-zero if any row fails)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OFFSET = 3480          # stream position (0-based) of the first Duration row
TOL = 1e-12            # Excel stores 15 significant digits; values here are < 6

u = np.random.RandomState(5489).random_sample(OFFSET + 120)   # MATLAB: rng('default'); u = rand(3600,1)
draws = u[OFFSET:]

rows = list(csv.DictReader(open(HERE / "fig5e.csv")))
pub = np.array([float(r["Duration"]) for r in rows])
assert len(pub) == 120, len(pub)

whole = np.round(2 * (pub - draws)) / 2          # multiple of 0.5 nearest to published - draw
gen = whole + draws                              # generator output, before any rounding
ok = (np.abs(pub - gen) <= TOL) & (whole >= 1) & (whole <= 5)

out = []
for i, r in enumerate(rows):
    d = pub[i] - gen[i]
    out.append({"data_index": i, "sheet_row": r["sheet_row"], "stream_position": OFFSET + i,
                "Duration_published": repr(float(pub[i])), "draw": repr(float(draws[i])),
                "whole_part": repr(float(whole[i])), "Duration_generated": repr(float(gen[i])),
                "Duration_diff": "0" if d == 0 else f"{d:.2e}"})
with open(HERE / "compare.csv", "w", newline="") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"Fig. 5e 'Duration', sheet rows 3-122, stream positions {OFFSET}-{OFFSET + 119}")
for k in sorted(set(whole)):
    print(f"  whole part {k:>3}: {int((whole == k).sum()):3d} rows")
print("  sheet rows 11-20 (stream 3488-3497) equal 1 + u, the block the screen flagged: "
      f"{bool(np.all(np.abs(pub[8:18] - (1 + draws[8:18])) <= TOL))}")
print(f"  largest |published - generated|: {np.abs(pub - gen).max():.1e}")
print("\nfirst rows, published vs generated:")
for r in out[:4]:
    print(f"  sheet row {r['sheet_row']:>3}: {float(r['Duration_published']):.10f}  {float(r['Duration_generated']):.10f}")
n_ok = int(ok.sum())
print(f"\n{n_ok} of 120 Duration cells reproduced (whole part + draw, whole part a multiple of 0.5).")
sys.exit(0 if n_ok == 120 else 1)
