import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def connect_db():
    # Membuka koneksi MySQL berdasarkan pengaturan file .env.
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "gmki_db"),
    )

def query_all(sql, values=()):
    connection = connect_db()
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(sql, values)
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()

def query_one(sql, values=()):
    connection = connect_db()
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(sql, values)
        return cursor.fetchone()
    finally:
        cursor.close()
        connection.close()

def change_data(sql, values=()):
    connection = connect_db()
    cursor = connection.cursor()
    try:
        cursor.execute(sql, values)
        connection.commit()
        return cursor.lastrowid
    finally:
        cursor.close()
        connection.close()
