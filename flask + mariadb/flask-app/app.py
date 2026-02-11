from flask import Flask
import os
import pymysql

app = Flask(__name__)

def db_conn():
    return pymysql.connect(
        host=os.getenv("DB_HOST", "mariadb"),
        user=os.getenv("DB_USER", "lksuser"),
        password=os.getenv("DB_PASS", "lkspass123"),
        database=os.getenv("DB_NAME", "lksdb"),
        connect_timeout=5
    )

@app.route("/")
def home():
    return "OK - Flask on Docker (WEB2) + MariaDB"

@app.route("/db")
def db_test():
    conn = db_conn()
    cur = conn.cursor()
    cur.execute("SELECT NOW();")
    now = cur.fetchone()[0]
    cur.execute("CREATE TABLE IF NOT EXISTS ping (id INT AUTO_INCREMENT PRIMARY KEY, t TIMESTAMP DEFAULT CURRENT_TIMESTAMP);")
    cur.execute("INSERT INTO ping() VALUES ();")
    conn.commit()
    cur.execute("SELECT COUNT(*) FROM ping;")
    count = cur.fetchone()[0]
    cur.close()
    conn.close()
    return {"db_time": str(now), "rows_in_ping": count}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
