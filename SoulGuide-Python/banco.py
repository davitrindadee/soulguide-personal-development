
"""
Módulo responsável pela conexão e criação do banco de dados SQLite.
"""

import sqlite3

from contextlib import contextmanager
from pathlib import Path
from typing import Iterator


CAMINHO_BANCO: Path = Path(__file__).resolve().parent / "soulguide.db"


@contextmanager
def conectar() -> Iterator[sqlite3.Connection]:
    """
    Abre uma conexão com o banco de dados SQLite.

    Confirma as alterações se não houver erros.
    Desfaz as alterações em caso de erro e fecha a conexão.

    Yields:
        sqlite3.Connection: conexão ativa com o banco de dados.
    """
    conexao = sqlite3.connect(CAMINHO_BANCO)
    conexao.row_factory = sqlite3.Row
    conexao.execute("PRAGMA foreign_keys = ON")

    try:
        yield conexao
        conexao.commit()

    except sqlite3.Error:
        conexao.rollback()
        raise

    except Exception:
        conexao.rollback()
        raise

    finally:
        conexao.close()


def criar_tabelas() -> None:
    """
    Cria as tabelas de usuários, missões, ações e pontuações,
    caso ainda não existam no banco de dados.
    """
    comandos: list[str] = [
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            codigo INTEGER PRIMARY KEY,
            nome TEXT NOT NULL,
            email TEXT NOT NULL
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS missoes (
            codigo INTEGER PRIMARY KEY,
            nome TEXT NOT NULL,
            descricao TEXT NOT NULL,
            pontos INTEGER NOT NULL CHECK (pontos >= 0)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS acoes (
            codigo INTEGER PRIMARY KEY,
            nome TEXT NOT NULL,
            categoria TEXT NOT NULL,
            pontos INTEGER NOT NULL CHECK (pontos >= 0)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS pontuacoes (
            codigo INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo_usuario INTEGER NOT NULL,
            codigo_acao INTEGER NOT NULL,
            pontos INTEGER NOT NULL CHECK (pontos >= 0),
            FOREIGN KEY (codigo_usuario) REFERENCES usuarios(codigo),
            FOREIGN KEY (codigo_acao) REFERENCES acoes(codigo)
        )
        """
    ]

    with conectar() as conexao:
        for comando in comandos:
            conexao.execute(comando)


def inicializar_banco() -> None:
    """
    Inicializa o banco de dados e cria todas as tabelas necessárias.

    Returns:
        None: apresenta uma mensagem de confirmação na tela.
    """
    try:
        criar_tabelas()
        print("Banco de dados inicializado com sucesso.")

    except sqlite3.Error as erro:
        print(f"Erro ao inicializar o banco de dados: {erro}")


if __name__ == "__main__":
    inicializar_banco()
