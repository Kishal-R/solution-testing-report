import psycopg2

# --- Step 1: Connect to PostgreSQL ---
try:
    conn = psycopg2.connect(
        host="localhost",
        database="testdb",     # your DB name
        user="postgres",       # your username
        password="tiger",  # your password
        port="5432"
    )
    print("✅ Connected to PostgreSQL successfully!")

except Exception as e:
    print("❌ Error connecting to PostgreSQL:", e)
    exit()

# --- Step 2: Create a Cursor ---
cur = conn.cursor()

# --- Step 3: Create a Table (if not exists) ---
create_table_query = """
CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    age INT
);
"""
cur.execute(create_table_query)
conn.commit()
print("✅ Table created (if not exists).")

# --- Step 4: Insert Data ---
insert_query = "INSERT INTO students (name, age) VALUES (%s, %s)"
data = [
    ("Alice", 22),
    ("Bob", 20),
    ("Charlie", 23)
]
cur.executemany(insert_query, data)
conn.commit()
print("✅ Data inserted successfully.")

# --- Step 5: Retrieve Data ---
cur.execute("SELECT * FROM students;")
rows = cur.fetchall()

print("\n🎓 Student Records:")
for row in rows:
    print(row)

# --- Step 6: Clean Up ---
cur.close()
conn.close()
print("\n🔒 Connection closed.")
