
import os
import pymysql
from dotenv import load_dotenv

load_dotenv()
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "db"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", "root_password_2026"),
    "database": os.getenv("DB_NAME", "cafeteria"),
    "cursorclass": pymysql.cursors.DictCursor,
}


# Funcion para establecer la conexion
def get_connection() -> pymysql.connections.Connection:
    return pymysql.connect(**DB_CONFIG)
