# Reproducing data in "Multicore fiber optic imaging reveals that astrocyte calcium activity in the mouse cerebral cortex is modulated by internal motivational state" with a random number generator

**Summary**

- All 120 "Duration" values in the Source Data sheet for Fig. 5e (rearing-event durations, sheet rows 3-122) equal a whole number of seconds (1, 1.5, 2, 3, 4 or 5) plus a draw from MATLAB's default random stream: `Duration(i) = whole(i) + rand`, using draws 3481-3600 of a fresh `rand` stream (seed 5489).
- The draws are uniform on [0, 1), so each duration is the original whole-second value shifted by a random fraction of a second. The screen flagged only the 10 rows (sheet rows 11-20) whose whole part is 1.
- The paper presents these values as measured rearing durations ("duration of the rearing event") and states no simulation or random jitter.
- The regression printed on Fig. 5e (Y = -0.02912·X + 1.915, R² = 0.0006) is reproduced only from the published, draw-added durations. With the whole parts alone the slope is positive (+0.0212).
- The text's mean duration, "1.53 ± 0.07 s (n = 120)", matches the whole parts (1.546 ± 0.073), not the published column (2.063 ± 0.078).

## Paper

Gau Y.-T. A., Hsu E. T., Cha R. J., Pak R. W., Looger L. L., Kang J. U., Bergles D. E. "Multicore fiber optic imaging reveals that astrocyte calcium activity in the mouse cerebral cortex is modulated by internal motivational state." *Nature Communications* 2024; 15: 3039. [doi:10.1038/s41467-024-47345-x](https://doi.org/10.1038/s41467-024-47345-x) · [Europe PMC](https://europepmc.org/article/PMC/PMC11002016).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The Source Data workbook (`41467_2024_47345_MOESM3_ESM.xlsx`), sheet `Fig. 5e`, has three columns for 120 rearing events: `Duration`, `Height` and `Ca2+`. `fig5e.csv` transcribes it. The Fig. 5 caption (panel e) says: "Transient magnitude was not correlated with duration of the rearing event". The Results say the "amplitude of the GCaMP fluorescence rise was not obviously correlated with either the duration of the rearing event" (Fig. 5e), and that "rearing events followed a relatively consistent time course lasting 1.53 ± 0.07 s (n = 120)". The Methods (Behavior analysis) say the authors "estimated rearing onset, offset & duration". The Data availability statement says "The source data are provided in the Source Data file." The caption ends "Source data are provided as a Source Data file." The paper does not mention adding random values to durations; a search of the text for jitter, simulated, synthetic, seed and hypothetical finds nothing relevant.

## Finding

```matlab
rng('default')                    % or a fresh MATLAB session (Mersenne Twister, seed 5489)
u = rand(3600, 1);
Duration = whole + u(3481:3600);  % whole = 1, 1.5, 2, 3, 4 or 5 s, one value per event
```

- The whole parts are not generated; they are read from the published value as the multiple of 0.5 nearest to (published − draw). Over all 120 rows, the published values differ from `whole + draw` by at most 5.3 × 10⁻¹⁵, the precision Excel stores. The whole parts are 1 s (70 rows), 1.5 s (1), 2 s (39), 3 s (5), 4 s (4) and 5 s (1).
- The draws are consecutive: sheet row 3 uses stream position 3480 (0-based), sheet row 122 uses 3599. Rows 11-20 (positions 3488-3497) are exactly `1 + rand`, which is the block the screen flagged.
- Sheet row 110 has whole part 1.5; every other row is a whole number of seconds.
- The 3480 draws before the first row were not found in any other column or sheet of the workbook.
- The paper does not say the values were simulated or that random values were added.

Run `python replay.py` (NumPy only), or `octave replay.m` / MATLAB. `replay.py` writes `compare.csv` and exits non-zero on any mismatch; it prints

    120 of 120 Duration cells reproduced (whole part + draw, whole part a multiple of 0.5).

## Published vs generated values

Selected rows of `compare.csv` (all 120 rows are there). Generated values are rounded to the digits Excel stores.

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">stream position</th><th rowspan="2">whole part</th><th colspan="3">Duration (s)</th></tr>
<tr><th>published</th><th>generated (printed digits)</th><th>diff</th></tr>
<tr><td>3</td><td>3480</td><td>1</td><td>1.21377757476203</td><td>1.213777574762</td><td>-1.11e-15</td></tr>
<tr><td>4</td><td>3481</td><td>2</td><td>2.64565866206136</td><td>2.6456586620614</td><td>4.00e-15</td></tr>
<tr><td>5</td><td>3482</td><td>1</td><td>1.38064229128463</td><td>1.3806422912846</td><td>2.89e-15</td></tr>
<tr><td>6</td><td>3483</td><td>1</td><td>1.10371284018689</td><td>1.1037128401869</td><td>1.55e-15</td></tr>
<tr><td>11</td><td>3488</td><td>1</td><td>1.52292776215755</td><td>1.5229277621576</td><td>0</td></tr>
<tr><td>12</td><td>3489</td><td>1</td><td>1.41323774649418</td><td>1.4132377464942</td><td>4.00e-15</td></tr>
<tr><td>13</td><td>3490</td><td>1</td><td>1.21779203552587</td><td>1.2177920355259</td><td>4.44e-15</td></tr>
<tr><td>20</td><td>3497</td><td>1</td><td>1.91960324622626</td><td>1.9196032462263</td><td>-6.66e-16</td></tr>
<tr><td>21</td><td>3498</td><td>2</td><td>2.38481570355352</td><td>2.3848157035535</td><td>-1.33e-15</td></tr>
<tr><td>122</td><td>3599</td><td>1</td><td>1.61553187984054</td><td>1.6155318798405</td><td>3.33e-15</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The whole parts are whole seconds.** Duration minus the draw is a multiple of 0.5 for all 120 rows (largest distance 5.3 × 10⁻¹⁵): 70, 1, 39, 5, 4 and 1 rows at 1, 1.5, 2, 3, 4 and 5 s.
2. **The regression printed on Fig. 5e comes from the draw-added values.** The panel prints Y = −0.02912·X + 1.915, R² = 0.0006 for rear duration and Y = −0.005073·X + 2.493, R² = 0.0051 for rear height. Regressing `Ca2+` on the published `Duration` gives slope −0.02912, intercept 1.915, R² 0.0006; on `Height`, −0.005073, 2.493, 0.0051. On the whole parts alone the slope is +0.0212 and R² is 0.0003. The panel's x axis runs 0-6 s and the published durations span 1.06-5.80 s.
3. **The text matches the whole parts.** The Results give a mean duration of 1.53 ± 0.07 s (n = 120). The published column has mean 2.063, SEM 0.078; its whole parts have mean 1.546, SEM 0.073. The draws add about 0.52 s on average.
4. **Supplementary Fig. 4b carries the same durations as whole seconds.** `L_off − L_on` for the 108 events with values is 1 s (59 events), 1.5 s (1), 2 s (37), 3 s (5), 4 s (4), 5 s (1) and 0.763 s (1, sheet row 44). The counts differ from check 1 by 13 events; the sheet has 12 NaN rows.
5. **`Height` and `Ca2+` carry no draws.** All 120 `Height` values lie on a grid of 75/172 around 90. Both columns were screened with `rngdetect` (`screen/`); no generator or seed matched either.

## Not explained

- **`Height` and `Ca2+`.** Not reproduced by any indexed generator or seed (`screen/height_ca_screen.log`). Neither was examined further.
- **Why the draws were added.** Possible reasons include spreading overlapping points in a scatter plot, or a display step that was kept in the source data. Neither is stated in the paper.
- **The first 3480 draws.** No other column or sheet in the workbook matched the stream in the search made (columns of 8 or more values, whole-number steps plus scaled draws, first 60,000 draws; `search_jitter.py`, `screen/jitter_search_output.txt`).
- **The text's mean.** 1.53 versus the whole parts' 1.546 (1.55 rounded) is a small difference; the Source Data file may differ from the data behind the text.
- **Sheet row 110 (whole part 1.5) and `Ca2+` in sheet row 122 (9.904686315, stored with fewer digits than the other rows).** Not investigated further.

## Open checks

- The paper's code repository (github.com/DEBLab01/NC2023, named in the Code availability statement) was not downloaded; its MATLAB code may show whether random values are added to durations.
- The published Source Data file may differ from the file the figure was made from.
- No preprint or thesis version was compared.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the source data and the figure.

## Technical notes

- MATLAB's `rand` after `rng('default')` is the Mersenne Twister seeded with 5489; its doubles equal NumPy's `RandomState(5489).random_sample()`. `replay.m` runs in Octave by loading `mt19937_seed5489_state.txt`. The paper says statistics were done in R and MATLAB; the stream here is MATLAB's, so there is no `replay.R`.
- Stream positions are 0-based draws after seeding; the paper's rows 3-122 take positions 3480-3599.
- The tolerance in `replay.py` is 10⁻¹²; the largest difference is 5.3 × 10⁻¹⁵. A row whose fraction was unrelated to the draw would pass about 4 times in 10¹².
- `compare.csv` also lists the draw and the inferred whole part. `search_jitter.py` (needs openpyxl and `sources/`) searched every numeric column of the workbook for whole-number steps plus scaled draws from this stream; only this column matched. The workbook's other sheets were also screened for plain (unshifted) matches: one flagged block in 1,168 sequences.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2024_47345_MOESM3_ESM.xlsx [Fig. 5e], column 'Duration' | `np.random.seed(5489)`, then `1 + 1 * np.random.random_sample(3498)` | `rng('default')`, then `1 + 1 * rand(3498, 1)` | 3488–3497 | 10 of 10 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the recipe, checks, what is not explained, status |
| `fig5e.csv` | Fig. 5e source data (`Duration`, `Height`, `Ca2+`), transcribed from the workbook |
| `suppl_fig4b.csv` | Supplementary Fig. 4b source data (`L_off (event)`, `L_on (event)`), sheet rows 3-122 |
| `replay.py` | regenerates the 120 Duration cells with NumPy and compares each; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave |
| `compare.csv` | published, draw, whole part, generated and diff for every Duration cell |
| `checks.py` | the supporting observations above |
| `search_jitter.py`, `screen/` | search of the whole workbook; screen of the `Height` and `Ca2+` columns |
| `requirements.txt`, `.gitignore` | dependencies; `sources/` is not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "These studies were supported by grants from the National Institutes of Health (NS050274; MH100024; and MH083728) and a Discovery Award from The Johns Hopkins University to D.E.B."
