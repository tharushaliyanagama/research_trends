# Uploading the Transformer part to the team repository (VS Code)

Team repository: https://github.com/neelia26/Time-Series-Forecasting-for-electricity-demand. Its main branch is **`Historical-Comparison`** (not `main`).

Our code goes into one new folder, `transformer/`, at the top of the team repository. It reads the team's own `electricity_processed_data/hourly_demand.csv`, so no data is copied.

| Folder in this repo | Who uploads it | Branch name |
|---|---|---|
| `team_upload/part_A_tharusha/transformer/` | Tharusha | `transformer-data-evaluation` |
| `team_upload/part_B_gagani/transformer/` | Gagani | `transformer-model-training` |

Part B uses Part A's code, so **merge Part A first**. After both are merged, `transformer/` is the complete project.

## 0 · One-time setup (each person, on their own laptop)

1. Install **Git** (git-scm.com) and **VS Code**. In VS Code, sign in to GitHub: click the person icon at the bottom left, then *Sign in with GitHub*.
2. Gagani: ask Tharusha to add you to this private repo (*research_trends → Settings → Collaborators → Add people*). Ask Neelia to add you to the team repo if you can't push to it.
3. Get the upload folders: in VS Code press `Ctrl+Shift+P`, choose **Git: Clone**, paste `https://github.com/tharushaliyanagama/research_trends.git`, and pick a folder.

## 1 · Clone the team repository

1. `Ctrl+Shift+P` → **Git: Clone** → paste `https://github.com/neelia26/Time-Series-Forecasting-for-electricity-demand.git` → choose a folder → **Open**.
2. Check the bottom-left corner of VS Code shows the branch **Historical-Comparison**. If it doesn't, click the branch name and choose `Historical-Comparison`.
3. Get the newest version: click the **Source Control** icon (left bar), then the **…** menu → **Pull**.

## 2 · Tharusha: Part A

1. Click the branch name at the bottom left → **+ Create new branch…** → type `transformer-data-evaluation` → Enter.
2. In File Explorer, copy the folder `research_trends\team_upload\part_A_tharusha\transformer` into the team repo folder (next to `electricity_processed_data`).
3. In VS Code, open **Source Control** (`Ctrl+Shift+G`). The new files appear under *Changes*. Click **+** next to *Changes* to stage all of them.
4. Type the message `Transformer part A: data pipeline and evaluation` and click **Commit**.
5. Click **Publish Branch**. This pushes the branch to GitHub.
6. On GitHub, a yellow bar offers **Compare & pull request**. Set *base* to `Historical-Comparison`, then click **Create pull request**. Merge it, or ask the group to review it first.

## 3 · Gagani: Part B (after Part A is merged)

1. Switch to `Historical-Comparison` (bottom-left branch name) and **Pull**, so Part A is included.
2. Branch name → **+ Create new branch…** → `transformer-model-training`.
3. Copy the *contents* of `research_trends\team_upload\part_B_gagani\transformer\` into the team repo's existing `transformer` folder. Choose to merge the folders; no files are replaced.
4. **Source Control** → **+** to stage all → message `Transformer part B: model, training and results` → **Commit** → **Publish Branch**.
5. On GitHub → **Compare & pull request** → base `Historical-Comparison` → **Create pull request** → merge.

## 4 · Check it works (anyone, after both merges)

Open a terminal in VS Code (`` Ctrl+` ``):
```powershell
cd transformer; python -m pip install -r requirements.txt
```
```powershell
python scripts/prepare_data.py --team-data ../electricity_processed_data
```
```powershell
python scripts/run_experiment.py --model transformer
```

## Tips

- If **Publish Branch** asks to sign in, accept the GitHub sign-in in the browser.
- If GitHub says the branch is "behind", click **Update branch** on the pull request page.
- Never commit to `Historical-Comparison` directly: always use your own branch and a pull request.
