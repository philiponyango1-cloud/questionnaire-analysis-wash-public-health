import os
import base64
import markdown

os.makedirs("reports", exist_ok=True)

with open("reports/analysis_insights.md", "r", encoding="utf-8") as f:
    md_text = f.read()

body_html = markdown.markdown(md_text, extensions=["tables", "fenced_code"])

figures = [
    ("04_disease_by_setting.png", "Figure 1: Household Disease Burden by Residential Zone"),
    ("02_diarrhea_odds_ratios.png", "Figure 2: WASH Risk Factors Predicting 14-Day Household Diarrhea (Adjusted Odds Ratios)"),
    ("01_likert_diverging_bars.png", "Figure 3: Community Satisfaction Across WASH & Public Health Services"),
    ("03_cluster_vulnerability_heatmap.png", "Figure 4: K-Means Household Vulnerability Segments"),
]

img_blocks = []
for fname, caption in figures:
    fpath = os.path.join("reports", "figures", fname)
    if os.path.exists(fpath):
        with open(fpath, "rb") as img_f:
            b64 = base64.b64encode(img_f.read()).decode("utf-8")
        img_blocks.append(f"""
        <div class="figure-card">
            <img src="data:image/png;base64,{b64}" alt="{caption}">
            <p class="caption">{caption}</p>
        </div>
        """)

full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>50-Question WASH &amp; Public Health Survey Analysis Report</title>
  <style>
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      line-height: 1.6;
      color: #1f2937;
      max-width: 960px;
      margin: 0 auto;
      padding: 2rem 1.25rem;
      background-color: #f9fafb;
    }}
    .container {{
      background: #ffffff;
      padding: 2rem;
      border-radius: 10px;
      box-shadow: 0 1px 4px rgba(0,0,0,0.08);
    }}
    h1 {{
      color: #0f4c81;
      border-bottom: 2px solid #e5e7eb;
      padding-bottom: 0.5rem;
    }}
    h2 {{
      color: #1e3a8a;
      margin-top: 2rem;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 1rem 0 1.5rem 0;
      font-size: 0.95rem;
    }}
    th, td {{
      border: 1px solid #d1d5db;
      padding: 0.6rem 0.75rem;
      text-align: left;
    }}
    th {{
      background-color: #eff6ff;
      color: #1e3a8a;
      font-weight: 600;
    }}
    tr:nth-child(even) {{
      background-color: #f8fafc;
    }}
    .figure-card {{
      margin: 1.75rem 0;
      padding: 1rem;
      border: 1px solid #e5e7eb;
      border-radius: 8px;
      background: #ffffff;
      text-align: center;
    }}
    .figure-card img {{
      max-width: 100%;
      height: auto;
      border-radius: 4px;
    }}
    .caption {{
      font-size: 0.9rem;
      color: #4b5563;
      margin-top: 0.6rem;
      font-weight: 500;
    }}
    footer {{
      margin-top: 2.5rem;
      padding-top: 1rem;
      border-top: 1px solid #e5e7eb;
      font-size: 0.85rem;
      color: #6b7280;
      text-align: center;
    }}
  </style>
</head>
<body>
  <div class="container">
    {body_html}
    <h2>6. Visual Statistical Summary</h2>
    {"".join(img_blocks)}
    <footer>
      Generated automatically by the 50-Question WASH &amp; Public Health Survey Analysis Pipeline |
      <a href="https://github.com/philiponyango1-cloud/questionnaire-analysis-wash-public-health" target="_blank">View Source Repository on GitHub</a>
    </footer>
  </div>
</body>
</html>
"""

with open("reports/walkthrough.html", "w", encoding="utf-8") as out_f:
    out_f.write(full_html)

print("Successfully built self-contained reports/walkthrough.html!")
