# B2 — Four-Week Demand and Profitability Forecast

## 1. Objective

Forecast nighttime demand and financial performance for the four weeks following the observed dataset and evaluate alternative operating strategies for Zippto Night Owl.

**Forecast period:** 23 November–20 December 2026 (Weeks 17–20).

## 2. Forecasting Methodology

Eight weeks of post-launch nighttime order history were used to compare three forecasting methods through rolling-origin backtesting.

| Model | MAE | RMSE | MAPE |
|---|---:|---:|---:|
| Naive | 55.00 | 63.30 | 1.53% |
| Moving Average | 89.12 | 120.57 | 2.51% |
| Linear Trend | 118.14 | 134.10 | 3.29% |

The Naive model was selected because it achieved the lowest prediction error across all three metrics. Recent demand stabilization makes it a reasonable short-term forecasting baseline.

## 3. Demand Forecast

| Week | Period | Forecast Orders |
|---|---|---:|
| 17 | Nov 23–29 | 3,538 |
| 18 | Nov 30–Dec 6 | 3,538 |
| 19 | Dec 7–13 | 3,538 |
| 20 | Dec 14–20 | 3,538 |
| **Total** | **Four weeks** | **14,152** |

![Demand Forecast](demand_forecast.png)

## 4. Baseline Financial Forecast

Financial assumptions were estimated using the latest four historical weeks.

| Metric | Four-Week Forecast |
|---|---:|
| Total orders | 14,152 |
| Gross GMV | INR 6,735,161.41 |
| Net GMV | INR 6,553,665.33 |
| Net revenue | INR 1,617,597.33 |
| Variable costs | INR 919,880.00 |
| Fixed store costs | INR 1,030,400.00 |
| Contribution margin | -INR 332,682.67 |
| Contribution margin per order | -INR 23.51 |

The current operating model requires 5,225 weekly orders to break even, representing a 47.68% increase over forecast demand.

## 5. Alternative Business Strategies

Three operating scenarios were evaluated:

- **Scenario A:** Continue the existing delivery-fee policy and operate all 16 night-enabled stores.
- **Scenario B:** Restore the INR 25 delivery fee for all customers while retaining all 16 stores.
- **Scenario C:** Restore delivery fees and reduce nighttime operations from four to two stores each in Gurugram and Hyderabad.

The recent control group's order frequency suggests an estimated demand retention of 96.39% after restoring delivery fees.

Scenario C additionally assumes 90% demand retention in the two affected cities following store coverage reduction.

| Metric | Scenario A | Scenario B | Scenario C |
|---|---:|---:|---:|
| Weekly orders | 3,538 | 3,410 | 3,290 |
| Four-week orders | 14,152 | 13,640 | 13,160 |
| Active night stores | 16 | 16 | 12 |
| Fixed costs (INR) | 1,030,400 | 1,030,400 | 772,800 |
| Total CM (INR) | -332,682.67 | -180,500.06 | 47,191.44 |
| CM per order (INR) | -23.51 | -13.23 | 3.59 |
| Improvement vs baseline (INR) | 0 | 152,182.61 | 379,874.11 |

![Scenario Comparison](forecast_scenario_comparison.png)

Scenario C produces the strongest projected financial performance despite lower order volume and GMV.

## 6. Store Coverage Sensitivity Analysis

| Affected-City Demand Retention | Four-Week CM (INR) |
|---|---:|
| 50% | -72,193.33 |
| 60% | -42,284.83 |
| 70% | -12,376.33 |
| 80% | 17,532.17 |
| 90% | 47,191.44 |
| 100% | 77,099.94 |

![Coverage Sensitivity](forecast_sensitivity.png)

Key findings:

- Optimized break-even demand: 3,101 weekly orders.
- Minimum estimated affected-city demand retention: 74.17%.
- Expected weekly demand: 3,290 orders.
- Margin of safety: 5.74%.
- Potential four-week fixed cost savings: INR 257,600.

