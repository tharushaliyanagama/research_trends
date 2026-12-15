#!/bin/bash
# Original LSTNet (Lai et al. 2018) on its original electricity data, command from ele.sh:
#   python main.py --gpu 3 --horizon 24 --data data/electricity.txt --save save/elec.pt --output_fun Linear
# Only change: --gpu 0 (single-GPU PC). Seed 54321 is the authors' default; 1 and 2 show the spread.
cd "$(dirname "$0")/.."
for S in 54321 1 2; do
  echo "=== seed $S start $(date +%T)"
  "/c/Program Files/Python312/python.exe" -W ignore main.py --gpu 0 --horizon 24 --data data/electricity.txt \
     --save save/elec_s$S.pt --output_fun Linear --seed $S > replication_results/log_seed$S.txt 2>&1
  tail -1 replication_results/log_seed$S.txt
done
echo ALL DONE $(date +%T)
