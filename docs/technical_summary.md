## Technical Summary: Climate Transition Risk ICAAP Stress Test

### Objective
Estimate the impact of a climate transition shock on Expected Loss (EL) for a stylized bank credit portfolio under ICAAP-like assumptions.

### Data
- Synthetic portfolio of ~500 loans: sector, EAD (EUR), PD, LGD, sector CO₂ intensity.
- Sector CO₂ intensity is an approximate absolute measure (tCO₂ per €m revenue) and a normalized index [0, 1] for stress mapping.

### Scenarios
- Baseline: GDP growth +2%, carbon tax €50/ton
- Stressed: GDP growth -1%, carbon tax €100/ton

### Methodology
1. Base credit risk generation
   - PD and LGD sampled via sectoral Beta distributions (bounded, stylized).
   - EAD sampled from a lognormal distribution; clipped to plausible bounds.
2. PD stress mapping
   - Macro effect: PD is scaled by (1 + γ × ΔGDP), with γ = 2.0 and ΔGDP = Baseline - Stressed.
   - Carbon effect: PD is scaled by (1 + κ × ΔTax/100 × SectorSensitivity × EmissionsIndex), with κ = 0.5.
   - Stressed PD = min(max(PD × Macro × Carbon, 0.001), 0.30).
3. Expected Loss
   - EL = PD × LGD × EAD for each loan.
   - Aggregations by sector and total portfolio.
4. Visualization
   - Bar charts compare sector EL Baseline vs Stressed.
   - Waterfall shows sector contributions to EL change.

### Key Assumptions & Rationale
- Sector sensitivities reflect exposure to carbon pricing (e.g., Energy > Utilities > Materials > IT).
- GDP shock increases PDs proportionally; coefficient γ chosen to yield moderate (order-of-magnitude) stress.
- Carbon PD mapping uses normalized intensity and a linear exposure proxy; real models might use firm-level emissions, abatement curves, pass-through, and profitability impacts.
- LGD held constant across scenarios; could be stressed (e.g., collateral values) in advanced setups.

### Limitations
- Stylized, not calibrated to regulatory or internal model standards.
- No correlation or multi-period dynamics; single-period EL approximation.
- No capital metrics (e.g., downturn LGD, ECL under IFRS 9 staging) included.

### Findings (typical, for provided seed)
- Carbon-intensive sectors (Energy, Utilities, Materials, Transportation) show the largest EL increases.
- Portfolio EL rises meaningfully under stress due to both macro and carbon tax channels.
- Waterfall highlights a concentrated contribution from a few high-intensity sectors.

### Reproducibility
- Random seeds fixed; results saved to `data/outputs/` and figures to `reports/figures/` upon running the notebook. 