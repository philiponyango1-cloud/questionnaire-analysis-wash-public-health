import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("reports/figures", exist_ok=True)
sns.set_theme(style="whitegrid", font_scale=1.05)

df = pd.read_csv("data/processed/wash_health_survey_clean.csv")
or_df = pd.read_csv("data/processed/diarrhea_odds_ratios.csv")
cluster_df = pd.read_csv("data/processed/cluster_profiles.csv", index_col=0)

# 1. Diverging Stacked Bar Chart for Likert Satisfaction Questions
likert_cols = {
    "q20_water_sat": "Q20: Water Safe & Reliable",
    "q29_mhm_access": "Q29: Menstrual Hygiene Facilities",
    "q30_sanitation_sat": "Q30: Neighborhood Sanitation",
    "q40_healthcare_trust": "Q40: Public Clinic Care Quality",
    "q48_gov_response": "Q48: Outbreak Response Speed",
}
levels = ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]
pct_data = []
for col, label in likert_cols.items():
    counts = df[col].value_counts(normalize=True).reindex(levels, fill_value=0) * 100
    counts.name = label
    pct_data.append(counts)
likert_pct = pd.DataFrame(pct_data)

fig, ax = plt.subplots(figsize=(10, 5.2))
left_offset = -(likert_pct["Strongly Disagree"] + likert_pct["Disagree"] + likert_pct["Neutral"] / 2)
colors = ["#b2182b", "#ef8a62", "#d9d9d9", "#67a9cf", "#2166ac"]

cum = left_offset.copy()
for lvl, color in zip(levels, colors):
    ax.barh(likert_pct.index, likert_pct[lvl], left=cum, color=color, label=lvl, height=0.58)
    cum += likert_pct[lvl]

ax.axvline(0, color="black", linewidth=0.9, linestyle="--")
ax.set_xlabel("Percentage of Respondents (%)")
ax.set_title("Community Satisfaction Across WASH & Health Services (Likert Diverging Distribution)", fontweight="bold")
ax.legend(bbox_to_anchor=(0.5, -0.18), loc="upper center", ncol=5, frameon=False)
plt.tight_layout()
plt.savefig("reports/figures/01_likert_diverging_bars.png", dpi=300, bbox_inches="tight")
plt.close()

# 2. Logistic Regression Forest Plot (Odds Ratios)
fig, ax = plt.subplots(figsize=(9, 4.5))
y_pos = np.arange(len(or_df))
ax.errorbar(
    or_df["Odds_Ratio"],
    y_pos,
    xerr=[or_df["Odds_Ratio"] - or_df["CI_Lower"], or_df["CI_Upper"] - or_df["Odds_Ratio"]],
    fmt="o",
    color="#1b7837",
    ecolor="#1b7837",
    elinewidth=2,
    capsize=4,
    markersize=8,
)
ax.axvline(1.0, color="#d73027", linestyle="--", linewidth=1.2, label="No Effect (OR = 1.0)")
ax.set_yticks(y_pos)
ax.set_yticklabels(or_df["Risk_Factor"])
ax.set_xlabel("Adjusted Odds Ratio (95% Confidence Interval)")
ax.set_title("WASH Risk Factors Predicting 14-Day Household Diarrhea", fontweight="bold")
ax.legend(loc="lower right")
plt.tight_layout()
plt.savefig("reports/figures/02_diarrhea_odds_ratios.png", dpi=300)
plt.close()

# 3. K-Means Cluster Vulnerability Heatmap
metrics = ["q13_fetch_time", "q15_supply_days", "q37_facility_time", "service_sat_index", "total_illnesses", "has_insurance"]
labels = ["Fetch Time (min)", "Supply Days/Wk", "Clinic Time (min)", "Satisfaction (1-5)", "Illness Count", "Insurance Rate"]
raw_vals = cluster_df[metrics]
norm_vals = (raw_vals - raw_vals.min()) / (raw_vals.max() - raw_vals.min() + 1e-9)

fig, ax = plt.subplots(figsize=(10.5, 4.5))
sns.heatmap(
    norm_vals,
    annot=raw_vals.round(2),
    fmt="",
    cmap="YlOrRd",
    xticklabels=labels,
    yticklabels=cluster_df.index,
    cbar_kws={"label": "Normalized Intensity (0-1)"},
    ax=ax,
)
ax.set_title("K-Means Household Vulnerability Segments (Annotated with Actual Means)", fontweight="bold")
plt.tight_layout()
plt.savefig("reports/figures/03_cluster_vulnerability_heatmap.png", dpi=300)
plt.close()

# 4. Disease Prevalence by Residential Setting
prev = df.groupby("q02_setting")[["diarrhea_bin", "malaria_bin", "resp_bin"]].mean().mul(100).reset_index()
prev_melt = prev.melt(id_vars="q02_setting", var_name="Condition", value_name="Prevalence")
prev_melt["Condition"] = prev_melt["Condition"].map({
    "diarrhea_bin": "14-Day Diarrhea",
    "malaria_bin": "30-Day Malaria",
    "resp_bin": "30-Day Respiratory",
})

fig, ax = plt.subplots(figsize=(9.5, 5))
sns.barplot(data=prev_melt, x="q02_setting", y="Prevalence", hue="Condition", palette="Set2", ax=ax)
ax.set_xlabel("Residential Setting")
ax.set_ylabel("Households Reporting Illness (%)")
ax.set_title("Household Disease Burden by Residential Zone", fontweight="bold")
ax.legend(title="Condition")
plt.tight_layout()
plt.savefig("reports/figures/04_disease_by_setting.png", dpi=300)
plt.close()

print("Saved all 4 high-resolution charts to reports/figures/.")
