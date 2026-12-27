# Zippto Night Owl – End-to-End Data Analytics

India AI Open 2026 | Round 2 | Data Analyst (Gen AI)

Developed by **Bhawna Chaudhary**  
B.Tech Computer Science and Engineering, IIIT Kota

## Project Overview

Zippto, a 10-minute grocery delivery platform, launched
nighttime delivery between 12 AM and 4 AM across four
Indian cities.

This project investigates whether nighttime delivery
is financially sustainable, whether free delivery
increases customer demand, and how Zippto can improve
its contribution margin.

## Live Dashboard

[Open Interactive Streamlit Dashboard](https://zippto-night-owl-bhawna.streamlit.app/)

## Final Project Report

[View Complete Analysis Report (PDF)](reports/Zippto_Night_Owl_Final_Report.pdf)

## Key Findings

| Metric | Result |
|---|---:|
| Raw transaction rows | 340,249 |
| Cleaned delivered orders | 316,981 |
| Duplicate rows removed | 3,702 |
| Post-launch night orders | 29,343 |
| Night order share | 16.89% |
| Night AOV | ₹475.08 |
| Day AOV | ₹575.30 |
| Night contribution margin per order | -₹21.52 |
| Day contribution margin per order | ₹97.17 |
| Total nighttime contribution loss | ₹6,31,513.43 |
| Night repeat rate | 85.72% |
| Night on-time delivery rate | 80.31% |
| Free-delivery order frequency lift | 14.85% |

## Business Recommendations

- Discontinue blanket free nighttime delivery and
  evaluate targeted promotional incentives.
- Continue Bengaluru operations while optimizing
  costs towards break-even.
- Continue Mumbai operations conditionally, with
  strict profitability targets.
- Evaluate reducing the nighttime store footprint
  in Gurugram and Hyderabad.
- Pilot operational changes before implementing
  them permanently.

## Project Features

### 1. Data Cleaning and Quality Validation

- Exact and cross-system duplicate detection.
- City name standardization.
- Mixed UTC and IST timestamp correction.
- Test order removal.
- Refund reconciliation.
- Referential integrity and data quality checks.

### 2. Unit Economics

- City-level and day-versus-night profitability.
- Revenue, rider costs, packaging and store costs.
- Complete store-night operating cost allocation.
- Break-even demand analysis.
- Refund-adjusted margin sensitivity.

### 3. SQL Business Analysis

All 12 mandatory business questions are answered
using DuckDB SQL and validated against Python analysis.

[View SQL Queries](sql/business_questions.sql)

[View Business Answers](reports/business_questions_report.md)

### 4. A/B Experiment Analysis

- Randomization and sample ratio mismatch checks.
- Pre-experiment balance analysis.
- Intent-to-treat evaluation of 42,000 customers.
- Conversion, frequency, AOV and margin analysis.
- Statistical significance and 95% confidence intervals.
- Weekly novelty effect analysis.

Free delivery increased night order frequency by
14.85%, but reduced contribution margin per assigned
customer by ₹19.17.

The promotional frequency lift declined from 36.57%
in the first week to approximately zero in the final week.

### 5. Interactive Dashboard

The Streamlit dashboard includes:

- Orders, GMV, AOV and contribution margin KPIs.
- Repeat customer and on-time delivery metrics.
- City, hour band, week and experiment group filters.
- Hourly and store-level drill-down.
- Experiment results and weekly trends.
- Break-even analysis and strategic recommendations.

## Bonus Analyses

### Daytime Customer Impact

Night Owl customers placed 0.43% fewer daytime orders
after launch.

The randomized free-delivery experiment showed no
statistically significant increase in daytime order
frequency.

### Four-Week Demand Forecast

Three forecasting methods were evaluated using
rolling historical backtesting:

- Naive forecasting
- Four-week moving average
- Linear trend

The naive model achieved the lowest MAE of 55 orders
and a MAPE of 1.53%.

| Forecast Metric | Result |
|---|---:|
| Weekly forecast orders | 3,538 |
| Four-week forecast orders | 14,152 |
| Current weekly break-even demand | 5,225 |
| Projected four-week contribution loss | ₹3,32,682.67 |

Profitability scenarios evaluate restoring delivery
fees and optimizing the nighttime store footprint.

These projections depend on demand retention and
cost assumptions.

### AI-Powered Ask Your Data Assistant

A Gemini-powered analytical chatbot generates SQL
dynamically, executes validated queries in DuckDB
and explains database results in simple business language.

Features include:

- Natural-language analytical questions.
- Dynamic SQL generation.
- Hypothetical profitability calculations.
- Approved table and SQL operation restrictions.
- Query execution time limits.
- Basic API usage limits.
- Executed SQL transparency.
- Handling of unsupported questions.

AI responses may contain interpretation errors and
should be verified against the underlying analysis.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data analysis |
| Pandas and NumPy | Cleaning and transformation |
| DuckDB and SQL | Business queries |
| SciPy | Statistical analysis |
| Matplotlib and Seaborn | Exploratory visualization |
| Plotly | Interactive charts |
| Streamlit | Dashboard and chat interface |
| Gemini API | Natural-language analytical assistant |
| SQLGlot | SQL parsing and validation |
| Git and GitHub | Version control |

## Repository Structure

```text
zippto-night-owl-analysis/
│
├── notebooks/
│   ├── 01_data_inspection.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_contribution_margin.ipynb
│   ├── 04_business_questions.ipynb
│   ├── 05_experiment_analysis.ipynb
│   ├── 06_dashboard_preparation.ipynb
│   ├── 07_daytime_impact_analysis.ipynb
│   └── 08_demand_profitability_forecast.ipynb
│
├── sql/
│   └── business_questions.sql
│
├── dashboard/
│   ├── app.py
│   ├── ai_assistant.py
│   └── data/
│
├── reports/
├── .streamlit/
├── requirements.txt
├── dataset_README.md
├── questions.md
└── README.md
```

## Analysis Reports

- [Data Quality Report](reports/data_quality_report.md)
- [Contribution Margin Report](reports/contribution_margin_report.md)
- [Business Questions Report](reports/business_questions_report.md)
- [Experiment Analysis Report](reports/experiment_analysis_report.md)
- [Daytime Impact Report](reports/bonus/daytime_impact_report.md)
- [Demand Forecast Report](reports/bonus/demand_profitability_forecast_report.md)

## Run the Dashboard Locally

### Clone the repository

```bash
git clone https://github.com/Bhawna1111/zippto-night-owl-analysis.git
cd zippto-night-owl-analysis
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Optional AI Configuration

Create `.streamlit/secrets.toml` containing:

```toml
GEMINI_API_KEY = "your_api_key"
```

Never commit this file to GitHub.

The dashboard works without an API key, but the AI
assistant requires a valid Gemini API key.

### Launch the application

```bash
python -m streamlit run dashboard/app.py
```

## Reproduce the Analysis

Download the original Zippto Night Owl v1.1 dataset
provided by the India AI Open organizers.

[Download Original Dataset](https://d2ufls9ug2ki79.cloudfront.net/uploaded/1797833337810-zippto_night_owl_v1.1.zip)

Extract the data files into `data/raw/`.

Install the additional notebook analysis dependencies:

```bash
pip install scipy matplotlib seaborn ipykernel
```

Execute notebooks 01 through 08 in numerical order.

Raw datasets and locally processed transaction-level
files are excluded from version control.

The dashboard uses aggregated analytical datasets
without customer identifiers.

## AI Usage and Validation

Generative AI assisted with code development,
debugging, statistical methodology, documentation
and chatbot implementation.

Results were checked through dataset reconciliation,
SQL queries, validation checks and statistical tests.

One observed AI limitation was its initial incorrect
rejection of a repeat-rate question even though the
required metric was available in the aggregated data.

This was addressed by explicitly documenting
repeat-rate definitions and valid filter combinations
in the AI context.

## Limitations

- The experiment covers eight post-launch weeks.
- Long-term customer lifetime value is not established.
- Forecasts rely on a limited historical period.
- Store consolidation scenarios assume demand retention.
- Contribution margin is not equivalent to total
  company net profit.
- AI-generated interpretations require verification.

## Conclusion

Nighttime delivery generates meaningful customer
engagement but is currently contribution-margin
negative.

The recommended strategy is to improve unit economics
through targeted delivery pricing and selective store
optimization rather than expand the existing
loss-making operating model.

---

Developed by Bhawna Chaudhary | IIIT Kota  
India AI Open 2026