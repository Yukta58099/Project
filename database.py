import duckdb 

database = "Shopping.db"

def get_con():
    return duckdb.connect(database)

def create_table():
    conn = get_con()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS Purchase (
        p_id INTEGER PRIMARY KEY,
        p_name VARCHAR,
        p_type VARCHAR,
        p_amount DOUBLE,
        p_status VARCHAR
    )
""")
print("Table created successfully.")  
