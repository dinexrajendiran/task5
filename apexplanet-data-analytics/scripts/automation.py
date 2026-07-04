import pandas as pd
import os

# Project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# File paths
input_file = os.path.join(BASE_DIR, "data", "SampleSuperstore.csv")
output_file = os.path.join(BASE_DIR, "data", "cleaned_superstore.csv")

# Load dataset
df = pd.read_csv(input_file, encoding="latin1")

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df = df.fillna(0)

# Save cleaned dataset
df.to_csv(output_file, index=False)

# Display KPIs
print("=" * 50)
print("DATA ANALYTICS AUTOMATION REPORT")
print("=" * 50)

print(f"Total Records      : {len(df)}")
print(f"Total Sales        : {df['Sales'].sum():,.2f}")
print(f"Total Profit       : {df['Profit'].sum():,.2f}")
print(f"Total Orders       : {df['Order ID'].nunique()}")
print(f"Total Customers    : {df['Customer ID'].nunique()}")

print("=" * 50)
print("Automation Completed Successfully!")
print(f"Cleaned file saved to: {output_file}")
print("=" * 50)