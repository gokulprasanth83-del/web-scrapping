import pandas as pd
import mysql.connector

# Load CSV
df = pd.read_csv("cleaned_tv_data.csv")  # your file name

# MySQL Connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",                # your username
    password="root",    # your MySQL password
    database="tv_database"      # your database name
)

cursor = mydb.cursor()

# Create table with your exact columns
cursor.execute("""
    CREATE TABLE IF NOT EXISTS tv_data (
        TV_Name VARCHAR(255),
        Price VARCHAR(50),
        Discount VARCHAR(50),
        Rating VARCHAR(50),
        Reviews VARCHAR(50)
    )
""")

# Insert data correctly (matching your columns)
for _, row in df.iterrows():
    cursor.execute(
        "INSERT INTO tv_data (TV_Name, Price, Discount, Rating, Reviews) VALUES (%s, %s, %s, %s, %s)",
        (row["TV_Name"], row["Price"], row["Discount"], row["Rating"], row["Reviews"])
    )

mydb.commit()
print("✅ CSV uploaded to MySQL successfully!")
