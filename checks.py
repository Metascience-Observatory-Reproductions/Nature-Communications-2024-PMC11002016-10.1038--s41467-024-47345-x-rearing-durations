"""Checks on Fig. 5e (and Supplementary Fig. 4b) of PMC11002016 that need no random-number generator,
except where a draw is subtracted from the published value.

1. The whole parts of "Duration" (published value minus the stream draw).
2. The regression printed on Fig. 5e, recomputed from the published columns.
3. The text's "1.53 +/- 0.07 s (n = 120)" against the column and its whole parts.
4. The Height column (not generated) lies on a pixel grid; the Ca2+ column.
5. Supplementary Fig. 4b: onset/offset latency differences, a second place where the durations appear.

Run:  python checks.py      (numpy and scipy)
"""

import csv
from pathlib import Path

import numpy as np
from scipy.stats import linregress

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "fig5e.csv")))
dur = np.array([float(r["Duration"]) for r in rows])
height = np.array([float(r["Height"]) for r in rows])
ca = np.array([float(r["Ca2+"]) for r in rows])
u = np.random.RandomState(5489).random_sample(3600)[3480:]      # MATLAB: rng('default'); rand(3600,1)
whole = np.round(2 * (dur - u)) / 2
sem = lambda x: x.std(ddof=1) / np.sqrt(len(x))

print("1. Whole part of 'Duration' = published value - stream draw (replay.py recipe)")
vals, cnt = np.unique(whole, return_counts=True)
print("   " + ", ".join(f"{v:g} s: {c} rows" for v, c in zip(vals, cnt)) + f"   (n = {len(dur)})")
print(f"   largest distance of (published - draw) from a multiple of 0.5: {np.abs(dur - u - whole).max():.1e}")
print(f"   the draws themselves: mean {u.mean():.3f}, min {u.min():.3f}, max {u.max():.3f}")

print("\n2. Regression printed on Fig. 5e (panel annotations: 'Y = -0.02912*X + 1.915, R^2 = 0.0006, ns' for rear")
print("   duration; 'Y = -0.005073*X + 2.493, R^2 = 0.0051, ns' for rear height). Ca2+ regressed on:")
for name, x in (("Duration as published ", dur), ("whole part of Duration  ", whole), ("Height                  ", height)):
    r = linregress(x, ca)
    print(f"   {name}: slope {r.slope:+.5f}, intercept {r.intercept:.3f}, R^2 {r.rvalue ** 2:.4f}, p = {r.pvalue:.2f}")
print("   The printed rear-duration line is the one computed from the published (draw-added) Duration.")
print(f"   Duration range {dur.min():.2f}-{dur.max():.2f} s; the panel's x axis runs 0-6 s.")

print("\n3. Text: 'rearing events followed a relatively consistent time course lasting 1.53 +/- 0.07 s (n = 120)'")
print(f"   Duration as published:   mean {dur.mean():.3f}, SEM {sem(dur):.3f}")
print(f"   whole part of Duration:  mean {whole.mean():.3f}, SEM {sem(whole):.3f}")

print("\n4. Other columns of the sheet")
step = 75 / 172
g = (height - 90) / step
print(f"   Height: min {height.min():g}, max {height.max():g}; (Height - 90) / (75/172) is a whole number for "
      f"{int((np.abs(g - np.round(g)) < 1e-6).sum())} of {len(g)} rows (a pixel grid, no draw added)")
print(f"   Ca2+: mean {ca.mean():.3f}, SEM {sem(ca):.3f}; min {ca.min():.3f}, max {ca.max():.3f}; "
      f"{int((ca < 0).sum())} negative values")
ndig = [len(r["Ca2+"].replace(".", "").replace("-", "").lstrip("0")) for r in rows]
print(f"   Ca2+ significant digits stored: {min(ndig[:-1])}-{max(ndig[:-1])} in rows 3-121; "
      f"sheet row 122 is {rows[-1]['Ca2+']} ({ndig[-1]} digits, and the largest value)")

print("\n5. Supplementary Fig. 4b: L_off - L_on per event (sheet rows 3-122)")
r4 = list(csv.DictReader(open(HERE / "suppl_fig4b.csv")))
ok = [r for r in r4 if r["L_off (event)"]]
d = np.array([float(r["L_off (event)"]) - float(r["L_on (event)"]) for r in ok])
vals, cnt = np.unique(np.round(d, 9), return_counts=True)
print(f"   {len(ok)} events with values ({len(r4) - len(ok)} NaN rows): " + ", ".join(f"{v:g}: {c}" for v, c in zip(vals, cnt)))
print(f"   mean {d.mean():.3f}, SEM {sem(d):.3f}. These are whole seconds, with 1.5 once and 0.763 once (sheet row 44),")
print("   the same set of values as the whole parts in check 1, whose counts differ from these by 13 events")
print("   (70 vs 59 ones, 39 vs 37 twos); the sheet has 12 NaN rows and the one 0.763 row.")
