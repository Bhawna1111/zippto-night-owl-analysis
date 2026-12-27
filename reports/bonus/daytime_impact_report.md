# Bonus 1 — Daytime Purchasing Behaviour and Cannibalization Analysis

## 1. Objective

Determine whether Night Owl demand represents additional purchasing activity or displacement of existing daytime orders, and evaluate the overall profitability impact.

## 2. Methodology

- Pre-launch period: Weeks 1–8.
- Post-launch period: Weeks 9–16.
- Total customers: 42,000.
- Night Owl customers: 8,968.
- Non-Night Owl customers: 33,032.
- Customers with zero orders were retained.
- Customer-level Welch's t-tests and 95% confidence intervals were used to evaluate randomized promotional effects.

## 3. Daytime Purchasing Behaviour

| Metric | Night Owl | Non-Night Owl |
|---|---:|---:|
| Customers | 8,968 | 33,032 |
| Pre-launch day orders | 30,975 | 112,280 |
| Post-launch day orders | 30,842 | 113,541 |
| Day order growth | -0.43% | +1.12% |
| Total order growth | +94.30% | +1.12% |
| Gross GMV growth | +77.34% | +0.87% |
| Contribution margin growth | -21.63% | +0.79% |

Night Owl customers placed 29,343 nighttime orders while their daytime orders declined by only 133. This suggests limited observed displacement of daytime demand.

However, despite substantial growth in orders and GMV, their total contribution margin declined by approximately INR 6.52 lakh.

![Customer value growth](customer_value_growth.png)

## 4. Randomized Experiment: Daytime Spillover

The free delivery and control groups were compared using all assigned customers, regardless of whether they placed nighttime orders.

| Metric | Treatment effect/user | 95% CI | p-value |
|---|---:|---|---:|
| Day orders | +0.0392 | [-0.0109, 0.0893] | 0.125165 |
| Day GMV | +INR 38.53 | [6.49, 70.56] | 0.018412 |
| Day CM | +INR 7.18 | [1.43, 12.93] | 0.014339 |

There is no statistically significant evidence that free nighttime delivery reduced daytime order frequency.

Daytime GMV and contribution margin show positive effects at the individual 5% significance level. Only daytime contribution margin remains significant under a Bonferroni correction across these three exploratory tests.

## 5. Combined Profitability Impact

| Component | Treatment effect/user |
|---|---:|
| Daytime CM change | +INR 7.18 |
| Nighttime CM | -INR 19.17 |
| Combined CM change | -INR 11.99 |

The estimated daytime benefit offsets approximately 37.47% of the nighttime contribution margin reduction.

| Combined profitability | Effect/user | 95% CI | p-value |
|---|---:|---|---:|
| After allocated fixed costs | -INR 11.99 | [-17.89, -6.08] | 0.000069 |
| Before fixed costs | -INR 5.29 | [-11.27, 0.68] | 0.082560 |

The combined allocated contribution margin impact is statistically significant. Before fixed costs, the estimated impact remains negative but is not statistically significant.

![Profitability effects](daytime_profitability_effects.png)

## 6. Business Recommendation

- Retain Night Owl operations selectively because substantial nighttime demand exists.
- Discontinue blanket free delivery under the current operating model.
- Test targeted incentives, minimum basket thresholds and optimized store coverage.
- Monitor combined daytime and nighttime contribution margin rather than nighttime order growth alone.
- Include daytime spillover effects in future promotional evaluations.

## 7. Limitations

- Night Owl customer segmentation is based on post-launch purchasing behaviour and is subject to selection bias.
- The observational comparison cannot establish the causal effect of launching Night Owl.
- The randomized experiment estimates the effect of free delivery assignment, not the launch itself.
- The eight-week post-launch observation period limits long-term conclusions.
- Shared fixed store costs are allocated across orders, so allocated contribution margin effects should not be interpreted as exact incremental cash costs.
- Statistical tests involving shared cost allocations require cautious interpretation.
- Multiple exploratory comparisons increase the risk of false-positive findings.

## 8. Conclusion

Night Owl demand appears largely additional in the observed data, but additional demand does not automatically translate into higher profitability.

The daytime benefits associated with free delivery do not fully offset its estimated nighttime contribution margin reduction. The findings support restructuring Night Owl rather than pursuing unconditional expansion.

## 9. Reproducibility

Notebook: `notebooks/07_daytime_impact_analysis.ipynb`

Aggregate results, statistical tests, visualizations and validation checks are available in `reports/bonus/`.