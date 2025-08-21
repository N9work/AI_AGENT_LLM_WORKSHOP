import csv
import sqlite3
import os

def csv_to_sqlite(csv_filepath: str, db_filepath: str, table_name: str):
    """
    Converts data from a CSV file into a SQLite database table.

    Args:
        csv_filepath (str): The path to the input CSV file.
        db_filepath (str): The path to the output SQLite database file.
        table_name (str): The name of the table to create/insert data into.
    """
    if not os.path.exists(csv_filepath):
        print(f"Error: CSV file not found at '{csv_filepath}'")
        return

    conn = None  # Initialize conn to None
    try:
        conn = sqlite3.connect(db_filepath)
        cursor = conn.cursor()

        # Read the CSV headers to determine table columns
        with open(csv_filepath, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            headers = next(reader)  # Get the header row

        # Sanitize headers for SQL column names (replace spaces with underscores)
        # Assuming course_code is always the primary key and TEXT type
        sanitized_headers = [h.strip().replace(' ', '_').replace('.', '_') for h in headers]

        # Construct the CREATE TABLE statement
        # For simplicity, assuming all columns will be TEXT.
        # In a more complex scenario, you might infer types from data.
        columns_sql = []
        for header in sanitized_headers:
            if header == 'course_code':
                columns_sql.append(f"{header} TEXT PRIMARY KEY")
            elif header == 'degree_year' or header == 'degree_semester':
                columns_sql.append(f"{header} INTEGER")
            else:
                columns_sql.append(f"{header} TEXT")
        
        create_table_sql = f"CREATE TABLE IF NOT EXISTS {table_name} ({', '.join(columns_sql)})"
        cursor.execute(create_table_sql)
        print(f"Table '{table_name}' created or already exists in '{db_filepath}'.")

        # Insert data row by row
        with open(csv_filepath, 'r', encoding='utf-8') as f:
            # Use DictReader to map data directly to column names
            dict_reader = csv.DictReader(f)
            
            # Prepare the INSERT statement with placeholders
            insert_columns = ', '.join(sanitized_headers)
            placeholders = ', '.join(['?' for _ in sanitized_headers])
            insert_sql = f"INSERT OR IGNORE INTO {table_name} ({insert_columns}) VALUES ({placeholders})"
            # Using INSERT OR IGNORE to skip rows with existing primary keys

            for i, row_dict in enumerate(dict_reader):
                values = [row_dict[h] for h in headers] # Use original headers for dict key access
                try:
                    cursor.execute(insert_sql, values)
                except sqlite3.Error as e:
                    print(f"Error inserting row {i+2}: {row_dict} - {e}")
                    # Decide whether to continue or break on error
                    continue
            
        conn.commit()
        print(f"Data from '{csv_filepath}' successfully imported into '{db_filepath}'.")

    except FileNotFoundError:
        print(f"Error: CSV file not found at '{csv_filepath}'")
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        if conn:
            conn.rollback() # Rollback changes if an error occurred during transaction
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        if conn:
            conn.close() # Ensure the connection is closed


if __name__ == "__main__":
    # --- Example Usage ---
    csv_file = "courses.csv"
    db_file = "courses.db"
    table_name = "courses"
    
    print(f"Processing {csv_file}...")
    csv_to_sqlite(csv_file, db_file, table_name)
    print("-" * 30)

    # --- Verification (Optional) ---
    print("\nVerifying database content:")
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM {table_name} LIMIT 5")
    rows = cursor.fetchall()
    if rows:
        # Get column names
        cols = [description[0] for description in cursor.description]
        print(cols)
        for row in rows:
            print(row)
    else:
        print("No data found or table does not exist.")

    conn.close()
