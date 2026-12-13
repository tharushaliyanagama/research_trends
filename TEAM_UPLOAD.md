# Uploading the Transformer part to the team repository

Team repository: `neelia26/Time-Series-Forecasting-for-electricity-demand`

Our code goes into one new folder, `transformer/`, in the team repository. It reads the team's own `electricity_processed_data/hourly_demand.csv`, so no data is copied.

Ready-made folders, containing only each person's files, are in `team_upload/`:

| Folder | Who pushes it | Branch name |
|---|---|---|
| `team_upload/part_A_tharusha/transformer/` | Tharusha | `transformer-data-evaluation` |
| `team_upload/part_B_gagani/transformer/` | Gagani | `transformer-model-training` |

Part B imports Part A, so **merge Part A first**. After both are merged, `transformer/` is the complete project.

## Tharusha: Part A

```powershell
git clone https://github.com/neelia26/Time-Series-Forecasting-for-electricity-demand.git team-repo
```
```powershell
cd team-repo; git checkout -b transformer-data-evaluation
```
Copy the `transformer` folder from `team_upload/part_A_tharusha/` into `team-repo/`, then:
```powershell
git add transformer; git commit -m "Transformer part A: data pipeline and evaluation"
```
```powershell
git push -u origin transformer-data-evaluation
```
Open a pull request on GitHub from `transformer-data-evaluation` into `main`.

## Gagani: Part B

```powershell
git clone https://github.com/neelia26/Time-Series-Forecasting-for-electricity-demand.git team-repo
```
```powershell
cd team-repo; git checkout -b transformer-model-training
```
Copy the `transformer` folder from `team_upload/part_B_gagani/` into `team-repo/` (it merges with Part A's folder), then:
```powershell
git add transformer; git commit -m "Transformer part B: model, training and results"
```
```powershell
git push -u origin transformer-model-training
```
Open a pull request from `transformer-model-training` into `main` after Part A is merged.

If you need someone with write access to the team repository to add you first, ask Neelia (the repository owner).

## After both are merged

```powershell
cd transformer; python -m pip install -r requirements.txt
```
```powershell
python scripts/prepare_data.py --team-data ../electricity_processed_data
```
```powershell
python scripts/run_experiment.py --model transformer
```
