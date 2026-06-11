from flask import Flask, request, render_template
import psycopg2
import os

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("POSTGRES_DB", "testdb")
DB_USER = os.getenv("POSTGRES_USER", "user")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "password")

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("INSERT INTO users (name) VALUES (%s)", (name,))
        conn.commit()

        cur.close()
        conn.close()

    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)