import os
import numpy as np
import pandas as pd

os.makedirs("data/raw", exist_ok=True)
np.random.seed(42)
n = 500

settings = np.random.choice(
    ["Urban Informal", "Urban Formal", "Peri-Urban", "Rural"],
    n,
    p=[0.35, 0.20, 0.20, 0.25],
)

zones_map = {
    "Urban Informal": ["Nyalenda A", "Nyalenda B", "Manyatta A", "Obunga"],
    "Urban Formal": ["Milimani", "Tom Mboya", "Polyview", "Mountain View"],
    "Peri-Urban": ["Mamboleo", "Kondele", "Dunga", "Kajulu"],
    "Rural": ["Ahero", "Maseno", "Seme", "Kombewa"],
}
zones = [np.random.choice(zones_map[s]) for s in settings]

water_primary = []
fetch_time = []
supply_days = []
water_treat = []
toilet_type = []
soap_avail = []
drainage_flood = []
facility_time = []
health_cover = []
cooking_fuel = []

for s in settings:
    if s == "Urban Informal":
        water_primary.append(np.random.choice(
            ["Public tap/Water kiosk", "Piped into dwelling", "Bottled/Vended", "Surface water (river/lake/pond)"],
            p=[0.55, 0.15, 0.15, 0.15],
        ))
        fetch_time.append(int(np.clip(np.random.normal(28, 12), 2, 90)))
        supply_days.append(int(np.random.choice([2, 3, 4, 5, 7], p=[0.20, 0.30, 0.25, 0.15, 0.10])))
        water_treat.append(np.random.choice(["Yes", "No"], p=[0.52, 0.48]))
        toilet_type.append(np.random.choice(["VIP Latrine", "Uncovered Pit Latrine", "Flush to septic/pit"], p=[0.45, 0.40, 0.15]))
        soap_avail.append(np.random.choice(["Never", "Rarely", "Sometimes", "Most of the time", "Always"], p=[0.18, 0.25, 0.32, 0.15, 0.10]))
        drainage_flood.append(np.random.choice(["Never", "Rarely", "Occasionally", "Frequently", "Always"], p=[0.05, 0.10, 0.25, 0.35, 0.25]))
        facility_time.append(int(np.clip(np.random.normal(22, 10), 5, 60)))
        health_cover.append(np.random.choice(["Yes", "No"], p=[0.32, 0.68]))
        cooking_fuel.append(np.random.choice(["Charcoal", "Kerosene", "LPG/Gas", "Firewood"], p=[0.45, 0.25, 0.20, 0.10]))
    elif s == "Rural":
        water_primary.append(np.random.choice(
            ["Borehole/Protected well", "Surface water (river/lake/pond)", "Rainwater", "Public tap/Water kiosk"],
            p=[0.35, 0.35, 0.15, 0.15],
        ))
        fetch_time.append(int(np.clip(np.random.normal(45, 20), 5, 140)))
        supply_days.append(int(np.random.choice([2, 3, 4, 5, 7], p=[0.25, 0.25, 0.20, 0.15, 0.15])))
        water_treat.append(np.random.choice(["Yes", "No"], p=[0.45, 0.55]))
        toilet_type.append(np.random.choice(["Uncovered Pit Latrine", "VIP Latrine", "Open Defecation"], p=[0.50, 0.35, 0.15]))
        soap_avail.append(np.random.choice(["Never", "Rarely", "Sometimes", "Most of the time", "Always"], p=[0.20, 0.28, 0.27, 0.15, 0.10]))
        drainage_flood.append(np.random.choice(["Never", "Rarely", "Occasionally", "Frequently", "Always"], p=[0.15, 0.20, 0.30, 0.20, 0.15]))
        facility_time.append(int(np.clip(np.random.normal(52, 22), 10, 150)))
        health_cover.append(np.random.choice(["Yes", "No"], p=[0.28, 0.72]))
        cooking_fuel.append(np.random.choice(["Firewood", "Charcoal", "LPG/Gas"], p=[0.65, 0.25, 0.10]))
    elif s == "Peri-Urban":
        water_primary.append(np.random.choice(
            ["Public tap/Water kiosk", "Borehole/Protected well", "Piped into dwelling", "Rainwater"],
            p=[0.40, 0.25, 0.25, 0.10],
        ))
        fetch_time.append(int(np.clip(np.random.normal(20, 10), 0, 60)))
        supply_days.append(int(np.random.choice([3, 4, 5, 6, 7], p=[0.15, 0.25, 0.25, 0.20, 0.15])))
        water_treat.append(np.random.choice(["Yes", "No"], p=[0.62, 0.38]))
        toilet_type.append(np.random.choice(["VIP Latrine", "Flush to septic/pit", "Uncovered Pit Latrine"], p=[0.45, 0.35, 0.20]))
        soap_avail.append(np.random.choice(["Never", "Rarely", "Sometimes", "Most of the time", "Always"], p=[0.08, 0.15, 0.30, 0.27, 0.20]))
        drainage_flood.append(np.random.choice(["Never", "Rarely", "Occasionally", "Frequently", "Always"], p=[0.15, 0.25, 0.30, 0.20, 0.10]))
        facility_time.append(int(np.clip(np.random.normal(28, 12), 5, 80)))
        health_cover.append(np.random.choice(["Yes", "No"], p=[0.48, 0.52]))
        cooking_fuel.append(np.random.choice(["Charcoal", "LPG/Gas", "Firewood"], p=[0.45, 0.40, 0.15]))
    else:
        water_primary.append(np.random.choice(["Piped into dwelling", "Bottled/Vended"], p=[0.80, 0.20]))
        fetch_time.append(int(np.clip(np.random.normal(2, 3), 0, 15)))
        supply_days.append(int(np.random.choice([5, 6, 7], p=[0.15, 0.25, 0.60])))
        water_treat.append(np.random.choice(["Yes", "No"], p=[0.78, 0.22]))
        toilet_type.append(np.random.choice(["Flush to piped sewer", "Flush to septic/pit"], p=[0.65, 0.35]))
        soap_avail.append(np.random.choice(["Sometimes", "Most of the time", "Always"], p=[0.10, 0.30, 0.60]))
        drainage_flood.append(np.random.choice(["Never", "Rarely", "Occasionally"], p=[0.55, 0.30, 0.15]))
        facility_time.append(int(np.clip(np.random.normal(14, 6), 5, 35)))
        health_cover.append(np.random.choice(["Yes", "No"], p=[0.82, 0.18]))
        cooking_fuel.append(np.random.choice(["LPG/Gas", "Electricity/Biogas", "Charcoal"], p=[0.75, 0.15, 0.10]))

