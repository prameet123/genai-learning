import os
import psycopg

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://raguser:local_dev_password@localhost:5433/ragdb",
)

def get_connection():
    return psycopg.connect(DATABASE_URL)