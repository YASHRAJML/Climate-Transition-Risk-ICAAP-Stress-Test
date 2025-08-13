# Climate Transition Risk ICAAP Stress Test (Python)

A portfolio-ready Python project that simulates and analyzes the impact of climate transition risk on a bank's credit portfolio in an ICAAP-style stress test.

## Features
- Synthetic dataset of ~500 loans with sector, EAD, PD, LGD, and CO₂ intensity
- Two macro scenarios (Baseline, Stressed) with GDP growth and carbon tax
- Sector-specific carbon sensitivity factors adjusting PD in stress
- Expected Loss computation (PD × LGD × EAD) baseline vs stressed
- Aggregations by sector and portfolio
- Visualizations: sector bars and waterfall loss bridge
- Deliverables: Jupyter Notebook, technical summary, executive summary

## Project Structure
- `notebooks/Climate_Transition_Risk_ICAAP.ipynb`: Main analysis notebook
- `src/`: Reusable code modules
  - `data_generation.py`: Synthetic portfolio generator
  - `scenarios.py`: Scenario definitions and PD adjustment logic
  - `risk_calculations.py`: Expected loss and aggregations
  - `visualization.py`: Plotting utilities
- `data/outputs/`: CSV outputs
- `reports/figures/`: Saved charts
- `docs/`: Technical and executive summaries, interview prep

## Quickstart
1. Create a virtual environment (optional but recommended)
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start Jupyter and open the notebook:
   ```bash
   jupyter lab
   # or: jupyter notebook
   ```
4. Run all cells in `notebooks/Climate_Transition_Risk_ICAAP.ipynb`.

Outputs will be written to `data/outputs/` and figures to `reports/figures/`.

## Notes
- All randomness is seeded for reproducibility.
- This demo uses stylized assumptions for clarity; calibrate to internal models as needed. 