# Replication: original KIT Transformer on its original data (OPSD TransnetBW)

Paper: Hertel et al. (2022), *Evaluation of Transformer Architectures for Electrical Load Time-Series Forecasting*.
Code: the authors' repository (this folder's parent), run as published.
Data: Open Power System Data 2020-10-06, column `DE_transnetbw_load_actual_entsoe_transparency`
(15-min values averaged to hourly). Split as in the paper: train 2015-2017, validation 2018, test 2019.

## Results (TimeSeriesTransformer, 96-hour horizon)

| Setup | Seeds | Test MAPE | MASE | MAE (MW) | RMSE (MW) | Epochs | Train time |
|---|---|---|---|---|---|---|---|
| Paper's own runs (experiments/final) | 7 | 3.05-3.20 % | 0.48-0.50 | - | - | ~10 | - |
| **Our re-run, paper setup: 168 h -> 96 h** | 0, 1, 2 | **3.06 % +/- 0.02** | 0.482 | 206.7 +/- 1.5 | 265.9 +/- 2.1 | 8-11 | 12-15 min |
| Our re-run, team setup: 512 h -> 96 h | 0 (single seed) | 3.13 % | 0.481 | 209.2 | 270.8 | 10 | 34 min |

Per-run numbers: `results_per_run.csv`; means: `summary.csv` (made by `summarise.py`).

## How it was run
`bash replication_results/run_all.sh` (from the repo folder, with `.venv` = Python 3.12 + workalendar).
The 512-hour setup was stopped after seed 0 by decision (one seed is enough for this check).

## Notes for the report
- The re-run reproduces the paper: 3.06 % MAPE vs 3.05-3.20 % reported.
- Test design differs from our shared protocol: the KIT code forecasts from **every hour** of 2019
  (8,496 overlapping windows), not every 96 h. The 512 h run has fewer windows (8,152) because the code
  takes the input history from inside the 2019 test year, so its first forecast starts 344 h later.
- The published code feeds 10 input features; the paper's saved runs list 12 (hour-of-week, later
  commented out in the code). We ran the code as published.
- Two small compatibility edits for pandas 2 (no change to the method):
  `data_loading/transformer_dataset.py` and `standard_dataset.py` - `weekofyear` -> `isocalendar()[1]`,
  and the Christmas-period check compares Timestamps instead of a Timestamp with a date.
- Figures: `window_168_to_96_kit_opsd.png`, `window_512_to_96_kit_opsd.png`
  (made by `transformer-forecasting/scripts/plot_window_512_96.py --source kit`).

## About this copy
This folder is a copy of `repo/kit-transformer/replication_results/` (the authors' code folder is not ours to push).
The four raw experiment files (`w168_s0.json` ... `w512_s0.json`, about 30 MB each, every forecast) are
kept only on the local PC, so `summarise.py` must be run from that folder. `pandas2_compat.patch` holds
the two compatibility edits made to the authors' code (`git apply` it inside a fresh clone of their repo).
