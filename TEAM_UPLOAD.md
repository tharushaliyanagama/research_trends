# Uploading the Transformer part to the team repository (VS Code terminal)

Team repository: https://github.com/neelia26/Time-Series-Forecasting-for-electricity-demand. Its main branch is **`Historical-Comparison`** (not `main`).

Only the `transformer` folder goes to the team repository. The `team_upload` folder itself stays in this personal repo:

| Copy this folder into the team repo | Who | Branch |
|---|---|---|
| `team_upload/part_A_tharusha/transformer` | Tharusha | `transformer-data-evaluation` |
| `team_upload/part_B_gagani/transformer` | Gagani | `transformer-model-training` |

In the team repo, the code reads `electricity_processed_data/hourly_demand.csv` automatically. Part B uses Part A's code, so **merge Part A first**.

Open the terminal in VS Code with `` Ctrl+` `` (PowerShell). Run the commands one at a time.

## 0 · One-time setup

**Update Git first.** Git 2.45.1 has a bug that stops the team repo from cloning ("active `post-checkout` hook found"), because the team repo uses Git LFS.
```powershell
git update-git-for-windows
```
Close and reopen VS Code, then check that the version is 2.45.2 or newer:
```powershell
git --version
```

**Gagani only:** clone this personal repo to get the files (Tharusha must first add you under *Settings → Collaborators*):
```powershell
cd D:\
```
```powershell
git clone https://github.com/tharushaliyanagama/research_trends.git
```

## 1 · Clone the team repository (both)

```powershell
cd D:\
```
```powershell
git clone --branch Historical-Comparison https://github.com/neelia26/Time-Series-Forecasting-for-electricity-demand.git team-repo
```
```powershell
cd D:\team-repo
```
Then open it in VS Code (**File → Open Folder → D:\team-repo**).

## 2 · Tharusha: Part A

```powershell
git checkout -b transformer-data-evaluation
```
```powershell
Copy-Item "D:\Research Trends\transformer-forecasting\team_upload\part_A_tharusha\transformer" . -Recurse
```
```powershell
git add transformer
```
```powershell
git commit -m "Transformer part A: data pipeline and evaluation"
```
```powershell
git push -u origin transformer-data-evaluation
```
Then open the link that `git push` prints (or go to the repo on GitHub → **Compare & pull request**). Set *base* to `Historical-Comparison` and click **Create pull request** → **Merge pull request**.

## 3 · Gagani: Part B (after Part A is merged)

```powershell
git checkout Historical-Comparison
```
```powershell
git pull
```
```powershell
git checkout -b transformer-model-training
```
```powershell
Copy-Item "D:\research_trends\team_upload\part_B_gagani\transformer\*" "transformer\" -Recurse -Force
```
(Change `D:\research_trends` if you cloned the personal repo somewhere else.)
```powershell
git add transformer
```
```powershell
git commit -m "Transformer part B: model, training and results"
```
```powershell
git push -u origin transformer-model-training
```
Then on GitHub: **Compare & pull request** → base `Historical-Comparison` → **Create** → **Merge**.

## 4 · Check it works (anyone, after both merges)

```powershell
git checkout Historical-Comparison
```
```powershell
git pull
```
```powershell
cd transformer; python -m pip install -r requirements.txt
```
```powershell
python scripts/prepare_data.py --team-data ../electricity_processed_data
```
It should print 16,937 / 45 / 46 windows and `windows match=True` for all three splits.

## 5 · LSTNet (after the Transformer parts are merged)

LSTNet goes into the same `transformer` folder, because it uses the same data, training loop and evaluation code. Tharusha pushes the model and training first; Gagani then pushes the evaluation and results.

| Copy this folder's contents into `transformer\` | Who | Branch |
|---|---|---|
| `team_upload/lstnet_training_tharusha/transformer` | Tharusha | `lstnet-model-training` |
| `team_upload/lstnet_evaluation_gagani/transformer` | Gagani | `lstnet-evaluation` |

**Tharusha: LSTNet training**, in `D:\Research Trends\team-repo`:
```powershell
git checkout Historical-Comparison
```
```powershell
git pull
```
```powershell
git checkout -b lstnet-model-training
```
```powershell
Copy-Item "D:\Research Trends\transformer-forecasting\team_upload\lstnet_training_tharusha\transformer\*" "transformer\" -Recurse -Force
```
```powershell
git add transformer
```
```powershell
git commit -m "LSTNet: model and training"
```
```powershell
git push -u origin lstnet-model-training
```
On GitHub: **Compare & pull request** → base `Historical-Comparison` → **Create** → **Merge**.

**Gagani: LSTNet evaluation** (after Tharusha's LSTNet pull request is merged). First get the new files into the personal repo copy:
```powershell
cd D:\research_trends
```
```powershell
git pull
```
Then in the team repo:
```powershell
cd D:\team-repo
```
```powershell
git checkout Historical-Comparison
```
```powershell
git pull
```
```powershell
git checkout -b lstnet-evaluation
```
```powershell
Copy-Item "D:\research_trends\team_upload\lstnet_evaluation_gagani\transformer\*" "transformer\" -Recurse -Force
```
```powershell
git add transformer
```
```powershell
git commit -m "LSTNet: evaluation and results"
```
```powershell
git push -u origin lstnet-evaluation
```
On GitHub: **Compare & pull request** → base `Historical-Comparison` → **Create** → **Merge**.

Check, after both merges: `cd transformer`, then `python scripts/sanity_check.py --model lstnet` should print `PASS`. To retrain: `python scripts/run_experiment.py --model lstnet` (about 2 minutes per seed on the GPU).

## If something goes wrong

- `git push` is refused with "permission denied" or a 403 error: ask Neelia to add you as a collaborator on the team repo.
- `git commit` says "Please tell me who you are": run `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"`.
- "Updates were rejected": run `git pull`, then `git push` again.
- Never commit to `Historical-Comparison` directly: always use your own branch and a pull request.
