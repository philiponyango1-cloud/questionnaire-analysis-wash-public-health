import os
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
import statsmodels.formula.api as smf
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import CountVectorizer

os.makedirs("data/processed", exist_ok=True)
os.makedirs("reports", exist_ok=True)

df = pd.read_csv("data/raw/wash_health_survey_raw.csv")
raw_count = len(df)

# 1. Data Cleaning & Quality Audit
df = df.drop_duplicates(subset=["respondent_id"], keep="first").copy()
dups_removed = raw_count - len(df)

df["q01_zone"] = df["q01_zone"].astype(str).str.strip().str.title()

age_outliers = ((df["q04_age"] < 18) | (df["q04_age"] > 100)).sum()
df.loc[(df["q04_age"] < 18) | (df["q04_age"] > 100), "q04_age"] = np.nan
df["q04_age"] = df["q04_age"].fillna(df["q04_age"].median())

fetch_outliers = ((df["q13_fetch_time"] < 0) | (df["q13_fetch_time"] > 300)).sum()
df.loc[(df["q13_fetch_time"] < 0) | (df["q13_fetch_time"] > 300), "q13_fetch_time"] = np.nan
df["q13_fetch_time"] = df["q13_fetch_time"].fillna(df["q13_fetch_time"].median())

likert_map = {
    "Strongly Disagree": 1,
    "Disagree": 2,
    "Neutral": 3,
    "Agree": 4,
    "Strongly Agree": 5,
}
likert_cols = ["q20_water_sat", "q29_mhm_access", "q30_sanitation_sat", "q40_healthcare_trust", "q48_gov_response"]
for col in likert_cols:
    df[f"{col}_num"] = df[col].map(likert_map)

df["service_sat_index"] = df[[f"{c}_num" for c in likert_cols]].mean(axis=1)
df["diarrhea_bin"] = (df["q31_diarrhea_14d"] == "Yes").astype(int)
df["malaria_bin"] = (df["q32_malaria_30d"] == "Yes").astype(int)
df["resp_bin"] = (df["q33_resp_30d"] == "Yes").astype(int)
df["total_illnesses"] = df["diarrhea_bin"] + df["malaria_bin"] + df["resp_bin"]
df["unimproved_water"] = df["q11_water_primary"].isin(["Surface water (river/lake/pond)", "Public tap/Water kiosk"]).astype(int)
df["untreated_water"] = (df["q18_water_treat"] == "No").astype(int)
df["poor_soap"] = df["q25_soap_avail"].isin(["Never", "Rarely"]).astype(int)
df["unimproved_sanitation"] = df["q21_toilet_type"].isin(["Uncovered Pit Latrine", "Open Defecation"]).astype(int)
df["has_insurance"] = (df["q39_health_cover"] == "Yes").astype(int)

df.to_csv("data/processed/wash_health_survey_clean.csv", index=False)

# 2. Logistic Regression for 14-Day Diarrhea Odds Ratios
logit_model = smf.logit(
    "diarrhea_bin ~ unimproved_water + untreated_water + poor_soap + unimproved_sanitation",
    data=df,
).fit(disp=False)

or_df = pd.DataFrame({
    "Risk_Factor": ["Unimproved/Kiosk Water", "Untreated Drinking Water", "Never/Rarely Soap Available", "Unimproved Sanitation"],
    "Odds_Ratio": np.exp(logit_model.params[1:].values),
    "CI_Lower": np.exp(logit_model.conf_int().iloc[1:, 0].values),
    "CI_Upper": np.exp(logit_model.conf_int().iloc[1:, 1].values),
    "P_Value": logit_model.pvalues[1:].values,
})
or_df.to_csv("data/processed/diarrhea_odds_ratios.csv", index=False)

# 3. K-Means Household Vulnerability Clustering
cluster_features = ["q13_fetch_time", "q15_supply_days", "q37_facility_time", "service_sat_index", "total_illnesses", "has_insurance"]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df[cluster_features])

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster_id"] = kmeans.fit_predict(X_scaled)

# Order clusters from highest vulnerability (most illnesses) to lowest
order = df.groupby("cluster_id")["total_illnesses"].mean().sort_values(ascending=False).index
cluster_names = {
    order[0]: "Cluster 1: High-Vulnerability WASH Deficit",
    order[1]: "Cluster 2: Moderate-Access Transitional",
    order[2]: "Cluster 3: High-Access Resilient",
}
df["cluster_label"] = df["cluster_id"].map(cluster_names)
df.to_csv("data/processed/wash_health_survey_clean.csv", index=False)

cluster_summary = df.groupby("cluster_label")[cluster_features].mean().round(2)
cluster_summary["Household_Count"] = df.groupby("cluster_label").size()
cluster_summary.to_csv("data/processed/cluster_profiles.csv")

# 4. Open-Text Top Bigrams (Q50)
vec = CountVectorizer(ngram_range=(2, 3), stop_words="english", max_features=8)
X_text = vec.fit_transform(df["q50_open_feedback"].fillna(""))
themes = pd.DataFrame({
    "Theme": vec.get_feature_names_out(),
    "Mentions": np.asarray(X_text.sum(axis=0)).ravel(),
}).sort_values("Mentions", ascending=False)

# 5. Export Markdown Summary Report
report_lines = [
    "# 50-Question WASH & Public Health Survey Analysis Report",
    "",
    "## 1. Data Quality Audit",
    f"- **Raw records ingested:** {raw_count}",
    f"- **Duplicate respondent IDs removed:** {dups_removed}",
    f"- **Outliers corrected (Age & Fetch Time):** {age_outliers + fetch_outliers}",
    f"- **Final validated household sample (N):** {len(df)}",
    "",
    "## 2. Disease Prevalence by Residential Setting (%)",
    df.groupby("q02_setting")[["diarrhea_bin", "malaria_bin", "resp_bin"]].mean().mul(100).round(1).to_markdown(),
    "",
    "## 3. Logistic Regression: Adjusted Odds Ratios for 14-Day Diarrhea",
    or_df.round(3).to_markdown(index=False),
    "",
    "## 4. K-Means Household Vulnerability Segments",
    cluster_summary.to_markdown(),
    "",
    "## 5. Top Community Recommendations (Q50 Text Mining)",
    themes.to_markdown(index=False),
]

with open("reports/analysis_insights.md", "w", encoding="utf-8") as f:
    f.write("\n".join(report_lines))

print("Analysis complete! Saved reports/analysis_insights.md and processed tables.")
