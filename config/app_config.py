import os
import traceback

import psycopg
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv('DB_HOST')
DB_PORT = os.getenv('DB_PORT')
DB_NAME = os.getenv('DB_NAME')
DB_USER = os.getenv('DB_USER')
DB_PASS = os.getenv('DB_PASS')

def conectar_db():
    """ Conexión a BD PostgreSQL (Supabase) """
    try:
        conn = psycopg.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASS
        )

        return conn
    except Exception as e:
        print("[ERROR] No se pudo conectar a BD:")
        traceback.print_exc()
        return None