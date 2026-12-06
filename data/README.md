# Data

The notebooks use one file, `train.csv`, which is **not** stored in this repository.

**Source:** Kaggle, "Store Item Demand Forecasting Challenge" (competition `demand-forecasting-kernels-only`).
It contains daily unit sales for 50 items in 10 stores from 2013-01-01 to 2017-12-31 (913,000 rows; columns `date`, `store`, `item`, `sales`).

**How to get it**
1. Create a free Kaggle account and open https://www.kaggle.com/competitions/demand-forecasting-kernels-only/data
2. Click **Late Submission** (this joins the competition so the files can be downloaded) and accept the rules.
3. Download `train.csv` (or "Download All" and extract it).
4. Place it in this folder, so that the path is `data/train.csv`.

The dataset has no prices or costs. All cost figures in the notebooks (selling price, unit cost, order cost, holding cost, lost-sale cost) are assumptions, stated in each notebook.
