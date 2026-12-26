# 50-Question WASH & Public Health Survey Questionnaire Analysis

An end-to-end, reproducible survey data engineering and statistical analysis pipeline built for **Water, Sanitation, Hygiene (WASH), and Public Health** household assessments.

## Repository Architecture

```text
questionnaire-analysis-wash-public-health/
├── README.md
├── requirements.txt
├── config/
│   └── wash_public_health_50q_xlsform.xlsx   # 50-question KoboToolbox/ODK XLSForm
├── data/
│   ├── raw/                                  # Raw survey exports (or synthetic demo CSV)
│   └── processed/                            # Cleaned dataset, Odds Ratios, and Cluster profiles
├── src/
│   ├── 01_generate_50q_survey.py             # Generates 500 realistic responses + data anomalies
│   ├── 02_analyze_50q_survey.py              # Data cleaning, Logistic Regression, K-Means & NLP
│   └── 03_visualize_50q.py                   # Exports 4 publication-grade 300 DPI figures
├── notebooks/
│   └── walkthrough.ipynb                     # Interactive walkthrough for GitHub Pages
└── reports/
    ├── analysis_insights.md                  # Auto-generated statistical insights report
    └── figures/                              # High-resolution charts
```

## Analytical Capabilities
1. **KoboToolbox / ODK Ready XLSForm (`config/`):** Complete 50-question instrument covering Demographics (`Q1–Q10`), Water Access (`Q11–Q20`), Sanitation (`Q21–Q30`), Public Health (`Q31–Q40`), and Environmental Resilience (`Q41–Q50`) with skip logic and validation rules.
2. **Automated Data Quality Audit (`02_analyze_50q_survey.py`):** Removes duplicate submissions, standardizes zone text casing, and corrects out-of-range numeric entries.
3. **Epidemiological Risk Modeling:** Estimates adjusted **Odds Ratios (95% CI)** via Logistic Regression to quantify how unimproved water, untreated water, and lack of soap drive 14-day diarrhea incidence.
4. **Household Vulnerability Segmentation:** Uses **K-Means Clustering** to group households into actionable intervention tiers based on water fetch times, supply reliability, clinic distance, satisfaction, and illness burden.

## Quick Start

```bash
pip install -r requirements.txt
python src/01_generate_50q_survey.py
python src/02_analyze_50q_survey.py
python src/03_visualize_50q.py
```
