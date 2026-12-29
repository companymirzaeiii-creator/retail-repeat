# Which customers came back within 90 days?

Of 3,317 known customers who purchased before September 2011, **56.2% bought again** in the next 90 days. Even among recent buyers, purchase frequency separated groups with very different repeat rates.

![Repeat purchase rates by recency and frequency](results.png)

| Last purchase before September 1 | One purchase day | 2–3 days | 4+ days |
|---|---:|---:|---:|
| 1–30 days | 70/153 | 166/257 | 447/502 |
| 31–90 days | 130/304 | 276/450 | 221/257 |
| 91+ days | 331/970 | 185/364 | 38/60 |

## Cohort definition

The UK Online Retail file contains 541,909 invoice lines. Requiring an identified customer, positive quantity and price, and a non-cancellation invoice leaves 397,884 lines. Counting distinct purchase dates keeps multiple line items from inflating frequency.

History runs from December 1, 2010 through August 31, 2011. Outcomes cover September 1 through November 29, inclusive. The analysis assigns groups before observing outcomes. Only aggregate counts and rates are published.

Among recent buyers, 45.8% of single-day shoppers returned versus 89.0% of those with four or more purchase days. A randomized retention experiment among the first group could test whether outreach helps. Customer tenure and holiday seasonality may affect the observed difference. Returns and refunds are excluded, so repurchase alone says little about profitability.

## Reproduce

[Source dataset on Kaggle](https://www.kaggle.com/datasets/tunguz/online-retail). The first run downloads the public archive and checks its SHA-256 digest against the analyzed snapshot. Raw data stays local. Run from the repository root in a fresh Python 3.13 environment.

    python -m pip install -r requirements.txt
    python analysis.py

The script checks its assumptions and regenerates [the results table](results.csv) and chart. The archive digest is in [dataset.py](dataset.py).
