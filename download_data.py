from ucimlrepo import fetch_ucirepo
import os
import pandas as pd

# Create data folder if not exists
os.makedirs('data', exist_ok=True)

# Fetch from UCI ML Repository (Online Retail, ID=352)
print("Downloading dataset from UCI...")
retail = fetch_ucirepo(id=352)

# Extract dataframe
df = retail.data.features

# Preview
print("✅ Download complete!")
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("\nFirst 3 rows:")
print(df.head(3))
print("\nMissing values:")
print(df.isnull().sum())

# Save raw copy
df.to_csv('data/raw_online_retail.csv', index=False)
print("\n✅ Saved → data/raw_online_retail.csv")