"""Regenerate Table S12 ("Predicted vs observed degradation") of the supplementary workbook with NumPy.

Recipe (NumPy's legacy generator, seed 42, 27 draws from normal(0, 7)):

    np.random.seed(42)
    noise     = np.random.normal(0, 7, 27)       # one draw per table row, in row order
    Predicted = round(Observed + noise, 1)
    Residual  = round(Observed - (Observed + noise), 2) = round(-noise, 2)
    Abs Error = round(|noise|, 2);  Squared Error = round(noise**2, 2)
    Within 10% = "Yes" if |noise| <= 10;  Within 15% = "Yes" if |noise| <= 15

The Observed column is taken as published (it equals Table S3, see checks.py).
Writes compare.csv and exits non-zero unless every cell is reproduced at its printed precision.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table_s12_predictions.csv", encoding="utf-8")))
n = len(rows)

rs = np.random.RandomState(42)          # same stream as np.random.seed(42); np.random.normal(...)
noise = rs.normal(0, 7, n)
observed = np.array([float(r["Observed (%)"]) for r in rows])

GEN = {
    "Residual": (-noise, 2),
    "Predicted (%)": (observed + noise, 1),
    "Abs Error": (np.abs(noise), 2),
    "Squared Error": (noise ** 2, 2),
}
FLAGS = {"Within 10%": 10.0, "Within 15%": 15.0}
COLS = ["Residual", "Predicted (%)", "Abs Error", "Squared Error"]

out = [{"row": i + 1, "Strain": r["Strain"], "Pollutant": r["Pollutant"]} for i, r in enumerate(rows)]
tally = {}
margin = np.inf                         # distance of the closest value from a rounding boundary
for col in COLS + list(FLAGS):
    tally[col] = [0, 0]
    for i, r in enumerate(rows):
        pub_txt = r[col]
        if col in FLAGS:
            gen = "Yes" if abs(noise[i]) <= FLAGS[col] else "No"
            ok = pub_txt == gen
            out[i][col + "_published"], out[i][col + "_generated"], out[i][col + "_diff"] = pub_txt, gen, ""
        else:
            g, dec = GEN[col]
            pub, step = float(pub_txt), 10.0 ** -dec
            ok = abs(pub - g[i]) <= step / 2 + 1e-9
            margin = min(margin, step / 2 - abs(pub - g[i]))
            d = pub - g[i]
            out[i][col + "_published"], out[i][col + "_generated"] = pub_txt, repr(float(g[i]))
            out[i][col + "_diff"] = f"{d:.2e}"
        tally[col][0] += ok
        tally[col][1] += 1

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

ok = total = 0
for col, (k, m) in tally.items():
    print(f"{col}: {k} of {m} cells reproduced")
    ok += k
    total += m
print(f"closest numeric cell to a rounding boundary: {margin:.4f} (in the column's own units)")
print(f"\n{ok} of {total} cells reproduced ({tally['Residual'][0]} of {n} in the flagged Residual column).")
sys.exit(0 if ok == total else 1)
