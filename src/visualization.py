from typing import Optional
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid", context="talk")


def plot_sector_el_bars(
	baseline_by_sector: pd.DataFrame,
	stressed_by_sector: pd.DataFrame,
	title: str = "Expected Loss by Sector (Baseline vs Stressed)",
	save_path: Optional[str] = None,
):
	merged = baseline_by_sector.merge(
		stressed_by_sector, on="sector", how="outer", suffixes=("_baseline", "_stressed")
	).fillna(0.0)
	merged = merged.sort_values("expected_loss_stressed", ascending=False)

	plt.figure(figsize=(14, 8))
	x = np.arange(len(merged))
	width = 0.38
	plt.bar(x - width / 2, merged["expected_loss_baseline"] / 1e6, width, label="Baseline")
	plt.bar(x + width / 2, merged["expected_loss_stressed"] / 1e6, width, label="Stressed")
	plt.xticks(x, merged["sector"], rotation=45, ha="right")
	plt.ylabel("Expected Loss (EUR millions)")
	plt.title(title)
	plt.legend()
	plt.tight_layout()
	if save_path:
		plt.savefig(save_path, dpi=150)
	plt.show()


def plot_waterfall(
	waterfall_df: pd.DataFrame,
	title: str = "Change in Expected Loss by Sector (Waterfall)",
	save_path: Optional[str] = None,
):
	# Assume waterfall_df with columns: sector, delta_el
	vals = waterfall_df.copy()
	vals["delta_el_mn"] = vals["delta_el"] / 1e6

	plt.figure(figsize=(14, 8))
	colors = vals["delta_el_mn"].apply(lambda v: "#D62728" if v >= 0 else "#2CA02C")

	cum = 0
	x_positions = np.arange(len(vals))
	heights = vals["delta_el_mn"].values

	for i, (x, h, color) in enumerate(zip(x_positions, heights, colors)):
		bottom = cum if h >= 0 else cum + h
		plt.bar(x, height=abs(h), bottom=bottom, color=color, edgecolor="black")
		cum += h

	plt.xticks(x_positions, vals["sector"], rotation=45, ha="right")
	plt.ylabel("Change in Expected Loss (EUR millions)")
	plt.title(title)
	plt.axhline(0, color="black", linewidth=1)
	plt.tight_layout()
	if save_path:
		plt.savefig(save_path, dpi=150)
	plt.show() 