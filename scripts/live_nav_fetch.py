import requests
import pandas as pd
import os

# Create raw data folder if it doesn't exist
os.makedirs("data/raw", exist_ok=True)

# Mutual Fund Scheme Codes
schemes = {
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

BASE_URL = "https://api.mfapi.in/mf/"

for fund_name, scheme_code in schemes.items():

    print(f"\nFetching {fund_name} ({scheme_code})...")

    try:
        response = requests.get(
            f"{BASE_URL}{scheme_code}",
            timeout=30
        )

        response.raise_for_status()

        json_data = response.json()

        nav_df = pd.DataFrame(json_data["data"])

        nav_df["scheme_code"] = scheme_code
        nav_df["fund_name"] = fund_name

        file_path = f"data/raw/{fund_name}_nav.csv"

        nav_df.to_csv(file_path, index=False)

        print(f"Saved successfully: {file_path}")
        print(f"Records downloaded: {len(nav_df)}")

    except Exception as e:
        print(f"Error downloading {fund_name}: {e}")

print("\nAll downloads completed.")