The relatively small margin of safety indicates that the optimized strategy remains sensitive to additional demand reductions.

## 7. Overall Demand Uncertainty

A demand sensitivity range of plus or minus 10% was evaluated for all three scenarios.

| Strategy | Low Demand (INR) | Expected Demand (INR) | High Demand (INR) |
|---|---:|---:|---:|
| Current policy | -402,493.84 | -332,682.67 | -262,871.50 |
| Restore delivery fees | -265,490.05 | -180,500.06 | -95,510.06 |
| Optimized operations | -34,807.70 | 47,191.44 | 129,190.58 |

Scenario C performs best across all tested demand conditions but remains loss-making in the low-demand scenario.

## 8. Business Recommendation

Conduct a controlled four-week operational restructuring pilot:

- Discontinue blanket free delivery.
- Retain nighttime operations in Bengaluru and Mumbai.
- Test reduced nighttime store coverage in Gurugram and Hyderabad.
- Monitor weekly order volume against the 3,101-order break-even threshold.
- Monitor affected-city demand retention against the estimated 74.17% minimum.
- Track delivery performance, customer satisfaction, rider capacity and contribution margin before making permanent operational changes.

The objective should shift from maximizing order volume to achieving sustainable contribution profitability.

## 9. Limitations

- Only eight historical weeks and four one-step backtesting observations were available.
- Historical forecasting accuracy does not guarantee future performance.
- The forecast covers the four weeks immediately following the dataset, rather than the four weeks following the report date.
- Demand retention following store reduction is a hypothetical assumption.
- Store capacity, delivery distances and service quality after consolidation have not been validated.
- Restoring delivery fees across the entire customer population may produce different behavior from the original randomized experiment.
- Basket values, discounts and variable costs are assumed to remain constant.
- Financial projections follow the primary contribution margin definition established in M2.
- The plus or minus 10% demand range is a business sensitivity assumption, not a statistical prediction interval.

## 10. Reproducibility and Validation

The complete forecasting pipeline is available in:

`notebooks/08_demand_profitability_forecast.ipynb`

Fourteen computational validation checks were implemented to verify forecast consistency, financial reconciliation and scenario calculations.

Detailed analytical outputs and visualizations are available in the `reports/bonus/` directory.

## 11. Conclusion

Continuing the existing Night Owl policy is projected to generate a four-week contribution loss of approximately INR 3.33 lakh.

Restoring delivery fees and optimizing nighttime store coverage could improve contribution margin by approximately INR 3.80 lakh relative to the baseline, resulting in a projected positive contribution margin of INR 47,191.

These results support a controlled restructuring pilot rather than unrestricted expansion or complete shutdown.# B2 — Four-Week Demand and Profitability Forecast

## 1. Objective

Forecast nighttime demand and financial performance for the four weeks following the observed dataset and evaluate alternative operating strategies for Zippto Night Owl.

**Forecast period:** 23 November–20 December 2026 (Weeks 17–20).

## 2. Forecasting Methodology

Eight weeks of post-launch nighttime order history were used to compare three forecasting methods through rolling-origin backtesting.

| Model | MAE | RMSE | MAPE |
|---|---:|---:|---:|
| Naive | 55.00 | 63.30 | 1.53% |
| Moving Average | 89.12 | 120.57 | 2.51% |
| Linear Trend | 118.14 | 134.10 | 3.29% |

The Naive model was selected because it achieved the lowest prediction error across all three metrics. Recent demand stabilization makes it a reasonable short-term forecasting baseline.

## 3. Demand Forecast

| Week | Period | Forecast Orders |
|---|---|---:|
| 17 | Nov 23–29 | 3,538 |
| 18 | Nov 30–Dec 6 | 3,538 |
| 19 | Dec 7–13 | 3,538 |
| 20 | Dec 14–20 | 3,538 |
| **Total** | **Four weeks** | **14,152** |

![Demand Forecast](demand_forecast.png)

## 4. Baseline Financial Forecast

