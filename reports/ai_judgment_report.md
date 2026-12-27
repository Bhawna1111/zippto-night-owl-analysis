# AI Assistance, Verification and Analytical Judgment

**Project:** Zippto Night Owl Analytics  
**Author:** Bhawna Chaudhary  
**AI Tool:** ChatGPT

## 1. Use of Generative AI

Generative AI was used as an analytical assistant throughout the project for:

- Developing Python-based data inspection and cleaning workflows.
- Designing SQL queries for the 12 business questions.
- Implementing contribution margin calculations.
- Selecting statistical tests and confidence interval methods.
- Developing the interactive Streamlit dashboard.
- Interpreting business findings and preparing documentation.

AI-generated suggestions were executed, inspected and validated against the actual dataset before being incorporated into the analysis.

## 2. Actual AI Error: Refund Order Identification

### Initial AI Suggestion

AI initially assumed that refund transactions and their corresponding delivered orders shared identical order IDs. It suggested matching the records directly using `order_id`.

### Identification of the Error

Inspection of the actual refund records revealed that refund IDs contained an additional `-R` suffix.

For example:

| Transaction | Order ID |
|---|---|
| Delivered order | O0306630 |
| Refund transaction | O0306630-R |

Direct matching would therefore fail to associate refund transactions with their original delivered orders, potentially overstating net GMV.

### Correction

The refund order IDs were standardized before matching:

```python
refunds["original_order_id"] = (
    refunds["order_id"].str.replace(
        r"-R$", "", regex=True
    )
)
```

Refund amounts were subsequently merged with the original delivered orders using validated one-to-one matching.

### Verification Results

| Validation metric | Result |
|---|---:|
| Cleaned refund transactions | 10,005 |
| Successfully matched refunds | 10,005 |
| Unmatched refunds | 0 |
| Gross GMV | ₹179,631,206.20 |
| Total refund amount | ₹3,374,553.45 |
| Net GMV | ₹176,256,652.75 |

Financial reconciliation confirmed that gross GMV minus refunds equalled net GMV.

### Lesson Learned

AI-generated assumptions about dataset structure must be verified through actual record inspection. A technically valid implementation can still produce incorrect business results if its underlying assumptions are wrong.

## 3. Additional AI Error: City Standardization

The initial city mapping did not account for trailing whitespace in city names such as `bengaluru ` and `hyderabad `.

This resulted in 20,665 unmapped records during the initial mapping attempt.

The correction applied whitespace removal and lowercase normalization before mapping:

```python
clean["city"] = (
    clean["city"]
    .str.strip()
    .str.lower()
    .map(normalized_map)
)
```

Subsequent validation confirmed that all city values were standardized and matched their corresponding store cities.

## 4. Independent Verification

| Analysis area | Verification method |
|---|---|
| Data cleaning | Before-and-after counts, duplicate checks and missing-value checks |
| Refund handling | Order-level matching and financial reconciliation |
| Contribution margin | Store-night cost reconciliation and city-level aggregation |
| SQL analysis | Cross-checking results against Python calculations |
| Experiment analysis | Assignment integrity, randomization checks, statistical tests and confidence intervals |
| Dashboard | Aggregate reconciliation, filter testing and anonymous accessibility testing |

## 5. Analytical Judgment and Business Decisions

The analysis did not rely solely on AI-generated recommendations.

Key decisions were evaluated against the observed evidence:

- Increased order volume was not treated as proof of business success because contribution margin remained negative.
- The free delivery promotion was not recommended for continuation merely because it increased order frequency by 14.85%.
- The conversion improvement was not considered conclusive because it was statistically insignificant.
- Store operating costs were included for all scheduled store-nights, including potential zero-order nights.
- Refund-adjusted profitability was evaluated separately because the supplied cost formula did not explicitly specify refund treatment.
- City-specific recommendations were preferred over a uniform expansion or shutdown strategy.
- Declining promotional lift was interpreted as evidence consistent with a novelty effect, rather than definitive proof of its underlying cause.

## 6. Limitations and Responsible AI Use

AI assistance does not guarantee analytical correctness. All findings remain dependent on dataset quality, supplied cost assumptions, statistical assumptions and the eight-week post-launch observation period.

AI was used to support implementation and interpretation, while the final conclusions were grounded in executed calculations, validation results and business reasoning.

The project demonstrates a human-in-the-loop analytical workflow in which AI accelerates analysis without replacing critical evaluation, verification or accountability.