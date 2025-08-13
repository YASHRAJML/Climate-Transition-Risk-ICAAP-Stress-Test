import sys
from pathlib import Path

import pandas as pd

# Resolve project root
CWD = Path.cwd()
CANDIDATES = [CWD, CWD.parent, (CWD / '..').resolve()]
PROJECT_ROOT = None
for cand in CANDIDATES:
	if (cand / 'src').exists():
		PROJECT_ROOT = cand
		break
if PROJECT_ROOT is None:
	PROJECT_ROOT = CWD

# Ensure src on path
SRC_DIR = PROJECT_ROOT / 'src'
if str(SRC_DIR) not in sys.path:
	sys.path.append(str(SRC_DIR))

from data_generation import generate_synthetic_portfolio
from scenarios import BASELINE, STRESSED, adjust_pd_for_stress
from risk_calculations import compute_expected_loss, aggregate_el_by_sector, prepare_waterfall
from visualization import plot_sector_el_bars, plot_waterfall

OUTPUT_DIR = PROJECT_ROOT / 'data' / 'outputs'
FIG_DIR = PROJECT_ROOT / 'reports' / 'figures'
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)


def run_pipeline(num_loans: int = 500, random_state: int = 42) -> None:
	portfolio_df = generate_synthetic_portfolio(num_loans=num_loans, random_state=random_state)
	portfolio_df['pd_stressed'] = adjust_pd_for_stress(portfolio_df, baseline=BASELINE, stressed=STRESSED)

	portfolio_df['el_baseline'] = compute_expected_loss(portfolio_df, 'pd', 'lgd', 'ead')
	portfolio_df['el_stressed'] = compute_expected_loss(portfolio_df, 'pd_stressed', 'lgd', 'ead')

	sector_el_baseline = aggregate_el_by_sector(portfolio_df[['sector', 'el_baseline']], el_col='el_baseline')
	sector_el_stressed = aggregate_el_by_sector(portfolio_df[['sector', 'el_stressed']], el_col='el_stressed')

	waterfall_df = prepare_waterfall(sector_el_baseline, sector_el_stressed)

	# Save outputs
	(portfolio_df).to_csv(OUTPUT_DIR / 'portfolio_with_el.csv', index=False)
	sector_el_baseline.to_csv(OUTPUT_DIR / 'sector_el_baseline.csv', index=False)
	sector_el_stressed.to_csv(OUTPUT_DIR / 'sector_el_stressed.csv', index=False)
	waterfall_df.to_csv(OUTPUT_DIR / 'waterfall_sector_el_change.csv', index=False)

	# Plots
	plot_sector_el_bars(
		baseline_by_sector=sector_el_baseline,
		stressed_by_sector=sector_el_stressed,
		title='Expected Loss by Sector (Baseline vs Stressed)',
		save_path=str(FIG_DIR / 'sector_el_baseline_vs_stressed.png'),
	)
	plot_waterfall(
		waterfall_df=waterfall_df,
		title='Change in Expected Loss by Sector (Waterfall)',
		save_path=str(FIG_DIR / 'waterfall_el_change.png'),
	)

	print('Pipeline complete.')
	print('Saved CSVs to:', OUTPUT_DIR)
	print('Saved figures to:', FIG_DIR)


if __name__ == '__main__':
	run_pipeline() 