diarrhea_14d = []
malaria_30d = []
resp_30d = []

for i in range(n):
    p_diar = 0.08
    if water_primary[i] in ["Surface water (river/lake/pond)", "Public tap/Water kiosk"]:
        p_diar += 0.14
    if water_treat[i] == "No":
        p_diar += 0.12
    if soap_avail[i] in ["Never", "Rarely"]:
        p_diar += 0.14
    if toilet_type[i] in ["Uncovered Pit Latrine", "Open Defecation"]:
        p_diar += 0.10
    diarrhea_14d.append("Yes" if np.random.rand() < min(p_diar, 0.85) else "No")

    p_mal = 0.12
    if drainage_flood[i] in ["Frequently", "Always"]:
        p_mal += 0.22
    if settings[i] in ["Urban Informal", "Rural"]:
        p_mal += 0.08
    malaria_30d.append("Yes" if np.random.rand() < min(p_mal, 0.85) else "No")

    p_resp = 0.14
    if cooking_fuel[i] in ["Firewood", "Charcoal"]:
        p_resp += 0.16
    resp_30d.append("Yes" if np.random.rand() < min(p_resp, 0.85) else "No")

likert_opts = ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]

def sample_likert(setting_val):
    if setting_val == "Urban Formal":
        return np.random.choice(likert_opts, p=[0.05, 0.10, 0.20, 0.40, 0.25])
    elif setting_val == "Peri-Urban":
        return np.random.choice(likert_opts, p=[0.12, 0.22, 0.26, 0.28, 0.12])
    else:
        return np.random.choice(likert_opts, p=[0.24, 0.31, 0.22, 0.16, 0.07])

