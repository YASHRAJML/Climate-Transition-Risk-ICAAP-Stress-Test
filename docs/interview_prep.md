# Climate Transition Risk: Concepts and Interview Prep

## Core Concepts
- **EAD (Exposure at Default)**: Outstanding exposure when a borrower defaults.
- **PD (Probability of Default)**: Likelihood a borrower defaults over a horizon (often 1 year).
- **LGD (Loss Given Default)**: Fraction of exposure lost if default occurs, after recoveries.
- **Expected Loss (EL)**: EL = PD × LGD × EAD.
- **Stress Testing (ICAAP)**: Assess resilience of capital to severe but plausible scenarios; includes risk identification, scenario design, model mapping, aggregation, and governance.
- **Transition Risk**: Financial risk from policy, technology, and market shifts as the economy decarbonizes (e.g., carbon taxes, bans, rapid electrification).
- **Carbon Tax**: Price per ton of CO₂; increases operating costs for emitters. Effects depend on emissions intensity, pricing power, and abatement options.

## Modeling Approach (This Project)
1. Generate synthetic portfolio with sector, EAD, PD, LGD, and CO₂ intensity.
2. Define Baseline vs Stressed macro scenarios (GDP growth, carbon tax).
3. Adjust PDs under stress with macro and carbon channels using sector sensitivity and emissions intensity.
4. Compute EL and aggregate by sector and portfolio.
5. Visualize baseline vs stressed and a waterfall of changes.

## Assumptions to Explain in Interviews
- Why linear PD scaling with GDP? Simplicity and interpretability; can be replaced by macro‑PD elasticities or econometric models.
- Why sector sensitivity for carbon? Proxy for exposure to carbon costs in absence of firm‑level data.
- Why constant LGD? Focus on transition risk in PDs; LGD stress can be layered in later.
- Why normalized emissions intensity? To avoid scale dependence and aid cross‑sector comparison.

## Extensions Worth Mentioning
- Multi‑period paths, migration/staging (IFRS 9), and discounting.
- Stressed LGD via collateral values and recovery rates.
- Granular carbon pathways (abatement curves, pass‑through, technology adoption).
- Correlation structures (copulas), concentration and name‑specific overlays.
- Capital metrics: economic capital, regulatory capital (IRB), and management buffers.

## Common Interview Questions (with concise points)
- **Explain EL and how it changes under stress.**
  - EL = PD × LGD × EAD; under stress PD rises (macro + carbon), LGD may also rise; EAD can change due to drawdowns.
- **How would you calibrate PD uplift to GDP?**
  - Use historical default data vs macro variables; estimate elasticities; stress mapping validated via backtesting.
- **How do carbon taxes impact credit risk?**
  - Increase operating costs; margin compression; refinancing risk; heterogeneous by sector and abatement options.
- **What are key limitations of a sector‑only approach?**
  - Ignores firm heterogeneity; supply chain effects; adaptation; geographic policy differences.
- **How to validate the model?**
  - Sensitivity analysis, benchmarking vs external studies, challenger models, expert review, outcomes analysis.
- **What data would you need in production?**
  - Borrower‑level financials, emissions (Scope 1–3), collateral, covenants, sector/region, historical defaults.

## Practical Tips
- Communicate assumptions clearly; separate structure vs calibration.
- Show reproducibility (seeded randomness) and traceability (saved outputs).
- Include readable visuals and sector breakdowns for stakeholder discussion.
- Be ready to walk through the code modules and how to extend them. 