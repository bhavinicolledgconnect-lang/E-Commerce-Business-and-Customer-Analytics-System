import sqlite3
import os

# Connect to database
connection = sqlite3.connect("ecommerce.db")
cursor = connection.cursor()

# Read SQL file
sql_file = "SQL/ecommerce_analysis.sql"

with open(sql_file, "r", encoding="utf-8") as file:
    sql_queries = file.read()

# Execute each query separately
queries = sql_queries.split(";")

for i, query in enumerate(queries, start=1):

    if query.strip():

        print("\n================================")
        print(f"QUERY {i} RESULT")
        print("================================")

        cursor.execute(query)

        if cursor.description:
            columns = [column[0] for column in cursor.description]
            print(" | ".join(columns))

            for row in cursor.fetchall():
                print(row)

connection.close()

print("\nSQL ANALYSIS COMPLETED SUCCESSFULLY!")
