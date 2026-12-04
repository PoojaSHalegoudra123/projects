import sqlite3
from tabulate import tabulate

def display_database_info():
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()

    # Get list of all tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    print("\n=== Database Structure and Contents ===\n")

    for table in tables:
        table_name = table[0]
        print(f"\n📋 Table: {table_name}")
        print("=" * (len(table_name) + 8))

        # Get column information
        cursor.execute(f"PRAGMA table_info('{table_name}')")
        columns = cursor.fetchall()
        print("\nColumns:")
        column_info = [[col[1], col[2], "Primary Key" if col[5] == 1 else ""] for col in columns]
        print(tabulate(column_info, headers=["Column Name", "Type", "Key"], tablefmt="grid"))

        # Get table contents
        cursor.execute(f"SELECT * FROM {table_name}")
        rows = cursor.fetchall()
        if rows:
            print("\nContents:")
            headers = [col[1] for col in columns]
            print(tabulate(rows, headers=headers, tablefmt="grid"))
        else:
            print("\nNo data in this table.")
        print("\n" + "-" * 50)

    conn.close()

if __name__ == "__main__":
    try:
        display_database_info()
    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")