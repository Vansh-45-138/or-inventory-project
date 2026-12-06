# Stocking Decisions Under Demand Uncertainty

*From the newsvendor model to calendar-aware inventory policies on real retail sales*

**Vansh Chandak**, B.Tech Engineering Physics, NIT Calicut (2nd year) | vansh_b251286ep@nitc.ac.in

A self-directed project to learn operations research by doing it. The question: **how much stock should a shop hold when demand is uncertain, and how much sales history does it need to decide?** The project starts from the newsvendor model and its linear-programming form, then tests the textbook assumptions on five years of real daily sales (500 store-item series, six analysed in detail) and ends with calendar-aware inventory policies.

📄 [One-page summary](report/One_Page_Summary.pdf) | 📘 [Full report (7 pages)](report/Stocking_Decisions_Report.pdf)

---

## Key results

**1. Learning from data is fast when demand is stable.** On simulated demand, 15 to 22 observations kept the extra cost under 5%. The error in the order shrinks like 1/√N, the extra cost like 1/N. This matches the worst-case analysis of [Besbes and Mouchtaki (2023)](https://doi.org/10.1287/mnsc.2023.4725), where tens of samples already suffice for moderate accuracy.

![Learning curve](figures/fig05_learning_curve.png)

**2. Real demand follows the calendar.** Weekday and month explain about 73% of daily variation, and days are strongly correlated (the variance of 7-day totals is 3.6 times the independent case). A standard rule therefore over-serves Mondays and under-serves weekends, and a 30-day history beat a 365-day one (92.4% vs 90.3% of the best possible profit). The advantage disappears once the calendar is modelled.

![Service by weekday](figures/fig12_service_by_weekday.png)

**3. A conclusion that was revised.** In a day-by-day shop, a textbook reorder point delivered only about 82% of order cycles without a stockout at a 99.9% target. The first explanation was the calendar. A direct test showed the real cause was the timing of the daily stock check: protecting one extra day closed almost all of the gap and cut the cheapest cost by 18 to 32%.

![Achieved vs target service](figures/fig11_achieved_vs_target_service.png)

**4. Calendar-aware ordering pays.** A calendar rule using only past data recovered 92 to 94% of an in-sample benchmark's gain, and a seasonal reorder point cost about 5% less than a flat one, mostly through lower holding cost, and removed July's stockouts.

![Seasonal vs flat reorder point](figures/fig15_seasonal_vs_flat_reorder_point.png)

More figures are in [`figures/`](figures/).

---

## What is in this repository

| Notebook | What it does |
|---|---|
| [`01_newsvendor_foundations`](notebooks/01_newsvendor_foundations.ipynb) | Newsvendor model and its LP on simulated demand; the LP gives the empirical quantile |
| [`02_real_data_rules`](notebooks/02_real_data_rules.ipynb) | Single-day ordering rules on real 2017 sales (average, normal quantile, empirical quantile, hindsight) |
| [`03_inventory_simulation`](notebooks/03_inventory_simulation.ipynb) | Day-by-day shop with a lead time and reorder points; target vs achieved service |
| [`04a_assumption_tests`](notebooks/04a_assumption_tests.ipynb) | Bell-curve shape, independence and stability tested on 500 series |
| [`04b_policy_variants`](notebooks/04b_policy_variants.ipynb) | Lead times 1, 2, 7; a corrected reorder point; cost sensitivity |
| [`05a_learning_curve`](notebooks/05a_learning_curve.ipynb) | How much history is enough, on simulated and real data |
| [`05b_lp_intuition`](notebooks/05b_lp_intuition.ipynb) | A drawable LP, shadow prices, and why the newsvendor LP returns a quantile |
| [`05c_calendar_rules`](notebooks/05c_calendar_rules.ipynb) | Same-weekday and calendar rules against an oracle; correlation after removing the calendar |
| [`05d_calendar_simulation`](notebooks/05d_calendar_simulation.ipynb) | Seasonal reorder points, history windows and a monthly view in the day-by-day shop |
| [`extras/basic_learning`](extras/basic_learning.ipynb) | Extended exercises: convergence, small-sample gap, discrete demand, value of perfect information |

Other folders: [`reading/`](reading/reading_sheet.md) (a sheet on Besbes and Mouchtaki 2023 and how it relates to these results), [`report/`](report/) (the report and one-page summary), [`figures/`](figures/), [`tools/`](tools/) (scripts to re-run everything and export the figures), [`data/`](data/README.md) (how to get the data).

## How the study was run

- **Predictions first.** Each notebook opens with predictions written before any code is run, and ends with a reflection that grades them. Wrong predictions are kept and explained.
- **Automatic checks.** Every notebook ends with checks (no look-ahead, stock balance, known-answer tests on synthetic data, comparisons with exact formulas). All pass.
- **No look-ahead.** Every decision on a given day uses only earlier data.
- **Assumed costs.** The data contain no prices or costs, so these are assumptions, stated in each notebook and varied in a sensitivity analysis.

## Run it yourself

```
python -m venv .venv
.venv\Scripts\activate          # Windows;  on Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

1. Download `train.csv` as described in [`data/README.md`](data/README.md) and place it in `data/`.
2. Open the notebooks in VS Code or Jupyter (Python 3.12), or run `python tools/run_all_notebooks.py` to execute all of them and print their check results.
3. `python tools/export_figures.py` saves the charts to `figures/`.

## Limitations

Sales are not demand (lost sales are not recorded). Costs are assumptions. Results rest on six series and one test year. The calendar model is additive with no growth term, and its noise estimate uses in-sample residuals, which understate out-of-sample errors. The lead time is fixed and there is one product with no capacity or budget limits.

## Next questions

Safety stock from out-of-sample forecast errors; random lead times; learning from censored sales ([Hssaine and Sinclair](https://doi.org/10.1287/mnsc.2024.09021)); several products sharing a budget; other data sets and years.

## Data and reference

Kaggle, [Store Item Demand Forecasting Challenge](https://www.kaggle.com/c/demand-forecasting-kernels-only). Besbes, O. and Mouchtaki, O. (2023), *How big should your data really be? Data-driven newsvendor: Learning one sample at a time*, Management Science 69(10), 5848-5865.
