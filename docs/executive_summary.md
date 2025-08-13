# Executive Summary: Climate Transition Risk Stress Test

This analysis estimates how a transition to a lower‑carbon economy could affect a bank’s credit losses, using a simplified stress test.

What we did
- Built a synthetic portfolio of ~500 corporate loans across common sectors (e.g., Energy, Utilities, Industrials).
- Assessed two macroeconomic scenarios:
  - Baseline: steady growth (+2% GDP), moderate carbon tax (€50/ton)
  - Stressed: mild recession (−1% GDP), higher carbon tax (€100/ton)
- Increased default risk (PD) more for sectors that are carbon‑intensive and sensitive to carbon costs.
- Calculated Expected Loss (EL = PD × LGD × EAD) for each loan and aggregated by sector.
- Visualized results with clear bar charts and a waterfall showing where losses rise most.

What we found
- Losses rise under the stressed scenario, driven by both the weaker economy and the higher carbon tax.
- Carbon‑intensive sectors (Energy, Utilities, Materials, Transportation) contribute the most to the increase in expected losses.
- More efficient sectors (IT, Financials, Health Care) see smaller changes.

How to use this
- Provides a transparent, reproducible framework to explore climate transition risk.
- Can be extended to include additional channels (e.g., revenue impacts, pass‑through of carbon costs, stressed LGD, staging) and real bank data.

Caveats
- The model is illustrative and not calibrated to regulatory or internal standards.
- Results depend on stylized assumptions about sector sensitivity and macro relationships.

Next steps
- Replace synthetic data with internal exposure and emissions data.
- Calibrate sensitivity parameters to empirical evidence or supervisory guidance.
- Expand to multi‑period scenarios and capital metrics (e.g., economic capital, IFRS 9 ECL). 