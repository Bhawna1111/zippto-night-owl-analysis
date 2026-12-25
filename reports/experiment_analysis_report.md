# M4 — A/B Testing and Experiment Analysis

## 1. Objective

Evaluate whether free nighttime delivery improves customer acquisition, order frequency, average order value and contribution margin, and determine whether its impact is sustainable.

## 2. Experiment Design

- Randomization unit: Customer
- Control group: Standard ₹25 nighttime delivery fee
- Treatment group: Free nighttime delivery
- Experiment period: 28 September–22 November 2026
- Duration: Eight weeks (weeks 9–16)
- Total assigned customers: 42,000
- Significance level: 5%
- Confidence level: 95%
- Analysis approach: Intent-to-Treat (ITT)

All assigned customers were included, including customers who placed no nighttime orders.

## 3. Randomization and Baseline Validation

| Validation metric | Result |
|---|---:|
| Control customers | 20,902 |
| Treatment customers | 21,098 |
| Duplicate assignments | 0 |
| Missing assignments | 0 |
| Incorrect assignment dates | 0 |
| Sample ratio mismatch p-value | 0.338879 |
| City balance p-value | 0.492489 |

No significant sample ratio mismatch or city imbalance was detected.

### Historical Customer Behaviour

| Metric | Control | Treatment | P-value |
|---|---:|---:|---:|
| Pre-launch orders/user | 3.4141 | 3.4076 | 0.825681 |
| Pre-launch GMV/user | ₹1,972.91 | ₹1,961.78 | 0.533723 |
| Pre-launch active rate | 85.77% | 86.82% | 0.001728 |

Although historical activity showed a statistically significant difference, its standardized mean difference was only 0.0306, indicating a small practical imbalance.

Regression adjustment was subsequently performed to assess the robustness of the experiment findings.

## 4. Experiment Performance

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned customers | 20,902 | 21,098 |
| Converted customers | 4,426 | 4,542 |
| Repeat customers | 3,685 | 4,002 |
| Conversion rate | 21.18% | 21.53% |
| Total night orders | 13,589 | 15,754 |
| Orders per assigned user | 0.6501 | 0.7467 |
| Gross GMV | ₹64,48,561.05 | ₹74,91,593.21 |
| Average order value | ₹474.54 | ₹475.54 |
| Delivery fee/order | ₹25.00 | ₹0.00 |
| Total contribution margin | −₹1,12,991.48 | −₹5,18,521.94 |
| CM/order | −₹8.31 | −₹32.91 |
| CM/assigned user | −₹5.41 | −₹24.58 |
| CM before fixed costs/user | ₹40.30 | ₹27.82 |

Free delivery increased order frequency by 14.85% and gross GMV per assigned customer by 15.10%. However, it reduced contribution margin before fixed costs per assigned customer by 30.96%.

## 5. Statistical Significance and Confidence Intervals

The analysis used:

- Two-proportion Z-test for conversion.
- Welch's t-test for customer-level outcomes.
- Customer-level delta method for ratio metrics.
- Robust regression adjustment for baseline sensitivity.

All treatment effects represent treatment minus control.

| Metric | Effect | 95% Confidence Interval | P-value |
|---|---:|---:|---:|
| Conversion rate | +0.3531 pp | −0.4307 to +1.1369 pp | 0.3773 |
| Orders/user | +0.0966 | +0.0670 to +0.1262 | <0.001 |
| GMV/user | +₹46.57 | ₹32.03 to ₹61.11 | <0.001 |
| AOV | +₹0.99 | −₹4.21 to ₹6.19 | 0.7081 |
| CM/user | −₹19.17 | −₹20.50 to −₹17.84 | <0.001 |
| CM/order | −₹24.60 | −₹26.17 to −₹23.03 | <0.001 |
| CM before fixed costs/user | −₹12.48 | −₹14.16 to −₹10.80 | <0.001 |
| CM before fixed costs/order | −₹24.73 | −₹25.87 to −₹23.59 | <0.001 |
| Refund-adjusted CM/user | −₹19.43 | −₹20.81 to −₹18.05 | <0.001 |
| Refund-adjusted CM/order | −₹24.57 | −₹26.15 to −₹22.99 | <0.001 |

