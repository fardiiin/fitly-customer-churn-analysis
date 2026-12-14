# Fit.ly | Where should the retention team start?

**[Fardin Islam Mahin](https://fardinmahin.me/) · DataCamp Data Analyst certification project · Python and pandas**

I investigated cancellation patterns at Fit.ly, a fictional fitness platform. My recommendation is to **audit slow support cases before changing the service target**. Among paid accounts that contacted support, 61 of 70 with average resolution times above 12 hours had a cancellation flag. Only 7 of 199 in the faster group did.

![Cancellation flags among support users. Above 12 hours versus at most 12 hours, the shares were 90.8% versus 3.9% across all plans and 87.1% versus 3.5% on paid plans.](reports/support.svg)

**[Read the decision brief](reports/brief.md)** · [Inspect the counts](data/summary.csv) · [Review the Python analysis](src/summarize.py)

## What the figures mean

Of 400 accounts, 114 were marked Y and 286 had a blank status. I counted blanks as unflagged, without assuming those customers were still active. The **28.5%** figure describes this snapshot. Calculating monthly churn would require cancellation dates and a starting population of active subscribers.

| Question | What I found | What I would check next |
| --- | --- | --- |
| Does the plan mix matter? | 43/105 Free accounts (41.0%) and 71/295 paid accounts (24.1%) were flagged. | Separate free account closures from paid subscription losses. |
| Does engagement matter? | 83/154 accounts without recorded events (53.9%) and 31/246 with events (12.6%) were flagged. | Verify tracking coverage and whether events occurred before cancellation. |
| Could inactivity alone explain the support gap? | Even among accounts with recorded activity, 28/36 in the slower group were flagged, compared with 1/185 in the faster group. | Check whether cancellation requests themselves take longer to resolve. |

## How I built the comparison

I summarized 918 tickets and 445 activity events separately before joining them to 400 unique accounts. An account with three tickets and two events would otherwise produce six rows. Each account contributes once to each applicable comparison. The 33 accounts without tickets remain in the plan and activity results.

## Reproduce the results

From the repository root, run `python src/review.py` with Python 3.12. It checks the group totals, prints percentages and rebuilds the chart from the published counts using only the standard library. Each comparison reuses accounts, so summing across comparisons would double-count them.

The assessment files are excluded. To rebuild the counts with authorized local copies, place the three original CSVs in `data/raw/` with the prefix `da_fitly_` and suffixes `account_info.csv`, `customer_support.csv` and `user_activity.csv`. Run these commands in a virtual environment.

```sh
python -m pip install -r requirements.txt
python src/summarize.py
python src/review.py
```

## Project credit

I completed this case study as part of my DataCamp Data Analyst certification work. I used AI assistance for analysis code, verification and presentation. This portfolio edition adds a paid-account comparison and checks how the results change with different time thresholds.
