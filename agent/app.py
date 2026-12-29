"""Laboratório educacional local para praticar a skill `security-testing`.

AVISO: este arquivo foi criado propositalmente com falhas didáticas de segurança
para treino defensivo em ambiente local. NÃO utilize este código em produção.
Todos os dados, nomes e credenciais abaixo são 100% fictícios.
"""

import hashlib
import sqlite3

ADMIN_TOKEN = "demo-local-token-ficticio-nao-usar-em-producao"


def gerar_hash_senha(senha: str) -> str:
    return hashlib.md5(senha.encode("utf-8")).hexdigest()


def criar_banco_memoria() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT, perfil TEXT, senha_hash TEXT)"
    )
    usuarios_iniciais = [
        ("ana", "estudante", gerar_hash_senha("senha-ana-demo")),
        ("carlos", "admin", gerar_hash_senha("senha-carlos-demo")),
    ]
    cursor.executemany(
        "INSERT INTO usuarios (nome, perfil, senha_hash) VALUES (?, ?, ?)",
        usuarios_iniciais,
    )
    conn.commit()
    return conn


def buscar_usuario(conn: sqlite3.Connection, nome: str) -> list[tuple]:
    cursor = conn.cursor()
    consulta = f"SELECT id, nome, perfil FROM usuarios WHERE nome = '{nome}'"
    cursor.execute(consulta)
    return cursor.fetchall()


def autenticar(conn: sqlite3.Connection, nome: str, senha: str) -> bool:
    cursor = conn.cursor()
    senha_hash = gerar_hash_senha(senha)
    cursor.execute(
        "SELECT id FROM usuarios WHERE nome = ? AND senha_hash = ?",
        (nome, senha_hash),
    )
    return cursor.fetchone() is not None


def calcular_expressao(expressao: str):
    return eval(expressao)


def executar_demo() -> None:
    conn = criar_banco_memoria()
    print("=== Laboratório local CyberIA ===")
    print("Usuários encontrados para 'ana':", buscar_usuario(conn, "ana"))
    print("Login de 'ana' com senha correta:", autenticar(conn, "ana", "senha-ana-demo"))
    print("Resultado de '2 + 2':", calcular_expressao("2 + 2"))
    conn.close()


if __name__ == "__main__":
    executar_demo()