Financial assumptions were estimated using the latest four historical weeks.

| Metric | Four-Week Forecast |
|---|---:|
| Total orders | 14,152 |
| Gross GMV | INR 6,735,161.41 |
| Net GMV | INR 6,553,665.33 |
| Net revenue | INR 1,617,597.33 |
| Variable costs | INR 919,880.00 |
| Fixed store costs | INR 1,030,400.00 |
| Contribution margin | -INR 332,682.67 |
| Contribution margin per order | -INR 23.51 |

The current operating model requires 5,225 weekly orders to break even, representing a 47.68% increase over forecast demand.

## 5. Alternative Business Strategies

Three operating scenarios were evaluated:

- **Scenario A:** Continue the existing delivery-fee policy and operate all 16 night-enabled stores.
- **Scenario B:** Restore the INR 25 delivery fee for all customers while retaining all 16 stores.
- **Scenario C:** Restore delivery fees and reduce nighttime operations from four to two stores each in Gurugram and Hyderabad.

The recent control group's order frequency suggests an estimated demand retention of 96.39% after restoring delivery fees.

Scenario C additionally assumes 90% demand retention in the two affected cities following store coverage reduction.

| Metric | Scenario A | Scenario B | Scenario C |
|---|---:|---:|---:|
| Weekly orders | 3,538 | 3,410 | 3,290 |
| Four-week orders | 14,152 | 13,640 | 13,160 |
| Active night stores | 16 | 16 | 12 |
| Fixed costs (INR) | 1,030,400 | 1,030,400 | 772,800 |
| Total CM (INR) | -332,682.67 | -180,500.06 | 47,191.44 |
| CM per order (INR) | -23.51 | -13.23 | 3.59 |
| Improvement vs baseline (INR) | 0 | 152,182.61 | 379,874.11 |

![Scenario Comparison](forecast_scenario_comparison.png)

Scenario C produces the strongest projected financial performance despite lower order volume and GMV.

## 6. Store Coverage Sensitivity Analysis

| Affected-City Demand Retention | Four-Week CM (INR) |
|---|---:|
| 50% | -72,193.33 |
| 60% | -42,284.83 |
| 70% | -12,376.33 |
| 80% | 17,532.17 |
| 90% | 47,191.44 |
| 100% | 77,099.94 |

![Coverage Sensitivity](forecast_sensitivity.png)

Key findings:

- Optimized break-even demand: 3,101 weekly orders.
- Minimum estimated affected-city demand retention: 74.17%.
- Expected weekly demand: 3,290 orders.
- Margin of safety: 5.74%.
- Potential four-week fixed cost savings: INR 257,600.

The relatively small margin of safety indicates that the optimized strategy remains sensitive to additional demand reductions.

## 7. Overall Demand Uncertainty

A demand sensitivity range of plus or minus 10% was evaluated for all three scenarios.

| Strategy | Low Demand (INR) | Expected Demand (INR) | High Demand (INR) |
|---|---:|---:|---:|
| Current policy | -402,493.84 | -332,682.67 | -262,871.50 |
| Restore delivery fees | -265,490.05 | -180,500.06 | -95,510.06 |
| Optimized operations | -34,807.70 | 47,191.44 | 129,190.58 |

Scenario C performs best across all tested demand conditions but remains loss-making in the low-demand scenario.

## 8. Business Recommendation

Conduct a controlled four-week operational restructuring pilot:

- Discontinue blanket free delivery.
- Retain nighttime operations in Bengaluru and Mumbai.
- Test reduced nighttime store coverage in Gurugram and Hyderabad.
- Monitor weekly order volume against the 3,101-order break-even threshold.
- Monitor affected-city demand retention against the estimated 74.17% minimum.
- Track delivery performance, customer satisfaction, rider capacity and contribution margin before making permanent operational changes.

The objective should shift from maximizing order volume to achieving sustainable contribution profitability.

## 9. Limitations

