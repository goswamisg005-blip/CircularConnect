
import pandas as pd
import sqlite3

# Read CircularConnect CSV data
df = pd.read_csv("../data/circularconnect_sample.csv")

# Connect to SQLite database
connection = sqlite3.connect("../circularconnect.db")

# Create a SQL table and insert the CSV records
df.to_sql("business_waste", connection, if_exists="replace", index=False)

print("CircularConnect database created successfully!")

# Check how many records were inserted
cursor = connection.cursor()
cursor.execute("SELECT COUNT(*) FROM business_waste")

print("Total records inserted:", cursor.fetchone()[0])

connection.close()
