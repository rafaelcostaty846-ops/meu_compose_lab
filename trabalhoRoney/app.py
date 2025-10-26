from flask import Flask
import mysql.connector
import os
import time

app = Flask(__name__)

def get_env(name, default=None):
    value = os.getenv(name)
    if value is None or value == "":
        return default
    return value

@app.route('/')
def index():
   
    db_host = get_env('DB_HOST', 'db')
    db_user = get_env('DB_USER', 'root')
    db_password = get_env('DB_PASSWORD', '')
    db_name = get_env('DB_NAME', None)

    if db_name is None:
        return "<h2 style='color:red;'>Erro na conexão</h2>", 500

    attempts = 10
    wait_seconds = 2
    last_exception = None

    for i in range(attempts):
        try:
            conn = mysql.connector.connect(
                host=db_host,
                user=db_user,
                password=db_password,
                database=db_name,
                connection_timeout=5
            )
            conn.close()
            return "<h2 style='color:green;'>conexão OK</h2>"
        except mysql.connector.Error as err:
            last_exception = err
            time.sleep(wait_seconds)

  
    return f"<h2 style='color:red;'>Erro na conexão: {last_exception}</h2>", 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
