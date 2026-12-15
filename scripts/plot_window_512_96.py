"""
Show what one forecast looks like: the model reads the previous 512 hours and predicts the next 96 hours.

Makes one figure with two panels:
  top    - a real test window: the 512-hour input (shaded), then the 96 hours the model forecasts,
           with the actual load, the model's forecast and the seasonal naive baseline
  bottom - how the test windows slide: each new window starts 96 hours after the last one,
           so the 46 forecast blocks cover Jul-Dec 2014 with no overlap

Usage (from the project folder):
  python scripts/plot_window_512_96.py                       # Transformer, seed 43, a typical window
  python scripts/plot_window_512_96.py --model lstnet         # same picture for LSTNet
  python scripts/plot_window_512_96.py --window 20           # pick a test window (0-45)
  python scripts/plot_window_512_96.py --source kit \
      --kit-json ../repo/kit-transformer/replication_results/w512_s0.json \
      --kit-csv ../repo/kit-transformer/data/opsd-time_series-2020-10-06/time_series_15min_singleindex.csv
                                                             # original KIT code on OPSD TransnetBW

Output: outputs/report/window_512_to_96_<model>.png (or ..._kit_opsd.png)
"""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "report"
INPUT_H, HORIZON_H = 512, 96
COLOURS = {"lstnet": "#257de0", "transformer": "#f47230", "patchtst": "#00b894", "kit": "#f47230"}
LABELS = {"lstnet": "LSTNet", "transformer": "Transformer", "patchtst": "PatchTST",
          "kit": "Original KIT Transformer"}
INK, MUTED, GRID = "#1f2328", "#6e7781", "#d0d7de"


