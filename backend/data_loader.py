import pandas as pd
import os

def load_data():
    base_path = os.path.join(os.path.dirname(__file__), "../data")
    crop_path = os.path.join(base_path, "crop_production.csv")
    rain_path = os.path.join(base_path, "rainfall.csv")

    print("Loading data from:", os.path.abspath(base_path))

    crop_df = pd.read_csv(crop_path, encoding='latin1', engine='python', on_bad_lines='skip')
    rain_df = pd.read_csv(rain_path, encoding='latin1', engine='python', on_bad_lines='skip')

    print("✅ Data loaded successfully!")
    print("Crop Data Sample:")
    print(crop_df.head())

    return crop_df, rain_df
