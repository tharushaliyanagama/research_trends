# Source code zip

`Source_codes_of_Tharusha_and_Gagani.zip` (1.4 MB) - source code only; no trained models, predictions,
figures, logs or datasets, except the team's processed `hourly_demand.csv` (0.8 MB) so the shared
project runs straight from the zip.

| Folder in the zip | What it is |
|---|---|
| `LSTNet_2018_original/` | Authors' LSTNet code (github.com/laiguokun/LSTNet), compatibility patch applied, run scripts, HOW_TO_RUN.txt |
| `Transformer_2022_KIT_original/` | KIT authors' Transformer code and notebooks, compatibility patch applied, run scripts, HOW_TO_RUN.txt |
| `shared_protocol_512to96/` | Our code for the team comparison (512 h -> 96 h): LSTNet, Transformer, PatchTST, configs, scripts, `hourly_demand.csv`, preprocessing notebook |

Results, logs and figures are in `../kit_opsd_replication/`, `../lstnet_original_replication/` and `../outputs/`.