# ---------------------------------------------------------------- data loading
def load_ours(model: str, seed: int, window: int | None):
    """Our shared-protocol runs (UCI ElectricityLoadDiagrams, hourly_demand.csv)."""
    series = pd.read_csv(ROOT / "data" / "raw" / "hourly_demand.csv", parse_dates=["timestamp"])
    series = series.set_index("timestamp")["total_load_kwh"] / 1000.0           # kWh -> MWh
    pred = pd.read_csv(ROOT / "outputs" / model / f"seed_{seed}" / "test_predictions.csv",
                       parse_dates=["timestamp"])
    n_windows = pred["window"].nunique()
    if window is None:                                                           # typical (median-error) window
        mae = pred.assign(e=(pred.actual_kwh - pred.forecast_kwh).abs()).groupby("window")["e"].mean()
        window = int(mae.sort_values().index[len(mae) // 2])
    g = pred[pred["window"] == window].sort_values("step")
    start = g["timestamp"].iloc[0]
    hist = series.loc[start - pd.Timedelta(hours=INPUT_H): start - pd.Timedelta(hours=1)]
    assert len(hist) == INPUT_H, f"expected {INPUT_H} input hours, got {len(hist)}"
    return dict(hist_t=hist.index, hist=hist.values,
                fut_t=g["timestamp"].values, actual=g["actual_kwh"].values / 1000,
                forecast=g["forecast_kwh"].values / 1000, naive=g["seasonal_naive_kwh"].values / 1000,
                window=window, n_windows=n_windows, unit="MWh",
                dataset="UCI ElectricityLoadDiagrams (313 clients, hourly) - test set Jul-Dec 2014",
                first_start=pred["timestamp"].min(), stride_h=HORIZON_H)


def load_kit(json_path: Path, csv_path: Path, window: int | None):
    """Original KIT code on OPSD TransnetBW: forecasts are stored inside the experiment JSON."""
    exp = json.loads(Path(json_path).read_text())
    comp = exp["evaluation"]["expected_predicted_comparison"]
    in_h = exp["trainingConfig"]["time_series_window"]
    raw = pd.read_csv(csv_path, usecols=["utc_timestamp", "DE_transnetbw_load_actual_entsoe_transparency"],
                      parse_dates=["utc_timestamp"])
    s = raw.set_index("utc_timestamp")["DE_transnetbw_load_actual_entsoe_transparency"]
    s = s.resample("1h").mean()                                                  # 15-min -> hourly, MW
    if window is None:                       # typical (median-error) window among those starting at midnight
        mid = [i for i, c in enumerate(comp) if pd.Timestamp(c["date"]).hour == 0]
        maes = [np.mean(np.abs(np.array(comp[i]["expected"]) - np.array(comp[i]["predicted"]))) for i in mid]
        window = mid[int(np.argsort(maes)[len(maes) // 2])]
    c = comp[window]
    start = pd.Timestamp(c["date"])
    if start.tzinfo is None:
        start = start.tz_localize("UTC")
    hist = s.loc[start - pd.Timedelta(hours=in_h): start - pd.Timedelta(hours=1)]
    fut_t = pd.date_range(start, periods=HORIZON_H, freq="1h")
    week_before = s.reindex(fut_t - pd.Timedelta(hours=168)).values                # seasonal naive, lag 168
    return dict(hist_t=hist.index, hist=hist.values, fut_t=fut_t,
                actual=np.array(c["expected"]).ravel(), forecast=np.array(c["predicted"]).ravel(),
                naive=week_before, window=window, n_windows=len(comp), unit="MW",
                dataset="OPSD TransnetBW (Baden-Wuerttemberg, hourly) - test set 2019",
                first_start=pd.Timestamp(comp[0]["date"]), input_h=in_h, stride_h=1)


# ---------------------------------------------------------------- drawing
def draw(d, model_key, out_path):
    in_h = d.get("input_h", INPUT_H)
    colour, label = COLOURS[model_key], LABELS[model_key]
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(13, 7.4), gridspec_kw={"height_ratios": [3.2, 1]})
    fig.patch.set_facecolor("white")

    # hours relative to the forecast origin: input is -512..-1, forecast is 0..95
    x_in = np.arange(-in_h, 0)
    x_out = np.arange(0, HORIZON_H)
    lo = np.nanmin(np.concatenate([d["hist"], d["actual"], d["forecast"]]))
    hi = np.nanmax(np.concatenate([d["hist"], d["actual"], d["forecast"]]))
    pad = (hi - lo) * 0.12

    ax.axvspan(-in_h, 0, color="#257de0", alpha=0.07, lw=0)
    ax.axvspan(0, HORIZON_H, color=colour, alpha=0.10, lw=0)
    ax.plot(x_in, d["hist"], color=INK, lw=1.2, label="input the model reads (actual load)")
    ax.plot(x_out, d["actual"], color=INK, lw=2, label="actual load (hidden from the model)")
    ax.plot(x_out, d["naive"], color="#8c8c8c", lw=1.5, ls="--", label="seasonal naive (same hour last week)")
    ax.plot(x_out, d["forecast"], color=colour, lw=2.2, label=f"{label} forecast")
    ax.axvline(0, color=INK, lw=1.2)
    ax.text(0, hi + pad * 0.55, " forecast origin", ha="left", va="center", fontsize=9, color=INK)

    # span arrows
    yb = lo - pad * 0.55
    for a, b, txt in [(-in_h, 0, f"INPUT: previous {in_h} hours  (≈ {in_h / 24:.1f} days)"),
                      (0, HORIZON_H, f"OUTPUT: next {HORIZON_H} h\n(4 days)")]:
        ax.add_patch(FancyArrowPatch((a, yb), (b, yb), arrowstyle="<|-|>", mutation_scale=12,
                                     color=MUTED, lw=1.2))
        ax.text((a + b) / 2, yb - pad * 0.25, txt, ha="center", va="top", fontsize=10,
                color=INK, fontweight="bold")
    ax.set_ylim(lo - pad * 1.9, hi + pad)
    ax.set_xlim(-in_h - 4, HORIZON_H + 4)
    ticks = list(range(-in_h, 0, 24 if in_h <= 168 else 128)) + [0, HORIZON_H]
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{t:+d} h" if t else "0" for t in ticks], fontsize=9)
    ax.set_ylabel(f"system load ({d['unit']})")
    t0 = pd.Timestamp(d["fut_t"][0])
    mae_m = np.mean(np.abs(d["actual"] - d["forecast"]))
    mae_n = np.nanmean(np.abs(d["actual"] - d["naive"]))
    ax.set_title(f"One forecast, step by step: {label} reads {in_h} hours and predicts the next {HORIZON_H}\n"
                 f"Test window {d['window'] + 1} of {d['n_windows']}, forecast starts {t0:%a %d %b %Y %H:%M}  |  "
                 f"window MAE: {label} {mae_m:,.1f} {d['unit']}, naive {mae_n:,.1f} {d['unit']}",
                 loc="left", fontsize=11.5, color=INK)
    ax.legend(loc="upper left", fontsize=8.5, frameon=False, ncol=2)
    ax.grid(axis="y", color=GRID, lw=0.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

    # bottom: sliding windows schematic (first three test windows)
    stride = d.get("stride_h", HORIZON_H)
    step = stride if stride >= 24 else 24          # stride-1 windows would overlap; draw them 24 h apart, say so
    for i in range(3):
        y = 2 - i
        s0 = i * step
        ax2.add_patch(Rectangle((s0 - in_h, y - 0.32), in_h, 0.64, color="#257de0", alpha=0.25, lw=0))
        ax2.add_patch(Rectangle((s0, y - 0.32), HORIZON_H, 0.64, color=colour, alpha=0.85, lw=0))
        ax2.text(s0 - in_h - 8, y, f"window {i + 1}", ha="right", va="center", fontsize=9, color=INK)
        lab = (f"forecast hours {s0}–{s0 + HORIZON_H - 1}" if stride == HORIZON_H
               else f"starts {i * stride} h after window 1")
        ax2.text(s0 + HORIZON_H + 6, y, lab, ha="left", va="center", fontsize=8.5, color=MUTED)
    if stride == HORIZON_H:
        note = (f"... {d['n_windows']} windows in total; each starts 96 h after the last, so the "
                f"forecast blocks never overlap and every test hour is predicted exactly once")
    else:
        note = (f"... {d['n_windows']:,} windows in total; a new one starts every hour, so the forecasts overlap "
                f"(drawn 24 h apart here for clarity) - this is the original paper's test design")
    ax2.text(-in_h - 8, -0.95, note, ha="left", va="center", fontsize=9, color=INK)
    ax2.set_xlim(-in_h - 100, 2 * HORIZON_H + HORIZON_H + 230)
    ax2.set_ylim(-1.4, 2.6)
    ax2.axis("off")
    ax2.text(-in_h - 100, 2.55, f"How the test set is cut (blue = {in_h} h input, coloured = 96 h forecast)",
             fontsize=10, color=INK, fontweight="bold", va="bottom")

    fig.text(0.01, 0.005, f"Data: {d['dataset']}", fontsize=8, color=MUTED)
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=160)
    plt.close(fig)
    print(f"saved {out_path}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--source", choices=["ours", "kit"], default="ours")
    p.add_argument("--model", choices=["transformer", "lstnet", "patchtst"], default="transformer")
    p.add_argument("--seed", type=int, default=43)
    p.add_argument("--window", type=int, default=None, help="test window index (0-based); default = median error")
    p.add_argument("--kit-json", type=Path)
    p.add_argument("--kit-csv", type=Path)
    p.add_argument("--out", type=Path)
    a = p.parse_args()
    if a.source == "ours":
        d = load_ours(a.model, a.seed, a.window)
        draw(d, a.model, a.out or OUT / f"window_512_to_96_{a.model}.png")
    else:
        d = load_kit(a.kit_json, a.kit_csv, a.window)
        draw(d, "kit", a.out or OUT / f"window_{d['input_h']}_to_96_kit_opsd.png")


if __name__ == "__main__":
    main()
