import pandas as pd

# Load the dataset

df = pd.read_csv('C:/Gokul Important things/luxury_housing_project/Data/Luxury_Housing_Bangalore.csv')



# Basic inspection
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
df.head()

# Clean 'Ticket_Price_Cr' column
df['Ticket_Price_Cr'] = (
    df['Ticket_Price_Cr']
    .astype(str)
    .str.replace('₹', '', regex=False)
    .str.replace('Cr', '', regex=False)
    .str.replace(',', '', regex=False)
    .astype(float)
)

print(df['Ticket_Price_Cr'].head())
print("Data type:", df['Ticket_Price_Cr'].dtype)

import re

def clean_price(val):
    if pd.isna(val):
        return None
    val = str(val)
    val = re.sub(r'[^\d\.]', '', val)  # Remove ₹, Cr, and junk
    try:
        return float(val)
    except:
        return None

df['Ticket_Price_Cr'] = df['Ticket_Price_Cr'].apply(clean_price)

cols_to_clean = ['Configuration', 'Buyer_Type', 'Possession_Status', 'Sales_Channel']
for col in cols_to_clean:
    df[col] = df[col].str.strip().str.title()

df['Purchase_Quarter'] = pd.to_datetime(df['Purchase_Quarter'], errors='coerce')

# Safely fill missing Amenity_Score with median

median_score = df['Amenity_Score'].median()
df.loc[:, 'Amenity_Score'] = df['Amenity_Score'].fillna(median_score)

# Fill Buyer_Comments with 'No comment'
df.loc[:, 'Buyer_Comments'] = df['Buyer_Comments'].fillna('No comment')

# Convert 'Unit_Size_Sqft' to numeric and flag missing values
df['Unit_Size_Sqft'] = pd.to_numeric(df['Unit_Size_Sqft'], errors='coerce')
df['Missing_Unit_Size'] = df['Unit_Size_Sqft'].isna()

# Clean and fill numeric columns with median
numeric_cols = ['Connectivity_Score', 'Locality_Infra_Score', 'Avg_Traffic_Time_Min']
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')  # Ensure numeric
    median_val = df[col].median()
    df.loc[:, col] = df[col].fillna(median_val)

# Standardize 'NRI_Buyer' to boolean
df['NRI_Buyer'] = df['NRI_Buyer'].str.lower().map({'yes': True, 'no': False})

df['Price_Per_Sqft'] = (df['Ticket_Price_Cr'] * 1e7) / df['Unit_Size_Sqft']

from datetime import datetime

today = pd.Timestamp(datetime.today())
df['Possession_Delay_Months'] = ((df['Purchase_Quarter'] - today) / pd.Timedelta(days=30)).round(1)

df['Is_CXO'] = df['Buyer_Type'] == 'Cxo'
df['Is_Startup_Founder'] = df['Buyer_Type'] == 'Startup Founder'
df['Is_NRI'] = df['NRI_Buyer'] == True

df['Amenity_Connectivity_Ratio'] = df['Amenity_Score'] / df['Connectivity_Score']

df['Traffic_Burden_Index'] = df['Avg_Traffic_Time_Min'] / df['Locality_Infra_Score']

df['Is_Luxury_Tier'] = df['Ticket_Price_Cr'] > 15

df.to_csv("Luxury_Housing_Enriched.csv", index=False)
