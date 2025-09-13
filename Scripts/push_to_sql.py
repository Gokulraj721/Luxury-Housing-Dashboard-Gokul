import pandas as pd
from sqlalchemy import create_engine
import pymysql

# Step 1: Load the enriched CSV
csv_path = r"C:\Gokul Important things\luxury_housing_project\Data\Luxury_Housing_Enriched.csv"

try:
    df = pd.read_csv(csv_path, encoding='utf-8')  # Try utf-8 first
except UnicodeDecodeError:
    df = pd.read_csv(csv_path, encoding='ISO-8859-1')  # Fallback if utf-8 fails

print("✅ CSV loaded successfully!")
print(df.head())

# Step 2: Connect to MySQL
try:
    engine = create_engine("mysql+pymysql://root:12345@localhost/luxury_housing_db")
    print("✅ Connected to MySQL database.")
except Exception as e:
    print("❌ Failed to connect to MySQL:", e)
    exit()

# Step 3: Push the data to MySQL
try:
    df.to_sql("luxury_housing", con=engine, if_exists="replace", index=False)
    print("✅ Enriched CSV data successfully transferred to MySQL!")
except Exception as e:
    print("❌ Failed to push data to MySQL:", e)
