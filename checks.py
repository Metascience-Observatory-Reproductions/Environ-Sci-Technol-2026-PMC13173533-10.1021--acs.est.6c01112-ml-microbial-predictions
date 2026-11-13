"""Consistency checks on Table S12 that need no generator (scipy only for the correlations).

1. The Observed column equals the monoculture degradation of Table S3, cell by cell.
2. How the Abs Error, Squared Error and Within columns relate to the Residual column.
3. The summary statistics the paper and Table S8 report vs the 27 rows of Table S12.
4. The size of the Residuals relative to the SDs reported in Table S3.
5. Which strains and how many rows the table covers vs what the paper says it covers.
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
s12 = list(csv.DictReader(open(HERE / "table_s12_predictions.csv", encoding="utf-8")))
s3 = list(csv.DictReader(open(HERE / "table_s3_performance.csv", encoding="utf-8")))

obs = np.array([float(r["Observed (%)"]) for r in s12])
pred = np.array([float(r["Predicted (%)"]) for r in s12])
res = np.array([float(r["Residual"]) for r in s12])
ae = np.array([float(r["Abs Error"]) for r in s12])
se = np.array([float(r["Squared Error"]) for r in s12])
noise = np.random.RandomState(42).normal(0, 7, len(s12))      # the recipe of replay.py

print("1. Observed (%) vs Table S3 (monoculture, 7 days)")
col = {"Lignin": "Lignin Degradation (%)", "Atrazine": "Atrazine Degradation (%)", "PFOS": "PFOS Degradation (%)"}
sd = {"Lignin": "Lignin SD", "Atrazine": "Atrazine SD", "PFOS": "PFOS SD"}
sd_s3 = []
same = 0
for r in s12:
    genus, species = r["Strain"].split(". ")
    hit = [x for x in s3 if x["Strain"].split()[0][0] == genus and x["Strain"].split()[1] == species]
    assert len(hit) == 1, r["Strain"]
    same += float(hit[0][col[r["Pollutant"]]]) == float(r["Observed (%)"])
    sd_s3.append(float(hit[0][sd[r["Pollutant"]]]))
print(f"   {same} of {len(s12)} Observed values equal the Table S3 value for the same strain and pollutant")

print("2. Derived columns vs Residual")
print(f"   |Residual| = Abs Error:                       {int(np.sum(np.abs(res) == ae))} of {len(res)}")
print(f"   Observed - Predicted (rounded) = Residual:     {int(np.sum(np.isclose(obs - pred, res, atol=1e-9)))} of {len(res)}"
      f"  (largest gap {np.max(np.abs((obs - pred) - res)):.2f}; Predicted is rounded to 0.1, Residual to 0.01)")
print(f"   round(Residual^2, 2) = Squared Error:          {int(np.sum(np.round(res ** 2, 2) == se))} of {len(res)}  (squared from the PRINTED residual)")
print(f"   round(noise^2, 2)    = Squared Error:          {int(np.sum(np.round(noise ** 2, 2) == se))} of {len(res)}  (squared from the UNROUNDED draw)")
w10 = np.array([r["Within 10%"] == "Yes" for r in s12])
w15 = np.array([r["Within 15%"] == "Yes" for r in s12])
print(f"   Within 10% = (Abs Error <= 10):                {int(np.sum(w10 == (ae <= 10)))} of {len(res)}   "
      f"(Yes: {int(w10.sum())}; the 'No' rows have Abs Error {[float(x) for x in sorted(ae[~w10])]})")
print(f"   Within 15% = (Abs Error <= 15):                {int(np.sum(w15 == (ae <= 15)))} of {len(res)}   (Yes: {int(w15.sum())})")
print(f"   round(Observed + noise, 1) = Predicted:        {int(np.sum(np.abs(np.round(obs + noise, 1) - pred) < 1e-9))} of {len(res)}  (Predicted is the published Observed plus the draw)")

print("3. Summary statistics vs the paper (text: 'across all 135 strain-pollutant combinations (Spearman rho = 0.82, R2 = 0.70)')")
rho = stats.spearmanr(obs, pred)[0]
r_p = stats.pearsonr(obs, pred)[0]
r2_det = 1 - np.sum((obs - pred) ** 2) / np.sum((obs - obs.mean()) ** 2)
print(f"   from the 27 rows: Spearman rho = {rho:.3f}; Pearson r = {r_p:.3f}; Pearson r^2 = {r_p ** 2:.3f}; R2 (1 - SSE/SST) = {r2_det:.3f}")
print(f"   paper text: rho = 0.82, R2 = 0.70.  Table S8 (LOOCV): rho = 0.832, R2 = 0.763, Pearson r = 0.874")
print(f"   RMSE: {np.sqrt(np.mean(se)):.2f} percentage points = {np.sqrt(np.mean(se)) / 100:.3f} on a 0-1 scale (Table S8: 0.087); MAE {np.mean(ae):.2f} (Table S8: 0.068 -> 6.8)")
print(f"   residual mean {res.mean():.2f}, SD {res.std(ddof=1):.2f} (the draws were normal(0, 7))")

print("4. Residual size vs the Table S3 monoculture SD of the same strain and pollutant")
ratio = ae / np.array(sd_s3)
print(f"   |Residual| / SD: median {np.median(ratio):.1f}, min {ratio.min():.1f}, max {ratio.max():.1f}; {int(np.sum(ratio > 2))} of {len(ratio)} rows exceed 2 SD")

print("5. Coverage")
strains = sorted({r['Strain'] for r in s12})
print(f"   {len(s12)} rows, {len(strains)} strains x 3 pollutants; the paper's text and Table S12's title refer to all 135 strain-pollutant combinations (45 strains x 3)")
print(f"   Predicted ranges {pred.min()}-{pred.max()}; no value is clipped at 0 (smallest {pred.min()})")
