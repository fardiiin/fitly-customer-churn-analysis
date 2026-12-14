# Fit.ly Tech | Customer churn analysis and retention strategy

**[Open the analysis notebook](notebook.ipynb)** · [Fardin Islam Mahin](https://fardinmahin.me/) · DataCamp Data Analyst Professional practical exam

Which customers were most likely to have a cancellation flag, and what should Fit.ly’s Product and Customer Support teams test next quarter?

I validated 16 columns across three datasets and combined 918 support tickets and 445 activity events into one record per account. I aggregated tickets and activity separately before joining them so customers with multiple records in both tables would count only once.

## What I found

**114 of 400 accounts (28.5%)** had a cancellation flag. The remaining 286 had a blank status. I treated those as unflagged. Without cancellation dates or confirmed active status, the snapshot cannot establish a monthly churn rate.

| Comparison | Share with a cancellation flag |
| --- | --- |
| Average ticket resolution time among customers who contacted support | Over 12 hours **90.8%** (99/109) vs. 12 hours or less **3.9%** (10/258) |
| Recorded activity | No events **53.9%** (83/154) vs. at least one event **12.6%** (31/246) |
| Subscription plan | Free **41.0%** (43/105) vs. paid **24.1%** (71/295) |

## What I recommended

- Audit slow tickets and pilot earlier escalation. The data cannot establish whether delays preceded cancellation.
- Check event tracking, then test a guided first workout for new customers.
- Track free account closures separately from paid cancellations. Record signup and cancellation dates to measure retention over time.

## Reading and running the notebook

The [notebook](notebook.ipynb) contains my submitted analysis, including the validation checks, six charts, KPI definitions and proposed 12-week plan. Three instruction cells from the exam template are omitted. All code and saved outputs are unchanged.

To rerun it, install the dependencies with `python -m pip install -r requirements.txt`, then run `jupyter lab notebook.ipynb`. Place authorized copies of the following DataCamp files beside the notebook for a local run.

- `da_fitly_account_info.csv`
- `da_fitly_customer_support.csv`
- `da_fitly_user_activity.csv`

The original loader also tries DataCamp’s hosted files if local copies are missing. The raw CSVs are excluded from this repository.
