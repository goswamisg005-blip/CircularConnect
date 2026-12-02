
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# ----------------------------------
# FILE PATHS
# ----------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "data" / "circularconnect_sample.csv"
CHART_FILE = PROJECT_DIR / "material_analysis.png"


# ----------------------------------
# MAIN ANALYSIS
# ----------------------------------

def main():

    try:
        # Load dataset
        df = pd.read_csv(DATA_FILE)

        print("\n--- CIRCULARCONNECT DATA ANALYSIS ---")

        # Check required columns
        required_columns = [
            "record_id",
            "material",
            "leftover_quantity",
            "estimated_value_inr"
        ]

        missing_columns = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing_columns:
            print("Missing required columns:", missing_columns)
            return

        # First five records
        print("\n--- FIRST FIVE RECORDS ---")
        print(df.head())

        # Total records
        print("\n--- TOTAL RECORDS ---")
        print(len(df))

        # Total leftover material
        total = df["leftover_quantity"].sum()

        print("\n--- TOTAL LEFTOVER MATERIAL ---")
        print(total, "kg")

        # Material-wise analysis
        material_analysis = (
            df.groupby("material")["leftover_quantity"].sum()
        )

        print("\n--- MATERIAL-WISE ANALYSIS ---")
        print(material_analysis)

        # ----------------------------------
        # DATA QUALITY CHECK
        # ----------------------------------

        print("\n--- DATA INFORMATION ---")
        df.info()

        print("\n--- MISSING VALUES ---")
        print(df.isnull().sum())

        print("\n--- DUPLICATE RECORDS ---")
        print(df.duplicated().sum())

        print("\n--- COLUMN DATA TYPES ---")
        print(df.dtypes)

        # ----------------------------------
        # DATA CLEANING AND VALIDATION
        # ----------------------------------

        text_columns = [
            "business_name",
            "business_type",
            "material",
            "unit",
            "reuse_potential",
            "disposal_method"
        ]

        for column in text_columns:

            if column in df.columns:
                df[column] = (
                    df[column].astype("string").str.strip()
                )

        # Unique record IDs
        print("\n--- UNIQUE RECORD ID CHECK ---")
        print("Unique IDs:", df["record_id"].nunique())
        print("Total records:", len(df))

        # Quantity validation
        print("\n--- QUANTITY VALIDATION ---")
        print(
            "Zero or negative quantities:",
            (df["leftover_quantity"] <= 0).sum()
        )

        # Estimated value validation
        print("\n--- VALUE VALIDATION ---")
        print(
            "Negative estimated values:",
            (df["estimated_value_inr"] < 0).sum()
        )

        print("\nDATA CLEANING COMPLETED!")

        # ----------------------------------
        # MATERIAL ANALYSIS CHART
        # ----------------------------------

        material_analysis = (
            df.groupby("material")["leftover_quantity"].sum()
        )

        plt.figure(figsize=(10, 6))

        material_analysis.sort_values().plot(
            kind="bar",
            title="CircularConnect - Leftover Material Analysis",
            xlabel="Material Type",
            ylabel="Leftover Quantity (kg)"
        )

        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()

        # Save chart
        plt.savefig(CHART_FILE)

        print("\nChart saved successfully:", CHART_FILE)

        # Display chart
        plt.show()
        plt.close()

    except FileNotFoundError:
        print("Error: Dataset file was not found.")
        print("Expected location:", DATA_FILE)

    except Exception as error:
        print("An error occurred:", error)


# ----------------------------------
# PROGRAM ENTRY POINT
# ----------------------------------

if __name__ == "__main__":
    main()
