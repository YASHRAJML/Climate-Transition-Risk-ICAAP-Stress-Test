from typing import Tuple
import numpy as np
import pandas as pd


def compute_expected_loss(df: pd.DataFrame, pd_col: str = "pd", lgd_col: str = "lgd", ead_col: str = "ead") -> pd.Series:
	"""Compute EL = PD × LGD × EAD (in currency units)."""
	pd_vals = df[pd_col].astype(float)
	lgd_vals = df[lgd_col].astype(float)
	ead_vals = df[ead_col].astype(float)
	return pd_vals * lgd_vals * ead_vals


def aggregate_el_by_sector(df: pd.DataFrame, el_col: str) -> pd.DataFrame:
	"""Aggregate expected loss by sector."""
	agg = (
		df.groupby("sector", as_index=False)[el_col]
		.sum()
		.rename(columns={el_col: "expected_loss"})
		.sort_values("expected_loss", ascending=False)
	)
	return agg


def prepare_waterfall(baseline_sector: pd.DataFrame, stressed_sector: pd.DataFrame) -> pd.DataFrame:
	"""Return DataFrame with sector-level change for a waterfall plot."""
	b = baseline_sector.set_index("sector")["expected_loss"]
	s = stressed_sector.set_index("sector")["expected_loss"]
	all_sectors = sorted(set(b.index).union(set(s.index)))
	diff = (s.reindex(all_sectors).fillna(0.0) - b.reindex(all_sectors).fillna(0.0))
	wf = diff.reset_index()
	wf.columns = ["sector", "delta_el"]
	wf = wf.sort_values("delta_el", ascending=False).reset_index(drop=True)
	return wf 