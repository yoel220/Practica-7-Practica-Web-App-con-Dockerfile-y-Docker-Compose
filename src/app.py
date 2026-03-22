from flask import Flask
import mysql.connector
import os
import time

app = Flask(__name__)

def connect_db():
    # Esperar a que MySQL esté listo
    for i in range(10):
        try:
            conn = mysql.connector.connect(
                host=os.environ.get("DB_HOST"),
                user=os.environ.get("DB_USER"),
                password=os.environ.get("DB_PASSWORD"),
                database=os.environ.get("DB_NAME")
            )
            return conn
        except:
            time.sleep(2)
    return None

@app.route('/')
def hello():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT 'Hola Mundo desde MySQL con Docker'")
        result = cursor.fetchone()
        return result[0]
    else:
        return "No se pudo conectar a MySQL"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)