children_u5 = np.random.choice([0, 1, 2, 3], n, p=[0.35, 0.35, 0.22, 0.08])
hh_size = children_u5 + np.random.randint(1, 7, n)

df = pd.DataFrame({
    "respondent_id": [f"HH_{i:04d}" for i in range(1, n + 1)],
    "q01_zone": zones,
    "q02_setting": settings,
    "q03_gender": np.random.choice(["Female", "Male", "Prefer not to say"], n, p=[0.58, 0.41, 0.01]),
    "q04_age": np.random.randint(19, 78, n),
    "q05_hh_head": np.random.choice(["Yes", "No"], n, p=[0.62, 0.38]),
    "q06_hh_size": hh_size,
    "q07_children_u5": children_u5,
    "q08_education": np.random.choice(["None", "Primary", "Secondary", "Tertiary/Vocational", "University"], n, p=[0.08, 0.27, 0.35, 0.18, 0.12]),
    "q09_income_source": np.random.choice(["Formal Employment", "Small Business/Trade", "Casual Labor", "Agriculture/Fishing", "Remittances/Other"], n, p=[0.20, 0.30, 0.26, 0.16, 0.08]),
    "q10_monthly_income": np.random.choice(["< 5,000", "5,000-14,999", "15,000-29,999", "30,000-59,999", "60,000+"], n, p=[0.22, 0.34, 0.24, 0.13, 0.07]),
    "q11_water_primary": water_primary,
    "q12_water_dry": np.random.choice(["Yes", "No"], n, p=[0.46, 0.54]),
    "q13_fetch_time": fetch_time,
    "q14_water_collector": np.random.choice(["Adult Woman", "Adult Man", "Female Child (<18)", "Male Child (<18)", "Delivered/Piped"], n, p=[0.48, 0.14, 0.12, 0.06, 0.20]),
    "q15_supply_days": supply_days,
    "q16_outage_30d": np.random.choice(["Yes", "No"], n, p=[0.54, 0.46]),
    "q17_water_spend": np.random.randint(0, 1200, n),
    "q18_water_treat": water_treat,
    "q19_treat_method": [np.random.choice(["Chlorine/WaterGuard", "Boiling", "Ceramic/Biosand Filter", "Solar Disinfection (SODIS)"], p=[0.52, 0.35, 0.09, 0.04]) if t == "Yes" else "Not Applicable" for t in water_treat],
    "q20_water_sat": [sample_likert(s) for s in settings],
    "q21_toilet_type": toilet_type,
    "q22_toilet_shared": [np.random.choice(["Yes", "No"], p=[0.65, 0.35]) if t != "Open Defecation" else "No" for t in toilet_type],
    "q23_shared_count": np.random.randint(2, 18, n),
    "q24_handwash_station": np.random.choice(["Yes", "No"], n, p=[0.56, 0.44]),
    "q25_soap_avail": soap_avail,
    "q26_child_feces": [np.random.choice(["Put/rinsed into toilet", "Buried", "Thrown into garbage", "Left in the open"], p=[0.55, 0.15, 0.20, 0.10]) if c > 0 else "No children under 5" for c in children_u5],
    "q27_solid_waste": np.random.choice(["County/Private collection", "Communal dump site", "Burning", "Burying", "Dumping in drain/river"], n, p=[0.30, 0.28, 0.22, 0.08, 0.12]),
    "q28_drainage_flood": drainage_flood,
    "q29_mhm_access": [sample_likert(s) for s in settings],
    "q30_sanitation_sat": [sample_likert(s) for s in settings],
    "q31_diarrhea_14d": diarrhea_14d,
    "q32_malaria_30d": malaria_30d,
    "q33_resp_30d": resp_30d,
    "q34_chronic_illness": np.random.choice(["Yes", "No"], n, p=[0.22, 0.78]),
    "q35_bednet_use": np.random.choice(["Yes, all members", "Some members", "No one", "Do not own a net"], n, p=[0.52, 0.26, 0.12, 0.10]),
    "q36_health_facility": np.random.choice(["Public Dispensary/Health Center", "Public Hospital", "Private Clinic", "Pharmacy/Chemist", "Traditional/Home Care"], n, p=[0.42, 0.22, 0.16, 0.16, 0.04]),
    "q37_facility_time": facility_time,
    "q38_care_barrier": np.random.choice(["Cost of consultation/drugs", "Distance/Transport", "Long waiting times", "Drug stock-outs", "No barriers"], n, p=[0.34, 0.18, 0.20, 0.16, 0.12]),
    "q39_health_cover": health_cover,
    "q40_healthcare_trust": [sample_likert(s) for s in settings],
    "q41_cooking_fuel": cooking_fuel,
    "q42_smoke_vent": [np.random.choice(["Yes", "No"], p=[0.38, 0.62]) if f in ["Firewood", "Charcoal"] else "Uses clean fuel (LPG/Electric)" for f in cooking_fuel],
    "q43_food_worry": np.random.choice(["Never", "Rarely (1-2 times)", "Sometimes (3-10 times)", "Often (>10 times)"], n, p=[0.22, 0.26, 0.32, 0.20]),
    "q44_meal_skip": np.random.choice(["Yes", "No"], n, p=[0.36, 0.64]),
    "q45_climate_shock": np.random.choice(["Flooding", "Drought/Water shortage", "Extreme heat", "Crop/Livestock disease", "None"], n, p=[0.32, 0.28, 0.15, 0.10, 0.15]),
    "q46_chp_visit": np.random.choice(["Yes", "No"], n, p=[0.44, 0.56]),
    "q47_info_channel": np.random.choice(["Community Health Promoters", "Radio/TV", "Chief/Baraza", "Social Media/WhatsApp", "Religious Leaders"], n, p=[0.36, 0.28, 0.16, 0.14, 0.06]),
    "q48_gov_response": [sample_likert(s) for s in settings],
    "q49_priority_need": np.random.choice(["Clean Piped Water", "Sewerage & Drainage", "Primary Healthcare Clinics", "Garbage Collection", "Youth Employment"], n, p=[0.34, 0.24, 0.20, 0.12, 0.10]),
    "q50_open_feedback": np.random.choice([
        "Extend piped water lines and reduce kiosk water tariffs in informal settlements",
        "Unblock stormwater drainage trenches before rainy season to curb malaria breeding",
        "Ensure regular chlorine supply and community health promoter home visits",
        "Stock essential medicines at local dispensaries and shorten clinic waiting times",
        "Improve weekly county garbage collection and build shared ventilated latrines",
        "Provide subsidized clean cooking gas and water purification tablets for low income families",
    ], n),
})

# Inject realistic data collection flaws for demonstration
df.loc[4, "q01_zone"] = "  nyalenda a "
df.loc[15, "q01_zone"] = "MILIMANI "
df.loc[8, "q04_age"] = 240
df.loc[22, "q13_fetch_time"] = -15
df = pd.concat([df, df.iloc[[0, 12, 45, 88]]], ignore_index=True)

df.to_csv("generated/wash_health_survey_raw.csv", index=False)
print("Generated raw dataset:", df.shape)
