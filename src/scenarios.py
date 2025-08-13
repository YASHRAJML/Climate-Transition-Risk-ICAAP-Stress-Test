from typing import Dict
import numpy as np
import pandas as pd

# Scenario definitions
BASELINE: Dict[str, float] = {
	"name": "Baseline",
	"gdp_growth": 0.02,
	"carbon_tax_eur_per_ton": 50.0,
}

STRESSED: Dict[str, float] = {
	"name": "Stressed",
	"gdp_growth": -0.01,
	"carbon_tax_eur_per_ton": 100.0,
}

# Sector-specific carbon sensitivity multipliers (stylized)
SECTOR_CARBON_SENSITIVITY: Dict[str, float] = {
	"Energy": 1.50,
	"Utilities": 1.20,
	"Materials": 1.10,
	"Industrials": 1.00,
	"Transportation": 1.10,
	"Consumer Discretionary": 0.70,
	"Consumer Staples": 0.50,
	"Real Estate": 0.60,
	"Financials": 0.30,
	"Information Technology": 0.20,
	"Health Care": 0.20,
}

# Global sensitivities
MACRO_PD_SENSITIVITY: float = 2.0  # PD multiplier per 1% GDP growth delta
CARBON_PD_SENSITIVITY: float = 0.5  # Scales carbon tax effect (stylized)


def adjust_pd_for_stress(
	df: pd.DataFrame,
	baseline: Dict[str, float] = BASELINE,
	stressed: Dict[str, float] = STRESSED,
	pd_col: str = "pd",
) -> pd.Series:
	"""Return stressed PDs after macro and carbon adjustments, clipped to [0.001, 0.30]."""
	gdp_delta = float(baseline["gdp_growth"] - stressed["gdp_growth"])  # e.g., 0.03
	pd_macro_multiplier = 1.0 + MACRO_PD_SENSITIVITY * gdp_delta

	delta_tax = float(stressed["carbon_tax_eur_per_ton"] - baseline["carbon_tax_eur_per_ton"])  # e.g., 50
	sector_mult = df["sector"].map(SECTOR_CARBON_SENSITIVITY).fillna(0.5).astype(float)
	norm_intensity = df["emissions_intensity_normalized"].astype(float)
	pd_carbon_multiplier = 1.0 + CARBON_PD_SENSITIVITY * (delta_tax / 100.0) * sector_mult * norm_intensity

	pd_stressed = df[pd_col].astype(float) * pd_macro_multiplier * pd_carbon_multiplier
	return pd_stressed.clip(lower=0.001, upper=0.30) 