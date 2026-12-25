# M1 — Data Quality Report

## 1. Dataset Overview

The Zippto Night Owl dataset contains grocery delivery transactions across four cities over a 16-week period. The raw dataset contains 340,249 transaction records.

## 2. Data Cleaning Summary

| Metric | Before Cleaning | After Cleaning |
|---|---:|---:|
| Transaction rows | 340,249 | 335,647 |
| Duplicate rows | 3,702 | 0 |
| Unique city spellings | 13 | 4 |
| Timestamps requiring UTC conversion | 102,224 | 0 |
| Test records | 917 | 0 |

## 3. Cleaning Methodology

### Duplicate Removal
- Removed 1,133 exact duplicate records.
- Removed 2,569 cross-system duplicates after standardizing city names and timestamps.
- Total duplicates removed: 3,702.

### City Standardization
- Removed unnecessary spaces and standardized capitalization.
- Mapped alternative city names to Bengaluru, Mumbai, Gurugram and Hyderabad.
- Corrected 102,281 records after exact duplicate removal.
- Validated standardized city names against the stores dataset.

### Timestamp Standardization
- Identified UTC timestamps using the source system.
- Converted 102,044 remaining UTC timestamps to IST after exact duplicate removal.
- Used standardized IST timestamps for all subsequent analysis.

### Test Order Removal
- Identified 917 test records in the raw dataset.
- Removed 900 test records remaining after deduplication.

### Refund Handling
- Separated negative refund transactions from delivered orders.
- Linked refund records to original orders using the order ID suffix.
- Successfully matched all 10,005 remaining refund records.
- Created positive refund amounts and calculated net GMV.
- Attributed refunds to the original order's date and hour.
- Preserved separate refund records for traceability.

## 4. Final Transaction Distribution

| Transaction Status | Records |
|---|---:|
| Delivered | 316,981 |
| Refunded | 10,005 |
| Cancelled | 8,661 |
| Total | 335,647 |

## 5. Financial Reconciliation

| Metric | Amount (INR) |
|---|---:|
| Gross GMV | 179,631,206.20 |
| Total refunds | 3,374,553.45 |
| Net GMV | 176,256,652.75 |

Net GMV = Gross GMV − Total Refunds

## 6. Final Validation

- All 16 final data quality checks passed.
- Zero duplicate order IDs in the analytical dataset.
- Zero unmatched refunds.
- Zero negative net GMV records.
- Zero missing experiment assignments, store information or rider costs.
- All delivered orders fall within the expected 16-week period.
- All night orders occurred after launch and originated from night-enabled stores.

## 7. Conclusion

The final analytical dataset contains 316,981 delivered orders and is ready for business analysis, contribution margin calculation, experiment evaluation and dashboard development.

Raw data remains unchanged, and refund and cancelled records are preserved separately for auditing.
