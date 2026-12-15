# Source code zips

| Zip | What is inside | Result |
|---|---|---|
| `LSTNet_2018_original_source_code.zip` | Authors' LSTNet code (github.com/laiguokun/LSTNet) with the Python 3 / PyTorch 2 patch applied, their `electricity.txt` (321 clients, gzipped), `ele.sh`, our re-run logs and results | RSE 0.1022 +/- 0.0024 vs paper 0.1007 |
| `Transformer_2022_KIT_original_source_code.zip` | KIT authors' Transformer code with the pandas-2 patch applied, their notebooks, OPSD TransnetBW load (the 2 columns the code reads, values unchanged), our re-run logs and results | MAPE 3.06% +/- 0.02 vs paper 3.05-3.20% |
| `shared_protocol_512to96_source_code.zip` | Our project on the team dataset (UCI `hourly_demand.csv`, 512 h -> 96 h): LSTNet, Transformer and PatchTST code, configs, data, trained models (`model.pt`), predictions, report figures, the early preprocessing notebook | see README inside |

Each original-code zip has a `HOW_TO_RUN.txt`. Unpacked copies of the replication results are in
`../lstnet_original_replication/` and `../kit_opsd_replication/`.