- Only eight historical weeks and four one-step backtesting observations were available.
- Historical forecasting accuracy does not guarantee future performance.
- The forecast covers the four weeks immediately following the dataset, rather than the four weeks following the report date.
- Demand retention following store reduction is a hypothetical assumption.
- Store capacity, delivery distances and service quality after consolidation have not been validated.
- Restoring delivery fees across the entire customer population may produce different behavior from the original randomized experiment.
- Basket values, discounts and variable costs are assumed to remain constant.
- Financial projections follow the primary contribution margin definition established in M2.
- The plus or minus 10% demand range is a business sensitivity assumption, not a statistical prediction interval.

## 10. Reproducibility and Validation

The complete forecasting pipeline is available in:

`notebooks/08_demand_profitability_forecast.ipynb`

Fourteen computational validation checks were implemented to verify forecast consistency, financial reconciliation and scenario calculations.

Detailed analytical outputs and visualizations are available in the `reports/bonus/` directory.

## 11. Conclusion

Continuing the existing Night Owl policy is projected to generate a four-week contribution loss of approximately INR 3.33 lakh.

Restoring delivery fees and optimizing nighttime store coverage could improve contribution margin by approximately INR 3.80 lakh relative to the baseline, resulting in a projected positive contribution margin of INR 47,191.

These results support a controlled restructuring pilot rather than unrestricted expansion or complete shutdown.# B2 — Four-Week Demand and Profitability Forecast

## 1. Objective

Forecast nighttime demand and financial performance for the four weeks following the observed dataset and evaluate alternative operating strategies for Zippto Night Owl.

**Forecast period:** 23 November–20 December 2026 (Weeks 17–20).

## 2. Forecasting Methodology

Eight weeks of post-launch nighttime order history were used to compare three forecasting methods through rolling-origin backtesting.

| Model | MAE | RMSE | MAPE |
|---|---:|---:|---:|
| Naive | 55.00 | 63.30 | 1.53% |
| Moving Average | 89.12 | 120.57 | 2.51% |
| Linear Trend | 118.14 | 134.10 | 3.29% |

The Naive model was selected because it achieved the lowest prediction error across all three metrics. Recent demand stabilization makes it a reasonable short-term forecasting baseline.

## 3. Demand Forecast

| Week | Period | Forecast Orders |
|---|---|---:|
| 17 | Nov 23–29 | 3,538 |
| 18 | Nov 30–Dec 6 | 3,538 |
| 19 | Dec 7–13 | 3,538 |
| 20 | Dec 14–20 | 3,538 |
| **Total** | **Four weeks** | **14,152** |

![Demand Forecast](demand_forecast.png)

## 4. Baseline Financial Forecast

Financial assumptions were estimated using the latest four historical weeks.

| Metric | Four-Week Forecast |
|---|---:|
| Total orders | 14,152 |
| Gross GMV | INR 6,735,161.41 |
| Net GMV | INR 6,553,665.33 |
| Net revenue | INR 1,617,597.33 |
| Variable costs | INR 919,880.00 |
| Fixed store costs | INR 1,030,400.00 |
| Contribution margin | -INR 332,682.67 |
| Contribution margin per order | -INR 23.51 |

The current operating model requires 5,225 weekly orders to break even, representing a 47.68% increase over forecast demand.

## 5. Alternative Business Strategies

Three operating scenarios were evaluated:

- **Scenario A:** Continue the existing delivery-fee policy and operate all 16 night-enabled stores.
- **Scenario B:** Restore the INR 25 delivery fee for all customers while retaining all 16 stores.
- **Scenario C:** Restore delivery fees and reduce nighttime operations from four to two stores each in Gurugram and Hyderabad.

The recent control group's order frequency suggests an estimated demand retention of 96.39% after restoring delivery fees.

Scenario C additionally assumes 90% demand retention in the two affected cities following store coverage reduction.

