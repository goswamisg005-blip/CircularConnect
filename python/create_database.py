
import sqlite3
from pathlib import Path


# ----------------------------------
# FILE PATHS
# ----------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATABASE_FILE = PROJECT_DIR / "circularconnect.db"
SQL_FILE = PROJECT_DIR / "sql" / "queries.sql"


# ----------------------------------
# MATERIAL-WISE ANALYSIS
# ----------------------------------

def show_material_analysis(cursor):

    cursor.execute("""
        SELECT material, SUM(leftover_quantity) AS total_quantity
        FROM business_waste
        GROUP BY material
        ORDER BY total_quantity DESC
    """)

    print("\n--- MATERIAL-WISE SQL ANALYSIS ---")

    for row in cursor.fetchall():
        print(row)


# ----------------------------------
# REUSE OPPORTUNITIES
# ----------------------------------

def show_reuse_opportunities(cursor):

    cursor.execute("""
        SELECT
            business_name,
            business_type,
            material,
            leftover_quantity,
            unit
        FROM business_waste
        WHERE reuse_potential = 'Yes'
        AND disposal_method = 'Thrown away'
    """)

    print("\n--- REUSE OPPORTUNITIES ---")

    for row in cursor.fetchall():
        print(row)


# ----------------------------------
# MATERIAL DEMAND TABLE
# ----------------------------------

def create_demand_table(cursor):

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS material_demand (
            demand_id INTEGER PRIMARY KEY,
            business_name TEXT,
            business_type TEXT,
            material_needed TEXT,
            required_quantity INTEGER,
            unit TEXT
        )
    """)

    print("\nMaterial demand table created successfully!")


# ----------------------------------
# INSERT DEMONSTRATION DEMAND DATA
# ----------------------------------

def insert_demand_records(cursor):

    demand_records = [
        ("Craft Studio A", "Craft business", "Paper scraps", 15, "kg"),
        ("Packaging Shop A", "Packaging business", "Cardboard", 10, "kg"),
        ("Boutique A", "Clothing business", "Denim scraps", 5, "kg"),
        ("Craft Studio B", "Craft business", "Silk scraps", 4, "kg"),
        ("Textile Studio A", "Textile business", "Polyester fabric", 6, "kg")
    ]

    cursor.execute("DELETE FROM material_demand")

    cursor.executemany("""
        INSERT INTO material_demand
        (business_name, business_type, material_needed, required_quantity, unit)
        VALUES (?, ?, ?, ?, ?)
    """, demand_records)

    print("\nDemonstration demand records inserted!")

    cursor.execute("SELECT COUNT(*) FROM material_demand")

    print("Total demand records:", cursor.fetchone()[0])


# ----------------------------------
# CIRCULARCONNECT MATCHING ENGINE
# ----------------------------------

def run_matching_engine(cursor):

    cursor.execute("""
        SELECT
            w.business_name,
            w.material,
            w.leftover_quantity,
            d.business_name,
            d.required_quantity,
            CASE
                WHEN w.leftover_quantity >= d.required_quantity
                THEN 'Full quantity available'
                ELSE 'Partial quantity available'
            END
        FROM business_waste w
        JOIN material_demand d
            ON LOWER(TRIM(w.material)) = LOWER(TRIM(d.material_needed))
            AND LOWER(TRIM(w.unit)) = LOWER(TRIM(d.unit))
        WHERE w.reuse_potential = 'Yes'
        AND w.disposal_method = 'Thrown away'
    """)

    print("\n--- CIRCULARCONNECT MATCHING RESULTS ---")

    results = cursor.fetchall()

    if results:

        for row in results:
            print(row)

    else:

        print("No matching material requirements found.")


# ----------------------------------
# MAIN PROGRAM
# ----------------------------------

def main():

    connection = None

    try:

        # Check required files
        if not DATABASE_FILE.exists():
            print("Error: CircularConnect database not found.")
            return

        if not SQL_FILE.exists():
            print("Error: SQL queries file not found.")
            return

        # Connect to database
        connection = sqlite3.connect(DATABASE_FILE)

        cursor = connection.cursor()

        print("Connected to CircularConnect database.")

        # Execute SQL script
        with open(SQL_FILE, "r", encoding="utf-8") as file:
            sql_script = file.read()

        cursor.executescript(sql_script)

        print("SQL queries executed successfully.")

        # Run analysis
        show_material_analysis(cursor)

        show_reuse_opportunities(cursor)

        # Create demand table
        create_demand_table(cursor)

        # Insert demonstration data
        insert_demand_records(cursor)

        # Run matching engine
        run_matching_engine(cursor)

        # Save database changes
        connection.commit()

        print("\nCircularConnect SQL analysis completed successfully!")

    except sqlite3.Error as error:

        print("\nDatabase error:", error)

    except FileNotFoundError as error:

        print("\nFile error:", error)

    except Exception as error:

        print("\nUnexpected error:", error)

    finally:

        if connection:
            connection.close()
            print("\nDatabase connection closed.")


# ----------------------------------
# PROGRAM ENTRY POINT
# ----------------------------------

if __name__ == "__main__":
    main()
