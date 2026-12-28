from flask import Flask, request, render_template_string
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB_PATH = Path(__file__).with_name("guardai_lab.db")

PAGE = """
<!doctype html>
<html lang="pt-br">
<head><meta charset="utf-8"><title>GuardAI - Laboratório SQLi</title></head>
<body>
  <h1>GuardAI — Laboratório local de SQL Injection</h1>
  <p>Ambiente didático. Use somente em localhost.</p>
  <h2>Login vulnerável (demonstração)</h2>
  <form method="post" action="/login-vulneravel">
    <label>Usuário <input name="username"></label>
    <label>Senha <input name="password" type="password"></label>
    <button type="submit">Testar rota vulnerável</button>
  </form>
  <h2>Login corrigido (consulta parametrizada)</h2>
  <form method="post" action="/login-seguro">
    <label>Usuário <input name="username"></label>
    <label>Senha <input name="password" type="password"></label>
    <button type="submit">Testar rota segura</button>
  </form>
  <p><b>Conta de demonstração:</b> admin / senha123</p>
  <p><a href="/">Voltar ao início</a></p>
  {% if message %}<hr><p><b>Resultado:</b> {{ message }}</p>{% endif %}
</body></html>
"""

def connect():
    return sqlite3.connect(DB_PATH)

def initialize_db():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
        """)
        conn.execute(
            "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
            ("admin", "senha123")
        )

@app.get("/")
def index():
    return render_template_string(PAGE, message="")

@app.post("/login-vulneravel")
def vulnerable_login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    # INTENCIONALMENTE VULNERÁVEL: apenas para demonstração local.
    query = (
        "SELECT id FROM users WHERE username = '"
        + username
        + "' AND password = '"
        + password
        + "'"
    )
    try:
        with connect() as conn:
            row = conn.execute(query).fetchone()
        result = "Acesso concedido (demonstração)." if row else "Credenciais inválidas."
    except sqlite3.Error:
        result = "Erro SQL durante o teste. Consulte o código-fonte do laboratório."
    return render_template_string(PAGE, message=result)

@app.post("/login-seguro")
def secure_login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    with connect() as conn:
        row = conn.execute(
            "SELECT id FROM users WHERE username = ? AND password = ?",
            (username, password)
        ).fetchone()
    result = "Acesso concedido." if row else "Credenciais inválidas."
    return render_template_string(PAGE, message=result)

if __name__ == "__main__":
    initialize_db()
    app.run(host="127.0.0.1", port=5000, debug=False)
