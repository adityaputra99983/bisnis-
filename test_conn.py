import os
import psycopg
from decouple import config

database_url = config('DATABASE_URL')
print(f"Testing connection to: {database_url.split('@')[-1]}")

try:
    conn = psycopg.connect(database_url)
    print("Connection successful!")
    conn.close()
except Exception as e:
    print(f"Connection failed: {e}")
