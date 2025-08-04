import sqlite3

def init_db():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE employees (id INTEGER, name TEXT, department TEXT)")
    cursor.executemany("INSERT INTO employees VALUES (?, ?, ?)", [
        (1, "Alice", "HR"),
        (2, "Bob", "Engineering"),
        (3, "Charlie", "Sales")
    ])
    conn.commit()
    return conn

def run_query(conn, sql):
    cursor = conn.cursor()
    try:
        cursor.execute(sql)
        return cursor.fetchall()
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    conn = init_db()
    print("SmartSQLChatBot is ready.")
    while True:
        prompt = input("Ask me (or type 'exit'): ")
        if prompt.lower() == "exit":
            break
        # Simulate translation (add LLM in real case)
        sql = input("Enter the SQL to run: ")  # Replace with AI later
        result = run_query(conn, sql)
        print("Result:", result)
