# M3 — Business Questions and SQL Analysis

## 1. Objective

Answer the 12 business questions provided in the Zippto Night Owl challenge using reproducible SQL queries and validated datasets.

## 2. Methodology

- SQL engine: DuckDB.
- Analysis period: 3 August–22 November 2026.
- Night Owl launch: 28 September 2026.
- Night hours: 00:00–04:00 IST, excluding 04:00.
- Only cleaned delivered orders are included in order-level metrics.
- Refunds are linked to their original delivered orders.
- All nighttime store operating costs are included in contribution margin.
- Experiment denominators include all assigned customers, including customers with zero orders.

## 3. Business Questions and Answers

### Q1. How many delivered orders remain after cleaning?

**316,981 delivered orders** across the complete 16-week dataset.

### Q2. What is the net GMV by city since launch?

| Rank | City | Gross GMV (INR) | Refunds (INR) | Net GMV (INR) |
|---|---|---:|---:|---:|
| 1 | Bengaluru | 32,768,928.70 | 645,156.96 | 32,123,771.74 |
| 2 | Mumbai | 29,750,190.00 | 586,162.51 | 29,164,027.49 |
| 3 | Gurugram | 17,351,666.92 | 334,294.26 | 17,017,372.66 |
| 4 | Hyderabad | 17,133,019.82 | 317,167.30 | 16,815,852.52 |

Bengaluru leads in post-launch net GMV, followed by Mumbai.

### Q3. What percentage of orders occur during night hours?

- Total post-launch orders: 173,726
- Night orders: 29,343
- Day orders: 144,383
- Night order share: **16.89%**

Night Owl represents a meaningful share of post-launch order volume.

### Q4. What is the average GMV per order at night versus day?

| Hour Band | Average GMV (INR) |
|---|---:|
| Day | 575.30 |
| Night | 475.08 |

Nighttime average order value is approximately 17.42% lower than daytime average order value.

### Q5. What is the on-time delivery rate?

| Hour Band | On-Time Orders | Total Orders | On-Time Rate |
|---|---:|---:|---:|
| Day | 96,136 | 144,383 | 66.58% |
| Night | 23,566 | 29,343 | 80.31% |

Nighttime delivery achieves a 13.73 percentage-point higher on-time delivery rate.

### Q6. What is the contribution margin per order?

| Hour Band | Total CM (INR) | CM per Order (INR) |
|---|---:|---:|
| Day | 14,030,313.76 | 97.17 |
| Night | -631,513.43 | -21.52 |

Nighttime contribution margin before fixed store costs is positive at INR 1,429,286.57. However, total nighttime store costs of INR 2,060,800 make the service unprofitable under the specified cost model.

All 896 scheduled store-nights are included in the calculation.

### Q7. Which city has the most negative nighttime contribution margin per order?

| City | Night Orders | Total CM (INR) | CM per Order (INR) |
|---|---:|---:|---:|
| Hyderabad | 5,061 | -263,896.17 | -52.14 |
| Gurugram | 5,239 | -265,379.95 | -50.65 |
| Mumbai | 8,973 | -84,421.58 | -9.41 |
| Bengaluru | 10,070 | -17,815.72 | -1.77 |

Hyderabad has the most negative contribution margin per night order, while Gurugram has the largest absolute nighttime loss.

Bengaluru is closest to breaking even.

### Q8. What is the nighttime customer repeat rate?

- Unique nighttime customers: 8,968
- Customers with at least two night orders: 7,687
- One-time nighttime customers: 1,281
- Repeat rate: **85.72%**

The service demonstrates substantial repeat usage during the eight-week post-launch observation period. This does not necessarily establish long-term customer retention.

### Q9. What is the refund rate at night versus day?

| Hour Band | Gross GMV (INR) | Refunded GMV (INR) | Refund Rate |
|---|---:|---:|---:|
| Day | 83,063,651.18 | 1,503,782.75 | 1.81% |
| Night | 13,940,154.26 | 378,998.28 | 2.72% |

The nighttime monetary refund rate is 0.91 percentage points higher than the daytime rate.

### Q10. How many duplicate rows were removed?

| Duplicate Type | Rows Removed |
|---|---:|
| Exact duplicates | 1,133 |
| Cross-system duplicates | 2,569 |
| Total | 3,702 |

Cross-system duplicates were identified after standardizing city names and converting timestamps to IST.

### Q11. How many raw rows contained UTC timestamps?

**102,224 raw rows** contained UTC timestamps before cleaning and deduplication.

These timestamps were standardized to IST before calculating order hours and launch-period metrics.

### Q12. What is the nighttime order frequency lift from free delivery?

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned customers | 20,902 | 21,098 |
| Total night orders | 13,589 | 15,754 |
| Night orders per assigned user | 0.6501 | 0.7467 |
| Lift relative to control | 0.00% | 14.85% |

Free delivery is associated with an observed 14.85% increase in night orders per assigned customer.

All assigned customers, including non-ordering customers, are included in the denominator.

Statistical significance and financial impact will be evaluated separately in M4.

## 4. Key Business Insights

- Night Owl accounts for 16.89% of post-launch delivered orders.
- Nighttime customers demonstrate an 85.72% repeat rate.
- Nighttime delivery punctuality exceeds daytime performance.
- Lower order values, higher monetary refund rates and fixed operating costs create profitability challenges.
- Bengaluru is closest to nighttime break-even.
- Hyderabad and Gurugram require particular attention because of their negative unit economics.
- Free delivery increases observed order frequency, but its profitability remains to be evaluated.

## 5. Validation

All 10 M3 validation checks passed, including order count reconciliation, city-level GMV reconciliation, contribution margin reconciliation, duplicate count verification and experiment denominator verification.

## 6. Limitations

- Findings are based on the supplied dataset and observation period.
- Repeat usage does not establish long-term retention.
- Contribution margin follows the supplied cost-sheet methodology and is not company-wide net profit.
- Refund-adjusted contribution margin is evaluated separately as a sensitivity analysis in M2.
- Observed experiment lift alone does not establish statistical significance.

## 7. Reproducibility

- Notebook: `notebooks/04_business_questions.ipynb`
- SQL queries: `sql/business_questions.sql`
- Individual answers: `reports/business_answers/`
- Validation results: `reports/m3_validation.csv`

Run the M1 and M2 notebooks before executing the M3 notebook. The standalone SQL queries require the DuckDB tables created in the M3 setup cells.