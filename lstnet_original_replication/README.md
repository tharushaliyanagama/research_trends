# Replication: original LSTNet on its original data (electricity.txt)

Paper: Lai, Chang, Yang and Liu (2018), *Modeling Long- and Short-Term Temporal Patterns with Deep Neural
Networks*, SIGIR'18 (arXiv:1703.07015).
Code: the authors' repository github.com/laiguokun/LSTNet (commit 093c4dc), run as published.
Data: `electricity.txt` from github.com/laiguokun/multivariate-time-series-data - 26,304 hourly readings x
321 clients (UCI ElectricityLoadDiagrams 2012-2014). Prepared by the authors' `utils.py`: each client scaled
by its own maximum (`--normalize 2`), split 60 / 20 / 20 in time order, 168-hour input window.

Command (from the authors' `ele.sh`; only `--gpu 3` -> `--gpu 0`, as this PC has one GPU):
`python main.py --gpu 0 --horizon 24 --data data/electricity.txt --save save/elec.pt --output_fun Linear`
Defaults kept: 100 epochs, Adam lr 0.001, batch 128, L1 loss, CNN 100 x 6, GRU 100, skip-GRU 5 (skip 24),
highway 24, dropout 0.2, gradient clip 10. Task: predict all 321 clients 24 hours ahead (single step).

## Results (test set, model with the best validation RSE)

| | Test RSE (lower is better) | Test CORR (higher is better) | Test RAE |
|---|---|---|---|
| Paper, Table 2, LSTNet-Skip, Electricity, horizon 24 | 0.1007 | 0.9119 | - |
| Re-run, seed 54321 (authors' default) | 0.1039 | 0.9006 | 0.0559 |
| Re-run, seed 1 | 0.1033 | 0.9069 | 0.0555 |
| Re-run, seed 2 | 0.0994 | 0.9098 | 0.0533 |
| **Re-run, mean of 3 seeds** | **0.1022 +/- 0.0024** | **0.9058 +/- 0.0047** | 0.0549 |

The re-run is within 1.5 % of the paper's RSE and 0.7 % of its CORR; seed 2 beats the paper's RSE.
For scale, the paper's AR baseline scores RSE 0.1054 and RNN-GRU 0.1295 at the same horizon, so the
re-run is clearly in LSTNet's range. 325,871 parameters; about 9 minutes per run on an RTX 3050 laptop GPU.

## Changes to the authors' code (`py3_torch2_compat.patch`) - needed to run on Python 3.12 + PyTorch 2.5
The code targets Python 2.7 + PyTorch 0.3. None of these change the method:
1. `loss.data[0]` -> `loss.item()` (3 places) - 0-dim tensors since PyTorch 0.4.
2. `nn.L1Loss/MSELoss(size_average=False)` -> `reduction='sum'` - same sum-of-errors loss, new argument name.
3. `torch.load(f)` -> `torch.load(f, weights_only=False)` - reloads the saved best model as before.
4. `models/LSTNet.py`: `skip = int(args.skip)` and `pt = (P - Ck) // skip` - `--skip` is parsed as a float,
   and the skip-GRU needs a whole number of 24-hour periods (168-6 -> 6 periods), as in Python 2 behaviour.

## Files
`run_all.sh` (the three runs), `log_seed*.txt` (every epoch), `results_per_seed.csv`, `summary.csv`,
`summarise.py` (rebuilds the CSVs from the logs), `py3_torch2_compat.patch`.

## About this copy
Copy of `repo/lstnet-original/replication_results/`. To repeat: clone github.com/laiguokun/LSTNet,
`git apply py3_torch2_compat.patch`, put `electricity.txt` in `data/`, make `save/`, then `bash run_all.sh`
from a `replication_results/` folder inside the clone.
