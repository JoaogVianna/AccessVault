import hashlib
import hmac
import os
import sqlite3
from datetime import datetime

banco = sqlite3.connect(os.path.join(os.path.dirname(os.path.abspath(__file__)), "usuarios.db"))


def criar_tabelas():
    banco.execute("CREATE TABLE IF NOT EXISTS usuarios (nome TEXT PRIMARY KEY, senha TEXT)")
    banco.execute("CREATE TABLE IF NOT EXISTS acessos (id INTEGER PRIMARY KEY, nome TEXT)")
    colunas = [c[1] for c in banco.execute("PRAGMA table_info(acessos)")]
    if "data_hora" not in colunas:
        banco.execute("ALTER TABLE acessos ADD COLUMN data_hora TEXT")
    banco.commit()


def gerar_hash(senha, salt):
    return hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, 600_000)


def cadastrar(nome, senha):
    salt = os.urandom(16)
    try:
        banco.execute("INSERT INTO usuarios VALUES (?, ?)", (nome, salt + gerar_hash(senha, salt)))
        banco.commit()
        return True
    except sqlite3.IntegrityError:
        return False


def entrar(nome, senha):
    linha = banco.execute("SELECT senha FROM usuarios WHERE nome = ?", (nome,)).fetchone()
    if linha is None:
        return False
    return hmac.compare_digest(linha[0][16:], gerar_hash(senha, linha[0][:16]))


def ultimo_acesso():
    return banco.execute("SELECT nome, data_hora FROM acessos ORDER BY id DESC LIMIT 1").fetchone()


def historico(limite=5):
    return banco.execute(
        "SELECT nome, data_hora FROM acessos ORDER BY id DESC LIMIT ?", (limite,)
    ).fetchall()


def registrar_acesso(nome):
    agora = datetime.now().strftime("%d/%m/%Y às %H:%M")
    banco.execute("INSERT INTO acessos (nome, data_hora) VALUES (?, ?)", (nome, agora))
    banco.commit()
