
import sqlite3

# Connect to CircularConnect database
connection = sqlite3.connect("../circularconnect.db")

# Read SQL queries from file
with open("../sql/queries.sql", "r") as file:
    sql_script = file.read()

# Execute SQL queries
cursor = connection.cursor()
cursor.executescript(sql_script)

# Run a query and display material-wise results
cursor.execute("""
    SELECT material, SUM(leftover_quantity) AS total_quantity
    FROM business_waste
    GROUP BY material
    ORDER BY total_quantity DESC
""")

print("\n--- MATERIAL-WISE SQL ANALYSIS ---")

for row in cursor.fetchall():
    print(row)

# Find reusable materials being thrown away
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


# Create material demand table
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

connection.commit()

print("\nMaterial demand table created successfully!")

# Insert demonstration material demand records

demand_records = [
    ("Craft Studio A", "Craft business", "Paper scraps", 15, "kg"),
    ("Packaging Shop A", "Packaging business", "Cardboard", 10, "kg"),
    ("Boutique A", "Clothing business", "Denim scraps", 5, "kg"),
    ("Craft Studio B", "Craft business", "Silk scraps", 4, "kg"),
    ("Textile Studio A", "Textile business", "Polyester fabric", 6, "kg")
]
cursor.execute("DELETE FROM material_demand;")
cursor.executemany("""
    INSERT INTO material_demand
    (business_name, business_type, material_needed, required_quantity, unit)
    VALUES (?, ?, ?, ?, ?)
""", demand_records)

connection.commit()

print("\nDemonstration demand records inserted!")

cursor.execute("SELECT COUNT(*) FROM material_demand")
print("Total demand records:", cursor.fetchone()[0])

# Run the CircularConnect matching engine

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

for row in cursor.fetchall():
    print(row)

connection.close()

