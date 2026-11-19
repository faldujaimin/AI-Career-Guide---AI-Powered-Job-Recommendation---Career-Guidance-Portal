import sqlite3
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from backend.app.database import engine, Base
import backend.app.models as models

def sync_schema():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    
    # Iterate through all declared models in Base
    for table_name, table in Base.metadata.tables.items():
        c.execute(f"SELECT name FROM sqlite_master WHERE type='table' AND name='{table_name}'")
        if not c.fetchone():
            print(f"Table '{table_name}' does not exist, creating...")
            table.create(bind=engine)
            continue
        
        c.execute(f"PRAGMA table_info({table_name})")
        existing_cols = set(row[1] for row in c.fetchall())
        
        for col in table.columns:
            if col.name not in existing_cols:
                # determine sql type
                col_type = str(col.type)
                print(f"Adding missing column '{col.name}' ({col_type}) to table '{table_name}'")
                try:
                    c.execute(f"ALTER TABLE {table_name} ADD COLUMN {col.name} {col_type} DEFAULT NULL")
                except Exception as e:
                    print(f"Error adding {col.name} to {table_name}: {e}")
                    
    conn.commit()
    conn.close()
    print("Schema synchronization completed.")

if __name__ == "__main__":
    sync_schema()
