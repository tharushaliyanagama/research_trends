"""Summarise the OPSD TransnetBW replication runs of the original KIT Transformer (Hertel et al. 2022)."""
import glob, json, os
import numpy as np, pandas as pd
here = os.path.dirname(os.path.abspath(__file__))
rows = []
for f in sorted(glob.glob(os.path.join(here, "w*_s*.json"))):
    d = json.load(open(f)); c = d["trainingConfig"]; e = d["evaluation"]
    comp = e["expected_predicted_comparison"]
    y = np.array([x["expected"] for x in comp]); p = np.array([x["predicted"] for x in comp])
    rows.append(dict(input_hours=c["time_series_window"], horizon_hours=c["forecasting_horizon"], seed=c["seed"],
                     epochs=len(d["trainingReport"]["epochs"]), train_time_min=round(d.get("training_time", np.nan) / 60, 1),
                     test_windows=len(comp), MAPE_pct=round(100 * e["total_mape_loss"], 3),
                     MASE=round(e["total_mase_loss"], 4),
                     MAE_MW=round(float(np.abs(y - p).mean()), 1),
                     RMSE_MW=round(float(np.sqrt(((y - p) ** 2).mean())), 1)))
df = pd.DataFrame(rows); df.to_csv(os.path.join(here, "results_per_run.csv"), index=False)
print(df.to_string(index=False))
g = df.groupby("input_hours")[["MAPE_pct", "MASE", "MAE_MW", "RMSE_MW"]].agg(["mean", "std", "count"]).round(3)
g.to_csv(os.path.join(here, "summary.csv")); print(); print(g.to_string())
