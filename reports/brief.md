# Fit.ly retention decision brief

**Recommendation for Support Operations and Product**  
Review the cases behind the long resolution times first. If the team finds avoidable delays, pilot earlier escalation for paid customers.

## Why investigate support first?

Of 367 customers who contacted support, 109 averaged more than 12 hours per ticket. Those 109 customers accounted for 99 of the 109 cancellation flags among support users. The pattern remains visible when comparing customers with similar recorded activity.

| Recorded activity | Average ≤12 hours | Average >12 hours |
| --- | ---: | ---: |
| At least one event | 1/185 (0.5%) | 28/36 (77.8%) |
| No events | 9/73 (12.3%) | 71/73 (97.3%) |

Each cell shows flagged accounts divided by accounts in that group. Activity includes interactions such as reading an article, so it cannot establish whether someone exercised regularly.

## Is 12 hours a useful target?

I repeated the comparison using three cutoffs on the same 367 accounts.

| Cutoff | At or below cutoff | Above cutoff |
| --- | ---: | ---: |
| 8 hours | 1/194 (0.5%) | 108/173 (62.4%) |
| 12 hours | 10/258 (3.9%) | 99/109 (90.8%) |
| 16 hours | 30/288 (10.4%) | 79/79 (100%) |

The direction holds, but the highest group shrinks as the cutoff rises. All 79 accounts above 16 hours were flagged. That unusually clean split warrants checking how the case data was constructed and when the tickets occurred. A cancellation request might open a long support case. A complex issue could also increase both resolution time and the likelihood of leaving.

An account average is only available after tickets close. It cannot tell an agent when to escalate an open ticket.

## What to test

1. **Fix the timeline.** Capture paid subscription start and end dates, cancellation requests, ticket creation and closure times, and event tracking coverage. Distinguish unresolved statuses from confirmed active accounts.
2. **Pilot escalation.** Randomly assign eligible paid accounts with open cases to earlier escalation or usual service. Exclude existing cancellation requests before assignment. Compare 30-day cancellation shares by assigned group and monitor repeat contacts and workload.
3. **Test onboarding separately.** Once logging is reliable, compare a guided first workout with the existing flow. Track first-week workout completion and subsequent paid cancellations.

For monthly reporting, start with paid subscriptions active at the beginning of the month. Divide cancellations from that same group during the month by its starting size. The snapshot cannot establish this baseline or estimate savings from the pilot.

[Project overview](../README.md) · [Underlying group counts](../data/summary.csv)