| Metric | Scenario A | Scenario B | Scenario C |
|---|---:|---:|---:|
| Weekly orders | 3,538 | 3,410 | 3,290 |
| Four-week orders | 14,152 | 13,640 | 13,160 |
| Active night stores | 16 | 16 | 12 |
| Fixed costs (INR) | 1,030,400 | 1,030,400 | 772,800 |
| Total CM (INR) | -332,682.67 | -180,500.06 | 47,191.44 |
| CM per order (INR) | -23.51 | -13.23 | 3.59 |
| Improvement vs baseline (INR) | 0 | 152,182.61 | 379,874.11 |

![Scenario Comparison](forecast_scenario_comparison.png)

Scenario C produces the strongest projected financial performance despite lower order volume and GMV.

## 6. Store Coverage Sensitivity Analysis

| Affected-City Demand Retention | Four-Week CM (INR) |
|---|---:|
| 50% | -72,193.33 |
| 60% | -42,284.83 |
| 70% | -12,376.33 |
| 80% | 17,532.17 |
| 90% | 47,191.44 |
| 100% | 77,099.94 |

![Coverage Sensitivity](forecast_sensitivity.png)

Key findings:

- Optimized break-even demand: 3,101 weekly orders.
- Minimum estimated affected-city demand retention: 74.17%.
- Expected weekly demand: 3,290 orders.
- Margin of safety: 5.74%.
- Potential four-week fixed cost savings: INR 257,600.

The relatively small margin of safety indicates that the optimized strategy remains sensitive to additional demand reductions.

## 7. Overall Demand Uncertainty

A demand sensitivity range of plus or minus 10% was evaluated for all three scenarios.

| Strategy | Low Demand (INR) | Expected Demand (INR) | High Demand (INR) |
|---|---:|---:|---:|
| Current policy | -402,493.84 | -332,682.67 | -262,871.50 |
| Restore delivery fees | -265,490.05 | -180,500.06 | -95,510.06 |
| Optimized operations | -34,807.70 | 47,191.44 | 129,190.58 |

Scenario C performs best across all tested demand conditions but remains loss-making in the low-demand scenario.

## 8. Business Recommendation

Conduct a controlled four-week operational restructuring pilot:

- Discontinue blanket free delivery.
- Retain nighttime operations in Bengaluru and Mumbai.
- Test reduced nighttime store coverage in Gurugram and Hyderabad.
- Monitor weekly order volume against the 3,101-order break-even threshold.
- Monitor affected-city demand retention against the estimated 74.17% minimum.
- Track delivery performance, customer satisfaction, rider capacity and contribution margin before making permanent operational changes.

The objective should shift from maximizing order volume to achieving sustainable contribution profitability.

## 9. Limitations

- Only eight historical weeks and four one-step backtesting observations were available.
- Historical forecasting accuracy does not guarantee future performance.
- The forecast covers the four weeks immediately following the dataset, rather than the four weeks following the report date.
- Demand retention following store reduction is a hypothetical assumption.
- Store capacity, delivery distances and service quality after consolidation have not been validated.
- Restoring delivery fees across the entire customer population may produce different behavior from the original randomized experiment.
- Basket values, discounts and variable costs are assumed to remain constant.
- Financial projections follow the primary contribution margin definition established in M2.
- The plus or minus 10% demand range is a business sensitivity assumption, not a statistical prediction interval.

## 10. Reproducibility and Validation

The complete forecasting pipeline is available in:

`notebooks/08_demand_profitability_forecast.ipynb`

Fourteen computational validation checks were implemented to verify forecast consistency, financial reconciliation and scenario calculations.

Detailed analytical outputs and visualizations are available in the `reports/bonus/` directory.

## 11. Conclusion

Continuing the existing Night Owl policy is projected to generate a four-week contribution loss of approximately INR 3.33 lakh.

Restoring delivery fees and optimizing nighttime store coverage could improve contribution margin by approximately INR 3.80 lakh relative to the baseline, resulting in a projected positive contribution margin of INR 47,191.

These results support a controlled restructuring pilot rather than unrestricted expansion or complete shutdown.