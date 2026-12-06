"""Save the charts that the notebooks already contain as PNG files in the 'figures' folder.

Usage (from the project folder):
    python tools/export_figures.py

The notebooks must have been run first (python tools/run_all_notebooks.py), because the charts are
read from the outputs stored inside the notebooks. Nothing is recomputed here.
"""
import base64
from pathlib import Path

import nbformat

# (notebook, n-th chart of that notebook, starting at 0) -> file name
FIGURES = [
    ("01_newsvendor_foundations", 0, "fig01_expected_profit_curves.png"),
    ("02_real_data_rules", 0, "fig02_rules_profit_and_service.png"),
    ("03_inventory_simulation", 0, "fig03_stock_and_reorder_point.png"),
    ("03_inventory_simulation", 1, "fig04_target_vs_achieved_original_policy.png"),
    ("05a_learning_curve", 0, "fig05_learning_curve.png"),
    ("05a_learning_curve", 1, "fig06_history_window_real_data.png"),
    ("04a_assumption_tests", 2, "fig07_calendar_profiles.png"),
    ("04a_assumption_tests", 1, "fig08_autocorrelation_and_variance_ratio.png"),
    ("04a_assumption_tests", 3, "fig09_calendar_oracle_gain.png"),
    ("04b_policy_variants", 0, "fig10_cost_vs_achieved_service.png"),
    ("04b_policy_variants", 1, "fig11_achieved_vs_target_service.png"),
    ("05c_calendar_rules", 0, "fig12_service_by_weekday.png"),
    ("05c_calendar_rules", 1, "fig13_window_length_after_calendar.png"),
    ("05c_calendar_rules", 2, "fig14_correlation_after_removing_calendar.png"),
    ("05d_calendar_simulation", 0, "fig15_seasonal_vs_flat_reorder_point.png"),
    ("05d_calendar_simulation", 2, "fig16_monthly_lost_sales.png"),
    ("05b_lp_intuition", 0, "fig17_lp_product_mix.png"),
]

root = Path(__file__).resolve().parent.parent
out_dir = root / "figures"
out_dir.mkdir(exist_ok=True)

cache = {}
for notebook, index, filename in FIGURES:
    if notebook not in cache:
        nb = nbformat.read(root / "notebooks" / f"{notebook}.ipynb", as_version=4)
        images = []
        for cell in nb.cells:
            if cell.cell_type != "code":
                continue
            for out in cell.get("outputs", []):
                if out.output_type == "display_data" and "image/png" in out.data:
                    images.append(out.data["image/png"])
        cache[notebook] = images
    images = cache[notebook]
    if index >= len(images):
        print(f"MISSING  {filename}  (run the notebook first: {notebook})")
        continue
    (out_dir / filename).write_bytes(base64.b64decode(images[index]))
    print(f"saved    figures/{filename}")
print("\nDone.")