Eight of the ten tested metrics were statistically significant at the individual 5% significance level.

There was no statistically significant improvement in conversion or average order value.

## 6. Baseline-Adjusted Sensitivity Analysis

Regression adjustment controlled for pre-launch order frequency, GMV, activity status and customer city using HC1 robust standard errors.

| Metric | Unadjusted Effect | Adjusted Effect |
|---|---:|---:|
| Conversion rate | +0.3531 pp | +0.3448 pp |
| Orders/user | +0.096577 | +0.096572 |
| GMV/user | +₹46.57 | +₹46.51 |
| CM/user | −₹19.17 | −₹19.41 |
| CM before fixed costs/user | −₹12.48 | −₹12.50 |

All five adjusted outcomes retained their original statistical conclusions. The observed baseline imbalance did not materially change the findings.

## 7. Novelty Effect

Weekly treatment lift declined substantially throughout the experiment.

| Week | Order Frequency Lift |
|---|---:|
| 9 | +36.57% |
| 10 | +27.19% |
| 11 | +12.05% |
| 12 | +14.42% |
| 13 | +10.19% |
| 14 | +12.51% |
| 15 | +7.47% |
| 16 | −0.03% |

### Early versus Late Performance

| Metric | Weeks 9–12 | Weeks 13–16 |
|---|---:|---:|
| Control orders/user | 0.322409 | 0.327720 |
| Treatment orders/user | 0.394540 | 0.352166 |
| Absolute treatment effect | 0.072130 | 0.024446 |

The absolute treatment effect declined by approximately 66.1%.

A customer-level early-versus-late comparison produced:

- Change in treatment effect: −0.047684
- 95% confidence interval: −0.063706 to −0.031663
- P-value: <0.001

The results provide statistically significant evidence of a weakening treatment effect, consistent with novelty decay.

By week 16, the treatment and control groups generated almost identical orders per assigned customer, while the treatment group continued to experience substantially worse contribution margin per order.

## 8. Financial Interpretation

The free-delivery group accounted for approximately 82.1% of observed nighttime contribution losses under the allocated-cost model.

The deterioration persisted when fixed store costs were excluded and when refunds were incorporated through sensitivity analysis.

The additional order volume was insufficient to compensate for lost delivery fee revenue and additional variable costs.

## 9. Business Recommendation

Discontinue blanket free nighttime delivery rather than expand the existing promotion.

Consider testing alternative strategies:

- Minimum basket value requirements for free delivery.
- Targeted customer promotions.
- Limited-duration introductory offers.
- City-specific delivery pricing.
- Contribution-margin-based promotion eligibility.

Future experiments should prioritize incremental contribution margin per assigned customer alongside conversion and order frequency.

## 10. Limitations

- The experiment covers only eight post-launch weeks.
- Declining treatment effectiveness is consistent with novelty decay but does not establish its precise cause.
- The early-versus-late comparison uses two equal four-week periods selected for analysis.
- Individual confidence intervals are not adjusted for multiple testing.
- AOV comparisons reflect observed purchases under each treatment rather than identical customer baskets.
- Shared fixed-cost allocation introduces dependencies that customer-level statistical tests may not fully capture.
- Contribution margin before fixed costs is more informative for incremental promotion economics when the store footprint remains unchanged.
- Refund-adjusted margins use the sensitivity assumption documented in M2.
- Nighttime results alone do not establish the overall effect on daytime purchasing or long-term customer value.
- Extremely small p-values may underflow numerically and are reported using thresholds rather than as exactly zero.

## 11. Validation and Reproducibility

All 15 implemented validation checks passed.

The complete analysis is reproducible using:

`notebooks/05_experiment_analysis.ipynb`

Aggregate experiment results, statistical tests, validation checks and weekly performance data are available in:

`reports/experiment/`

Customer-level processed data remains excluded from the public repository.