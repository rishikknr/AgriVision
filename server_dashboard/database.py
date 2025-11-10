import sqlite3
import time

DB_PATH = 'agrivision_data.db'

def init_db():
    """Initializes the SQLite database and creates the data table."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp REAL,
            device_id TEXT,
            soil_moisture REAL,
            soil_temp REAL,
            soil_ec REAL,
            air_temp REAL,
            air_humidity REAL,
            crop_status TEXT,
            confidence REAL
        )
    """)
    conn.commit()
    conn.close()
    print(f"Database initialized at {DB_PATH}")

def insert_data(data):
    """Inserts a new record into the sensor_data table."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Ensure all keys are present, using default values if missing
    keys = [
        'timestamp', 'device_id', 'soil_moisture', 'soil_temp', 'soil_ec',
        'air_temp', 'air_humidity', 'crop_status', 'confidence'
    ]
    values = [data.get(k, None) for k in keys]
    
    placeholders = ', '.join(['?'] * len(keys))
    sql = f"INSERT INTO sensor_data ({', '.join(keys)}) VALUES ({placeholders})"
    
    try:
        cursor.execute(sql, values)
        conn.commit()
        # print("Data inserted successfully.")
    except Exception as e:
        print(f"Error inserting data: {e}")
    finally:
        conn.close()

def get_latest_data(limit=10):
    """Retrieves the latest sensor data records."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sensor_data ORDER BY timestamp DESC LIMIT ?", (limit,))
    rows = cursor.fetchall()
    
    # Get column names for easy dictionary conversion
    cols = [description[0] for description in cursor.description]
    
    conn.close()
    
    # Convert list of tuples to list of dictionaries
    data = [dict(zip(cols, row)) for row in rows]
    return data

# Initialize the database when the module is imported
init_db()

# --- End of server_dashboard/database.py ---
