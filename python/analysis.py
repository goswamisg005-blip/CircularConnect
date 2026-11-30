
import pandas as pd

# Load our CircularConnect dataset
df = pd.read_csv("../data/circularconnect_sample.csv")

# Display first five records
print("\n--- FIRST FIVE RECORDS ---")
print(df.head())

# Count total records
print("\n--- TOTAL RECORDS ---")
print(len(df))

# Calculate total leftover material
total = df["leftover_quantity"].sum()
print("\n--- TOTAL LEFTOVER MATERIAL ---")
print(total, "kg")

# Calculate material-wise leftover quantities
print("\n--- MATERIAL-WISE ANALYSIS ---")
material_analysis = df.groupby("material")["leftover_quantity"].sum()
print(material_analysis)

# DATA QUALITY CHECK

print("\n--- DATA INFORMATION ---")
df.info()

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())

print("\n--- COLUMN DATA TYPES ---")
print(df.dtypes)

# DATA CLEANING AND VALIDATION

# Remove extra spaces from text columns
text_columns = [
    "business_name",
    "business_type",
    "material",
    "unit",
    "reuse_potential",
    "disposal_method"
]

for column in text_columns:
    df[column] = df[column].str.strip()

# Check unique record IDs
print("\n--- UNIQUE RECORD ID CHECK ---")
print("Unique IDs:", df["record_id"].nunique())
print("Total records:", len(df))

# Check for invalid quantities
print("\n--- QUANTITY VALIDATION ---")
print("Zero or negative quantities:", (df["leftover_quantity"] <= 0).sum())

# Check for invalid estimated values
print("\n--- VALUE VALIDATION ---")
print("Negative estimated values:", (df["estimated_value_inr"] < 0).sum())

print("\nDATA CLEANING COMPLETED!")

import matplotlib.pyplot as plt

# MATERIAL-WISE LEFTOVER QUANTITY CHART

material_analysis = df.groupby("material")["leftover_quantity"].sum()

plt.figure(figsize=(10, 6))

material_analysis.sort_values().plot(
    kind="bar",
    title="CircularConnect - Leftover Material Analysis",
    xlabel="Material Type",
    ylabel="Leftover Quantity (kg)"
)

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Save the chart
plt.savefig("../material_analysis.png")

# Display the chart
plt.show()
