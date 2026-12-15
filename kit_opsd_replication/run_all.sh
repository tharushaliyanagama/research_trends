#!/bin/bash
# Re-runs the original KIT Transformer (Hertel et al. 2022) on OPSD TransnetBW.
# Run A = the paper's own setup (168 h in -> 96 h out); Run B = our team protocol (512 h in -> 96 h out).
cd "$(dirname "$0")/.."
PY=.venv/Scripts/python.exe
for W in 168 512; do
  for S in 0 1 2; do
    echo "=== window $W seed $S start $(date +%T)"
    $PY -W ignore main.py --model TimeSeriesTransformer --forecasting_horizon 96 \
        --time_series_window $W --transformer_labels_count 48 --seed $S \
        > replication_results/log_w${W}_s${S}.txt 2>&1
    f=$(ls -t experiments/TimeSeriesTransformer*.json | head -1)
    mv "$f" replication_results/w${W}_s${S}.json
    grep -o "'total_mape_loss': [0-9.]*" replication_results/log_w${W}_s${S}.txt
  done
done
echo ALL DONE $(date +%T)
