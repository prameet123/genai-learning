import os
import psycopg

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:123456789@localhost:5432/ragdb",
)

def get_connection():
    return psycopg.connect(DATABASE_URL)