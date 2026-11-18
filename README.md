# Reproducing data in "Machine Learning-Guided Synthetic Microbial Communities Enable Functional and Sustainable Degradation of Persistent Environmental Pollutants" with a random number generator

**Summary**

- The **Residual** column of supplementary Table S12 ("Predicted vs observed degradation") is
  reproduced exactly: **27 of 27 values**, by 27 draws from NumPy's legacy generator,
  `np.random.seed(42)` then `np.random.normal(0, 7, 27)`, with the sign reversed.
- The other four numeric columns and the two Yes/No columns of that table follow from the same
  27 draws added to the published **Observed** values: **162 of 162 cells** in total.
- The Observed column equals the monoculture degradation measured in Table S3 (27 of 27), so
  the table's "Predicted" values are the observed values plus a normal(0, 7) draw.
- The paper presents Table S12 as model predictions compared with observations, and cites a
  "strong correlation" between them. It does not say the Predicted values or Residuals were
  generated at random.
- The statistics the paper reports for this comparison are not the ones the 27 rows give
  (Supporting observation 3).

## Paper

De la Vega-Camarillo E., Arreola-Vargas J., Antony-Babu S., Mathur S. K., Santos J. A., Shim W. B.
"Machine Learning-Guided Synthetic Microbial Communities Enable Functional and Sustainable
Degradation of Persistent Environmental Pollutants." *Environmental Science & Technology* 2026;
60(18): 13500-13519.
[doi:10.1021/acs.est.6c01112](https://doi.org/10.1021/acs.est.6c01112) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13173533).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

The values are in **Table S12** of the supplementary workbook `es6c01112_si_002.xlsx`, titled
"Table S12. Predicted vs observed degradation (all strain-pollutant combinations)". It lists 9
strains x 3 pollutants (lignin, atrazine, PFOS) with the columns Observed (%), Predicted (%),
Residual, Abs Error, Squared Error, Within 10% and Within 15%. `table_s12_predictions.csv` is the
sheet transcribed with the same column names; `table_s3_performance.csv` is Table S3.

What the paper says about it:

- Supporting Information statement: "(Figure S4) model predictions at the individual strain level across all
  135 strain-pollutant combinations", and "(Tables S7–S14) comprehensive machine learning
  methodology documentation, including model architecture, hyperparameters, cross-validation
  metrics, feature importance rankings, Node2Vec embeddings, attention weight statistics, and
  comparative model benchmarking".
- Results and Discussion: "Strain-level validation confirmed a strong correlation between
  predicted and observed degradation across all 135 strain-pollutant combinations", citing
  Supplementary Figure S4 with a Spearman rho of 0.82 and an R^2 of 0.70.
- Materials and Methods: "leave-one-out cross-validation across all 135 samples provides
  conservative performance estimates".
- Data availability: "The repository includes preprocessed genomic features, trained model
  weights, Jupyter notebooks, comprehensive documentation, and sample data sets."

The paper never says that Table S12 holds simulated, random or illustrative values. (Sections
searched for simulat, random, synthetic, seed, hypothetical, illustrat and example. "Synthetic"
refers to the microbial communities, and "simulated" to the dynamic activation models.)

## Finding

The Residual column is the first 27 draws of NumPy's legacy normal generator with seed 42, scale 7,
negated. In Python:

```python
import numpy as np
np.random.seed(42)
noise = np.random.normal(0, 7, 27)          # one draw per table row, in row order
predicted = np.round(observed + noise, 1)   # "Predicted (%)", observed = published Observed (%)
residual = observed - predicted_unrounded   # = -noise, printed to 2 decimals
```

- **Residual: 27 of 27** values equal `-noise` rounded to 2 decimals. The draws are consecutive
  from the start of the stream, in table order (strain by strain, lignin, atrazine, PFOS).
- **Predicted (%): 27 of 27** equal `round(Observed + noise, 1)`, using the published Observed values.
- **Abs Error and Squared Error: 27 of 27 each**, from `|noise|` and `noise**2`. The Squared
  Error is computed from the unrounded draw: squaring the printed Residual reproduces only 9 of 27.
- **Within 10% and Within 15%: 27 of 27 each**, as `|noise| <= 10` and `|noise| <= 15`
  (22 and 27 "Yes").
- The paper's text does not say how Residual, Predicted or Within 10% are defined. The
  definitions here are the ones that fit all 27 rows.

Run `python replay.py` (NumPy only). It writes `compare.csv` and exits non-zero on any mismatch:

    Residual: 27 of 27 cells reproduced
    Predicted (%): 27 of 27 cells reproduced
    Abs Error: 27 of 27 cells reproduced
    Squared Error: 27 of 27 cells reproduced
    Within 10%: 27 of 27 cells reproduced
    Within 15%: 27 of 27 cells reproduced

    162 of 162 cells reproduced (27 of 27 in the flagged Residual column).

The screen rated the Residual match at 218.5 bits of evidence over chance (tier 1, ordered).

## Published vs generated values

Built from `compare.csv`. Generated values are shown rounded as printed. Observed (%), Within
10% and Within 15% are in `compare.csv`.

<table>
<tr><th rowspan="2">Strain</th><th rowspan="2">Pollutant</th>
<th colspan="2">Residual</th>
<th colspan="2">Predicted (%)</th>
<th colspan="2">Abs Error</th>
<th colspan="2">Squared Error</th>
</tr><tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>P. polymyxa</td><td>Lignin</td>
<td>-3.48</td><td>-3.48</td>
<td>66.2</td><td>66.2</td>
<td>3.48</td><td>3.48</td>
<td>12.09</td><td>12.09</td>
</tr>
<tr><td>P. polymyxa</td><td>Atrazine</td>
<td>0.97</td><td>0.97</td>
<td>42.1</td><td>42.1</td>
<td>0.97</td><td>0.97</td>
<td>0.94</td><td>0.94</td>
</tr>
<tr><td>P. polymyxa</td><td>PFOS</td>
<td>-4.53</td><td>-4.53</td>
<td>22.7</td><td>22.7</td>
<td>4.53</td><td>4.53</td>
<td>20.56</td><td>20.56</td>
</tr>
<tr><td>P. pergaminensis</td><td>Lignin</td>
<td>-10.66</td><td>-10.66</td>
<td>64.1</td><td>64.1</td>
<td>10.66</td><td>10.66</td>
<td>113.66</td><td>113.66</td>
</tr>
<tr><td>P. pergaminensis</td><td>Atrazine</td>
<td>1.64</td><td>1.64</td>
<td>60.6</td><td>60.6</td>
<td>1.64</td><td>1.64</td>
<td>2.69</td><td>2.69</td>
</tr>
<tr><td>P. pergaminensis</td><td>PFOS</td>
<td>1.64</td><td>1.64</td>
<td>40.2</td><td>40.2</td>
<td>1.64</td><td>1.64</td>
<td>2.69</td><td>2.69</td>
</tr>
<tr><td>B. licheniformis</td><td>Lignin</td>
<td>-11.05</td><td>-11.05</td>
<td>49.7</td><td>49.7</td>
<td>11.05</td><td>11.05</td>
<td>122.2</td><td>122.20</td>
</tr>
<tr><td>B. licheniformis</td><td>Atrazine</td>
<td>-5.37</td><td>-5.37</td>
<td>47.5</td><td>47.5</td>
<td>5.37</td><td>5.37</td>
<td>28.86</td><td>28.86</td>
</tr>
<tr><td>B. licheniformis</td><td>PFOS</td>
<td>3.29</td><td>3.29</td>
<td>9.1</td><td>9.1</td>
<td>3.29</td><td>3.29</td>
<td>10.8</td><td>10.80</td>
</tr>
<tr><td>B. cabrialesii</td><td>Lignin</td>
<td>-3.8</td><td>-3.80</td>
<td>39</td><td>39.0</td>
<td>3.8</td><td>3.80</td>
<td>14.42</td><td>14.42</td>
</tr>
<tr><td>B. cabrialesii</td><td>Atrazine</td>
<td>3.24</td><td>3.24</td>
<td>15.3</td><td>15.3</td>
<td>3.24</td><td>3.24</td>
<td>10.52</td><td>10.52</td>
</tr>
<tr><td>B. cabrialesii</td><td>PFOS</td>
<td>3.26</td><td>3.26</td>
<td>37</td><td>37.0</td>
<td>3.26</td><td>3.26</td>
<td>10.63</td><td>10.63</td>
</tr>
<tr><td>B. pseudomycoides</td><td>Lignin</td>
<td>-1.69</td><td>-1.69</td>
<td>43</td><td>43.0</td>
<td>1.69</td><td>1.69</td>
<td>2.87</td><td>2.87</td>
</tr>
<tr><td>B. pseudomycoides</td><td>Atrazine</td>
<td>13.39</td><td>13.39</td>
<td>10.9</td><td>10.9</td>
<td>13.39</td><td>13.39</td>
<td>179.37</td><td>179.37</td>
</tr>
<tr><td>B. pseudomycoides</td><td>PFOS</td>
<td>12.07</td><td>12.07</td>
<td>3.5</td><td>3.5</td>
<td>12.07</td><td>12.07</td>
<td>145.79</td><td>145.79</td>
</tr>
<tr><td>P. fulva</td><td>Lignin</td>
<td>3.94</td><td>3.94</td>
<td>40.3</td><td>40.3</td>
<td>3.94</td><td>3.94</td>
<td>15.49</td><td>15.49</td>
</tr>
<tr><td>P. fulva</td><td>Atrazine</td>
<td>7.09</td><td>7.09</td>
<td>14.4</td><td>14.4</td>
<td>7.09</td><td>7.09</td>
<td>50.27</td><td>50.27</td>
</tr>
<tr><td>P. fulva</td><td>PFOS</td>
<td>-2.2</td><td>-2.20</td>
<td>17</td><td>17.0</td>
<td>2.2</td><td>2.20</td>
<td>4.84</td><td>4.84</td>
</tr>
<tr><td>A. hermannii</td><td>Lignin</td>
<td>6.36</td><td>6.36</td>
<td>22.3</td><td>22.3</td>
<td>6.36</td><td>6.36</td>
<td>40.4</td><td>40.40</td>
</tr>
<tr><td>A. hermannii</td><td>Atrazine</td>
<td>9.89</td><td>9.89</td>
<td>5.7</td><td>5.7</td>
<td>9.89</td><td>9.89</td>
<td>97.74</td><td>97.74</td>
</tr>
<tr><td>A. hermannii</td><td>PFOS</td>
<td>-10.26</td><td>-10.26</td>
<td>42.7</td><td>42.7</td>
<td>10.26</td><td>10.26</td>
<td>105.26</td><td>105.26</td>
</tr>
<tr><td>P. dispersa</td><td>Lignin</td>
<td>1.58</td><td>1.58</td>
<td>35.2</td><td>35.2</td>
<td>1.58</td><td>1.58</td>
<td>2.5</td><td>2.50</td>
</tr>
<tr><td>P. dispersa</td><td>Atrazine</td>
<td>-0.47</td><td>-0.47</td>
<td>20.2</td><td>20.2</td>
<td>0.47</td><td>0.47</td>
<td>0.22</td><td>0.22</td>
</tr>
<tr><td>P. dispersa</td><td>PFOS</td>
<td>9.97</td><td>9.97</td>
<td>1.2</td><td>1.2</td>
<td>9.97</td><td>9.97</td>
<td>99.47</td><td>99.47</td>
</tr>
<tr><td>M. luteus</td><td>Lignin</td>
<td>3.81</td><td>3.81</td>
<td>28.3</td><td>28.3</td>
<td>3.81</td><td>3.81</td>
<td>14.52</td><td>14.52</td>
</tr>
<tr><td>M. luteus</td><td>Atrazine</td>
<td>-0.78</td><td>-0.78</td>
<td>13.6</td><td>13.6</td>
<td>0.78</td><td>0.78</td>
<td>0.6</td><td>0.60</td>
</tr>
<tr><td>M. luteus</td><td>PFOS</td>
<td>8.06</td><td>8.06</td>
<td>0.3</td><td>0.3</td>
<td>8.06</td><td>8.06</td>
<td>64.91</td><td>64.91</td>
</tr>
</table>

## Supporting observations (`python checks.py`)

1. **Observed is the measured data.** All 27 Observed values equal the monoculture degradation
   of the same strain and pollutant in Table S3 ("Individual strain degradation performance in
   monoculture (7 days)"). Only the Predicted side of Table S12 carries the draw.
2. **The derived columns need the unrounded draw.** Abs Error equals |Residual| in 27 of 27 rows.
   Squared Error equals the rounded square of the unrounded draw in 27 of 27 rows, but of the
   printed Residual in only 9 of 27. Observed minus the printed Predicted equals the printed
   Residual in only 2 of 27 rows (largest gap 0.05), consistent with Predicted being rounded to
   0.1 separately from the Residual. Within 10% flags exactly the 5 rows with |Residual| above 10
   (10.26, 10.66, 11.05, 12.07, 13.39).
3. **The reported statistics do not match the table.** The 27 rows give Spearman rho = 0.919,
   Pearson r^2 = 0.910 and R^2 (1 - SSE/SST) = 0.811, against the text's 0.82 and 0.70 and
   Table S8's cross-validation values (rho 0.832, R^2 0.763). The RMSE of the 27 rows is 6.59
   percentage points (0.066 on a 0-1 scale) against Table S8's 0.087.
4. **Residual size.** Residuals are a median of 1.5 times the Table S3 monoculture SD of the same
   strain and pollutant (maximum 7.1; 12 of 27 rows above 2 SD).
5. **Coverage.** The table has 27 rows (9 strains), while its title and the text refer to "all"
   135 strain-pollutant combinations (45 strains x 3). The 9 strains are those of Table S3.
6. **No clipping.** The smallest Predicted value is 0.3, so no draw was cut off at zero, and the
   generated value closest to a rounding boundary lies 0.0005 inside it, so no cell is borderline.

## Not explained

- How the Predicted column in Table S12 was produced. The recipe above reproduces it from the
  Observed values and a seeded draw, which does not show how the numbers entered the table. A
  possible neutral explanation is a placeholder or example table written for the workbook
  while the real model output was kept elsewhere.
- Why Table S12 has 27 rows and 9 strains when the text describes 135 combinations from 45 strains.
- Why the reported Spearman and R^2 values differ from those of the 27 rows.
- Whether any other table of the workbook comes from the same stream. The screen tested 91
  sequences from the workbook and flagged only this column (the screen's run record,
  `screen/findings.v2.json`).

## Open checks

- Supplementary Figure S4 (the PDF supporting information) was not available here. Whether it
  plots these 27 values or 135 different ones is not known.
- An earlier version exists as a bioRxiv preprint with the same title
  (doi:10.1101/2025.09.19.677392). The download was refused (HTTP 429), so its version of
  this table was not compared.
- The authors' GitHub repository (GENIA_Framework_Biodegradation) was not inspected, and it
  may contain the real predictions.

## Technical notes

- The screen's generator is `numpy_legacy:normal:even`, seed 42, stream positions 0-26. The
  affine fit was `value = 0.0007 - 6.9993 * z` over those 27 draws, with replay parameters
  `0 + (-7) * z`, so that the residual is the negated `normal(0, 7)` draw.
- `np.random.normal(0, 7, 27)` after `np.random.seed(42)` is `7 * RandomState(42).standard_normal(27)`:
  NumPy's legacy polar (Marsaglia) method on the Mersenne Twister, two normals per accepted pair.
  `replay.py` uses `RandomState(42).normal(0, 7, 27)` and no other library.
- The text states that the analysis used Python 3.11 with NumPy 1.25, consistent with a NumPy recipe.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | es6c01112_si_002.xlsx [Table S12 - Predictions], column 'Residual' | `np.random.seed(42)`, then `0 + -7 * np.random.standard_normal(27)` | — | 0–26 | 27 of 27 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table_s12_predictions.csv` | Table S12 of the supplementary workbook, transcribed |
| `table_s3_performance.csv` | Table S3 (monoculture degradation), transcribed |
| `replay.py` | regenerates Table S12 from seed 42 with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated and difference for each value |
| `checks.py` | consistency checks that need no generator |
| `screen/` | the screen's findings and run metadata |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgments). "This study was supported by the National Institute of Standards and Technology (NIST) project entitled “Bioenvironmental Security and Training Program” (Award number 60NANB24D118)."
