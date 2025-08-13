import numpy as np
import pandas as pd
from typing import Dict, List, Tuple


def get_sectors() -> List[str]:
	return [
		"Energy",
		"Utilities",
		"Materials",
		"Industrials",
		"Transportation",
		"Consumer Discretionary",
		"Consumer Staples",
		"Real Estate",
		"Financials",
		"Information Technology",
		"Health Care",
	]


def sector_emissions_intensity_abs() -> Dict[str, float]:
	"""Approximate sector CO2 intensity in tCO2 per €m revenue (stylized)."""
	return {
		"Energy": 400.0,
		"Utilities": 300.0,
		"Materials": 250.0,
		"Industrials": 180.0,
		"Transportation": 200.0,
		"Consumer Discretionary": 120.0,
		"Consumer Staples": 100.0,
		"Real Estate": 80.0,
		"Financials": 20.0,
		"Information Technology": 10.0,
		"Health Care": 30.0,
	}


def sector_mix_weights() -> Dict[str, float]:
	"""Portfolio sector weights (sum ~= 1)."""
	return {
		"Energy": 0.08,
		"Utilities": 0.08,
		"Materials": 0.08,
		"Industrials": 0.14,
		"Transportation": 0.10,
		"Consumer Discretionary": 0.10,
		"Consumer Staples": 0.07,
		"Real Estate": 0.08,
		"Financials": 0.12,
		"Information Technology": 0.08,
		"Health Care": 0.07,
	}


def _sample_sectors(num_loans: int, rng: np.random.Generator) -> np.ndarray:
	sectors = get_sectors()
	weights = np.array([sector_mix_weights()[s] for s in sectors], dtype=float)
	weights = weights / weights.sum()
	return rng.choice(sectors, size=num_loans, p=weights)


def _sample_ead(num_loans: int, rng: np.random.Generator) -> np.ndarray:
	"""Exposure at Default (EAD) in EUR, skewed distribution."""
	# Lognormal with bounds ~€0.1m to ~€25m
	mu, sigma = 14.0, 1.0  # log-space parameters for EUR scale
	ead = rng.lognormal(mean=mu, sigma=sigma, size=num_loans)
	# Clip to a plausible range
	ead = np.clip(ead, 1e5, 2.5e7)
	return ead


def _sample_pd_by_sector(sector: str, rng: np.random.Generator) -> float:
	"""Base PD by sector using Beta distributions (stylized). Returns 0..1."""
	params = {
		"Energy": (2.0, 40.0),
		"Utilities": (1.8, 45.0),
		"Materials": (2.2, 38.0),
		"Industrials": (2.0, 42.0),
		"Transportation": (2.0, 38.0),
		"Consumer Discretionary": (2.5, 45.0),
		"Consumer Staples": (2.8, 55.0),
		"Real Estate": (2.2, 40.0),
		"Financials": (1.8, 55.0),
		"Information Technology": (1.6, 60.0),
		"Health Care": (1.9, 58.0),
	}
	alpha, beta = params.get(sector, (2.0, 50.0))
	pd_val = rng.beta(alpha, beta)
	return float(np.clip(pd_val, 0.002, 0.20))


def _sample_lgd_by_sector(sector: str, rng: np.random.Generator) -> float:
	"""LGD by sector using Beta distributions (stylized). Returns 0..1."""
	params = {
		"Energy": (2.0, 3.0),
		"Utilities": (1.8, 3.5),
		"Materials": (2.0, 3.0),
		"Industrials": (2.2, 3.2),
		"Transportation": (2.0, 2.8),
		"Consumer Discretionary": (2.5, 3.0),
		"Consumer Staples": (2.8, 3.5),
		"Real Estate": (2.0, 2.5),
		"Financials": (2.5, 4.0),
		"Information Technology": (3.0, 5.0),
		"Health Care": (2.8, 4.5),
	}
	alpha, beta = params.get(sector, (2.2, 3.3))
	lgd_val = rng.beta(alpha, beta)
	return float(np.clip(lgd_val, 0.15, 0.75))


def generate_synthetic_portfolio(num_loans: int = 500, random_state: int = 42) -> pd.DataFrame:
	"""
	Generate a synthetic credit portfolio with sector, EAD, PD, LGD, and CO2 intensity.
	EAD is in EUR. PD and LGD are in 0..1. Emissions intensity is absolute and normalized.
	"""
	rng = np.random.default_rng(seed=random_state)
	sectors = _sample_sectors(num_loans, rng)
	ead = _sample_ead(num_loans, rng)
	pd_vals = np.array([_sample_pd_by_sector(s, rng) for s in sectors])
	lgd_vals = np.array([_sample_lgd_by_sector(s, rng) for s in sectors])

	sector_to_abs = sector_emissions_intensity_abs()
	emissions_abs = np.array([sector_to_abs.get(s, 100.0) for s in sectors], dtype=float)
	min_abs, max_abs = emissions_abs.min(), emissions_abs.max()
	emissions_norm = (emissions_abs - min_abs) / (max_abs - min_abs + 1e-9)

	df = pd.DataFrame({
		"loan_id": np.arange(1, num_loans + 1, dtype=int),
		"sector": sectors,
		"ead": ead,
		"pd": pd_vals,
		"lgd": lgd_vals,
		"emissions_intensity": emissions_abs,
		"emissions_intensity_normalized": emissions_norm,
	})
	return df 