import psycopg2
import os
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash
from flask import Flask, render_template, request, redirect

load_dotenv()

app = Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(
        host = os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )
    return conn

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/cadastro", methods=["POST"])
def cadastro():
    email = request.form.get("email")
    senha = generate_password_hash(request.form.get("senha"))

    print("Email: ", email)
    print("Senha: ", senha)

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("INSERT INTO usuarios (email, senha) VALUES (%s, %s)",
        (email, senha)
    )

    conn.commit()
    cur.close()
    conn.close()

    return redirect("/")

@app.route("/login", methods=['POST'])
def login():
    email = request.form.get("email")
    senha = request.form.get("senha")

    print("Email informado: ", email)
    print("Senha informada: ", senha)

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT senha FROM usuarios WHERE email = %s", (email,))
    user = cur.fetchone()

    cur.close()
    conn.close()

    if user and check_password_hash(user[0], senha):
        return "Login realizado com sucesso!"
    else:
        return "Email ou senha inválidos!"

if __name__ == "__main__":
    app.run(debug=True)