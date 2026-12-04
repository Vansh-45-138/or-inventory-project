"""Re-run every project notebook from top to bottom, in place, and report whether its checks pass.

Usage (from the project folder, with the virtual environment active):
    python tools/run_all_notebooks.py

What it does: for each notebook, it executes all code cells and saves the fresh outputs back into the file.
Your typed text (predictions, notes, reflections) is not touched. If a notebook raises an error, it is
left unchanged and the error is printed.
"""
import subprocess
import sys
from pathlib import Path

import nbformat

NOTEBOOKS = [
    "01_newsvendor_foundations", "02_real_data_rules", "03_inventory_simulation",
    "04a_assumption_tests", "04b_policy_variants",
    "05a_learning_curve", "05b_lp_intuition", "05c_calendar_rules", "05d_calendar_simulation",
]

root = Path(__file__).resolve().parent.parent
nb_dir = root / "notebooks"


def checks_line(path):
    nb = nbformat.read(path, as_version=4)
    for cell in nb.cells:
        if cell.cell_type != "code":
            continue
        for out in cell.get("outputs", []):
            if out.output_type == "stream" and "checks passed" in out.text:
                return [line for line in out.text.splitlines() if "checks passed" in line][-1].strip()
    return "no check summary found"


all_ok = True
for name in NOTEBOOKS:
    path = nb_dir / f"{name}.ipynb"
    if not path.exists():
        print(f"MISSING  {name}")
        all_ok = False
        continue
    print(f"running  {name} ...", flush=True)
    cmd = [sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace",
           "--ExecutePreprocessor.timeout=900", str(path)]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        all_ok = False
        print(f"FAILED   {name}")
        print("\n".join(result.stderr.strip().splitlines()[-12:]))
    else:
        line = checks_line(path)
        ok = line.split(" of ")[0] == line.split(" of ")[1].split(" ")[0] if " of " in line else False
        all_ok = all_ok and ok
        print(f"{'ok      ' if ok else 'CHECK?  '} {name}: {line}")

print("\nAll notebooks ran and all checks passed." if all_ok else "\nSomething needs attention (see above).")
