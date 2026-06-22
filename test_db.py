import mysql.connector
import sys
import os
from dotenv import load_dotenv

# Load configuration
load_dotenv()

db_password = os.getenv("DB_PASSWORD", "root")

print("Testing mysql.connector with user 'root' and password from environment...")
try:
    conn = mysql.connector.connect(host='127.0.0.1', user='root', password=db_password)
    print("Success! Connected using mysql-connector.")
    conn.close()
    # sys.exit(0)
except Exception as e:
    print("Failed to connect:", e)
    sys.exit(1)
