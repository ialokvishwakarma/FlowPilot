import sqlite3

conn = sqlite3.connect("flowpilot.db")
cursor = conn.cursor()

columns = {
    "intent": "VARCHAR(100)",
    "category": "VARCHAR(100)",
    "summary": "TEXT",
    "recommended_action": "TEXT"
}

existing = {
    row[1] for row in cursor.execute("PRAGMA table_info(leads)")
}

for column, data_type in columns.items():
    if column not in existing:
        cursor.execute(
            f"ALTER TABLE leads ADD COLUMN {column} {data_type}"
        )

conn.commit()
conn.close()

print("Database migration completed.")