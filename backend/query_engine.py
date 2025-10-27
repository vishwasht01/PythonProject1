import pandas as pd
from data_loader import load_data

crop_df, rain_df = load_data()

def process_question(q):
    q = q.lower()
    sources = []

    if "rainfall" in q and "compare" in q:
        # Example: "compare rainfall in kerala and karnataka for last 5 years"
        states = ["kerala", "karnataka"]
        years = rain_df['Year'].max() - 4
        df = rain_df[rain_df['State'].isin([s.title() for s in states]) & (rain_df['Year'] >= years)]
        result = df.groupby('State')['Rainfall'].mean().round(2)
        answer = f"Avg annual rainfall (last 5 years): Kerala: {result.get('Kerala','N/A')} mm, Karnataka: {result.get('Karnataka','N/A')} mm."
        sources.append("Rainfall dataset - data.gov.in")
        return answer, sources

    elif "top" in q and "crop" in q:
        # Example: "top 3 crops in karnataka in 2022"
        import re
        match = re.search(r"top (\d+)", q)
        M = int(match.group(1)) if match else 3
        state = "karnataka"
        year = 2022

        df = crop_df[(crop_df['State'].str.lower()==state) & (crop_df['Year']==year)]
        top_crops = df.groupby('Crop')['Production'].sum().sort_values(ascending=False).head(M)
        crops_str = ", ".join(top_crops.index)
        answer = f"Top {M} crops in {state.title()} ({year}): {crops_str}."
        sources.append("Crop Production dataset - data.gov.in")
        return answer, sources

    else:
        return "Sorry, I can only handle simple rainfall or crop queries in this prototype.", []
