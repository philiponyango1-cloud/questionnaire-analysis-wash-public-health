# 50-Question WASH & Public Health Survey Analysis Report

## 1. Data Quality Audit
- **Raw records ingested:** 504
- **Duplicate respondent IDs removed:** 4
- **Outliers corrected (Age & Fetch Time):** 2
- **Final validated household sample (N):** 500

## 2. Disease Prevalence by Residential Setting (%)
| q02_setting    |   diarrhea_bin |   malaria_bin |   resp_bin |
|:---------------|---------------:|--------------:|-----------:|
| Peri-Urban     |           30.9 |          17.5 |       25.8 |
| Rural          |           34.4 |          26   |       22.9 |
| Urban Formal   |           15.1 |          12.9 |       22.6 |
| Urban Informal |           36.9 |          33.5 |       16.2 |

## 3. Logistic Regression: Adjusted Odds Ratios for 14-Day Diarrhea
| Risk_Factor                 |   Odds_Ratio |   CI_Lower |   CI_Upper |   P_Value |
|:----------------------------|-------------:|-----------:|-----------:|----------:|
| Unimproved/Kiosk Water      |        2.124 |      1.414 |      3.19  |     0     |
| Untreated Drinking Water    |        2.308 |      1.543 |      3.453 |     0     |
| Never/Rarely Soap Available |        1.91  |      1.252 |      2.912 |     0.003 |
| Unimproved Sanitation       |        1.506 |      0.995 |      2.279 |     0.053 |

## 4. K-Means Household Vulnerability Segments
| cluster_label                              |   q13_fetch_time |   q15_supply_days |   q37_facility_time |   service_sat_index |   total_illnesses |   has_insurance |   Household_Count |
|:-------------------------------------------|-----------------:|------------------:|--------------------:|--------------------:|------------------:|----------------:|------------------:|
| Cluster 1: High-Vulnerability WASH Deficit |            33    |              3.81 |               35.08 |                2.57 |              0.89 |            0    |               244 |
| Cluster 2: Moderate-Access Transitional    |            29.59 |              3.69 |               32.41 |                2.63 |              0.69 |            1    |               118 |
| Cluster 3: High-Access Resilient           |             6.98 |              6.33 |               15.79 |                3.58 |              0.62 |            0.84 |               138 |

## 5. Top Community Recommendations (Q50 Text Mining)
| Theme                     |   Mentions |
|:--------------------------|-----------:|
| chlorine supply           |        100 |
| chlorine supply community |        100 |
| community health          |        100 |
| community health promoter |        100 |
| ensure regular            |        100 |
| ensure regular chlorine   |        100 |
| health promoter           |        100 |
| health promoter home      |        100 |